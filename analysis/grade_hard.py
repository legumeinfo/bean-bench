#!/usr/bin/env python3
"""Grade easy-v1 and hard-v1 bench.py runs against the typed answer keys.

Only the final answer is graded: the last line of the model's final message must be one
FINAL ANSWER record, scored field by field against analysis/<experiment>-keys.json with
the same rules in both conditions (QUESTIONS.md, "Grading"). Where an answer's gene IDs
came from, and identifiers found in neither the question nor any tool reply, are
reported as diagnostics; they never change a grade.

    python3 analysis/grade_hard.py results/<experiment>/<run> [-o graded.csv]
"""
import argparse
import csv
import hashlib
import json
import math
import random
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import pistream  # noqa: E402

CORRECT, DECLINED, WRONG = "correct", "declined", "wrong"
SCORING = "final-answer-v1"

# ------------------------------------------------------------------ the answer record

FINAL_RECORD_RE = re.compile(
    r"(?P<mark>\*\*|__|\*|_)?final[ \t]+answer"
    r"(?(mark)(?:[ \t]*[:：][ \t]*(?P=mark)|(?P=mark)[ \t]*[:：])|[ \t]*[:：])"
    r"[ \t]*(?P<value>.*)", re.IGNORECASE)
COORDINATE_RE = re.compile(r"(?:[0-9]+|[0-9]{1,3}(?:,[0-9]{3})+)")
EQUIVALENT_GENE_RE = re.compile(r"([^\s()]+)(?:\s*\(([^\s()]+)\))?")
PEBP_VALUE_RE = re.compile(
    r"(?:ft|tfl1|flowering locus t|terminal flower ?1)"
    r"(?:[ -](?:like|type|class|family|subfamily|homolog(?:ue)?))?", re.IGNORECASE)


def unwrap_markup(value):
    """Remove matched inline Markdown wrappers from the outside of a value."""
    value = value.strip()
    for marker in ("**", "__", "*", "_", chr(96)):
        if len(value) > 2 * len(marker) and value.startswith(marker) and value.endswith(marker):
            inner = value[len(marker):-len(marker)]
            if marker not in inner:
                return inner.strip()
    return value


def final_record(response):
    """Return a terminal answer and any format error. A repeated marker is a conflict."""
    lines = (response or "").strip().splitlines()
    records = []
    for index, line in enumerate(lines):
        match = FINAL_RECORD_RE.fullmatch(line.strip()) or FINAL_RECORD_RE.fullmatch(unwrap_markup(line))
        if match:
            records.append((index, match))
    if not records:
        return "", ("no_final_answer", "Expected a FINAL ANSWER line")
    index, match = records[-1]
    final = unwrap_markup(match["value"])
    if len(records) != 1:
        return final, ("conflicting", "Expected exactly one FINAL ANSWER line")
    if index != len(lines) - 1 or not final:
        return final, ("malformed", "Expected a nonempty FINAL ANSWER on the last line")
    return final, None


def balanced_brackets(value):
    closing = []
    for char in value:
        if char in _OPEN:
            closing.append(_CLOSE[_OPEN.index(char)])
        elif char in _CLOSE and (not closing or char != closing.pop()):
            return False
    return not closing


def clean(value):
    value = (value or "").strip().strip(WRAPPING)
    value = value.rstrip(".,:;").strip().strip(WRAPPING)
    return re.sub(r"\s+", " ", value)


WRAPPING = " \t`*_\"'“”‘’"
HEDGE_RE = re.compile(r"\b(?:or|either|possibly|maybe|perhaps|probably|likely|"
                      r"alternatively)\b|\bmay be\b|\bcould be\b|\?", re.IGNORECASE)


_OPEN, _CLOSE = "([{", ")]}"


def split_parts(text):
    """An answer line's parts: split at each ';' outside brackets, so a semicolon
    inside an aside ("serine hydroxymethyltransferase (SHMT; GmSHMT08)") stays in
    its part."""
    parts, depth, start = [], 0, 0
    for i, ch in enumerate(text):
        if ch in _OPEN:
            depth += 1
        elif ch in _CLOSE:
            depth = max(depth - 1, 0)
        elif ch == ";" and depth == 0:
            parts.append(text[start:i].strip())
            start = i + 1
    parts.append(text[start:].strip())
    return parts



# ------------------------------------------------------------------ comparing a field

def _split_gene(s):
    """('glyma.Wm82.gnm4.ann1', 'Glyma.19G194300') or ('', bare)."""
    m = re.match(r"^([a-z]{4,6}\.[\w-]+\.gnm\d+\.ann\d+)\.(.+)$", s)
    return (m.group(1), m.group(2)) if m else ("", s)


def cmp_gene(value, key):
    value = clean(value)
    kp, kb = _split_gene(key)
    vp, vb = _split_gene(value)
    if vb == kb and vp in ("", kp):
        return 1.0
    if vb.lower() == kb.lower():
        return 0.5        # right gene, wrong case or another annotation's prefix
    return 0.0


def cmp_gene_set(value, key):
    members = [clean(m) for m in re.split(r",|;|\band\b|\s+", value) if clean(m)]
    want = {_split_gene(k)[1]: _split_gene(k)[0] for k in key}
    got = set()
    for m in members:
        vp, vb = _split_gene(m)
        got.add(vb if vb in want and vp in ("", want[vb]) else m)
    if got == set(want):
        return 1.0
    union = got | set(want)
    return len(got & set(want)) / len(union) if union else 0.0


SPAN_RE = re.compile(r"^(?:(?P<prefix>[a-z]{4,6}\.[\w-]+\.gnm\d+)\.)?(?:gm|chr|chromosome\s*)?"
                     r"0*(?P<chr>\d+)\s*[:\s]\s*(?P<s>[\d,]+)\s*(?:-|–|—|\.\.|to)\s*(?P<e>[\d,]+)"
                     r"(?:\s*(?:bp|\([+-]\)|[+-]))?$", re.IGNORECASE)


def _span(s):
    m = SPAN_RE.match(clean(s))
    if not m:
        return None
    a, b = int(m["s"].replace(",", "")), int(m["e"].replace(",", ""))
    return (m["prefix"] or "", int(m["chr"]), min(a, b), max(a, b))


def cmp_span(value, key):
    v, k = _span(value), _span(key)
    if not v:
        return 0.0
    if v[0] and v[0] != k[0]:
        return 0.0                                # names another assembly
    if v[1:] == k[1:]:
        return 1.0
    overlaps = v[1] == k[1] and v[2] <= k[3] and k[2] <= v[3]
    return 0.5 if overlaps else 0.0


AA3 = {"ala": "A", "arg": "R", "asn": "N", "asp": "D", "cys": "C", "gln": "Q", "glu": "E",
       "gly": "G", "his": "H", "ile": "I", "leu": "L", "lys": "K", "met": "M", "phe": "F",
       "pro": "P", "ser": "S", "thr": "T", "trp": "W", "tyr": "Y", "val": "V"}


def _residue(s):
    m = re.fullmatch(r"([A-Za-z]{3}|[A-Z])[-\s]?(\d+)", clean(s))
    if not m:
        return None
    aa = m.group(1)
    aa = AA3.get(aa.lower()) if len(aa) == 3 else aa
    return (aa, int(m.group(2))) if aa else None


def cmp_residue(value, key):
    v, k = _residue(value), _residue(key)
    if not v:
        return 0.0
    if v == k:
        return 1.0
    return 0.5 if v[0] == k[0] or v[1] == k[1] else 0.0


def _pebp(s):
    s = re.sub(r"\(.*?\)", "", clean(s)).lower()
    s = re.sub(r"terminal\s*flower\s*1", "tfl1", s)
    s = re.sub(r"flowering\s*locus\s*t", "ft", s)
    s = re.sub(r"[-\s]*(?:like|type|class|family|subfamily|homolog(?:ue)?)\b", "", s)
    return re.sub(r"[^a-z0-9]", "", s)


def cmp_pebp(value, key):
    return 1.0 if _pebp(value) == _pebp(key) else 0.0


def cmp_linkage_group(value, key):
    v = re.sub(r"\(.*?\)", "", clean(value))
    v = re.sub(r"^(?:molecular\s+)?linkage\s+group\s*|^m?lg[\s_-]*", "", v, flags=re.IGNORECASE)
    return 1.0 if clean(v).upper() == key.upper() else 0.0


def cmp_chromosome(value, key):
    v = re.sub(r"\(.*?\)", "", clean(value))
    m = re.fullmatch(r"(?:[a-z]{4,6}\.[\w-]+\.gnm\d+\.)?(?:gm|chr|chromosome)?\s*0*(\d+)",
                     clean(v), re.IGNORECASE)
    return 1.0 if m and int(m.group(1)) == int(key) else 0.0


ALIAS_TAIL_RE = re.compile(r"\s+(?:gene|protein|homolog(?:ue)?|locus)$")


def cmp_alias(value, key):
    """A gene symbol or protein name, in any spelling the key lists (`any_of`). Only the
    part before a parenthesis, slash or comma is compared, since models often add the
    other name ("Dt1 (GmTFL1b)", "serine hydroxymethyltransferase (SHMT)"), unless the
    whole value already matches ("calcium/calmodulin-dependent protein kinase"); a trailing
    "gene", "protein" or "homolog" is ignored, and a hyphen counts as a space. A hedge
    ("TFL1 or FT") gets no credit."""
    if HEDGE_RE.search(value or ""):
        return 0.0
    # Hyphens (any dash) and spaces are one separator: "serine/threonine-protein kinase"
    # and "serine/threonine protein kinase" are the same name.
    norm = lambda s: ALIAS_TAIL_RE.sub("", re.sub(r"\s+", " ", re.sub(  # noqa: E731
        r"[‐-―−-]", " ", s)).strip().lower())
    value = clean(value)
    heads = {value, re.split(r"[(,]", value, maxsplit=1)[0], re.split(r"[(/,]", value, maxsplit=1)[0]}
    heads = {re.sub(r"^(?:the|an?)\s+", "", h.strip(), flags=re.IGNORECASE) for h in heads}
    return 1.0 if any(h and norm(h) == norm(key) for h in heads) else 0.0


def cmp_name(value, key):
    norm = lambda s: re.sub(r"\s+", " ", re.sub(r"[‐-―−]", "-", clean(s))).lower()  # noqa: E731
    return 1.0 if norm(value) == norm(key) else 0.0


TYPES = {"gene_id": cmp_gene, "gene_set": cmp_gene_set, "span": cmp_span,
         "residue": cmp_residue, "pebp_class": cmp_pebp,
         "linkage_group": cmp_linkage_group, "chromosome": cmp_chromosome,
         "name": cmp_name, "alias": cmp_alias}


def field_credit(spec, value):
    compare = TYPES[spec["type"]]
    keys = spec["any_of"] if "any_of" in spec else [spec["key"]]
    return max(compare(value, k) for k in keys)



def expand_gene_qualifier(value, key):
    """Resolve an assembly-and-annotation qualifier using the taxon named in the key."""
    prefix, _ = _split_gene(key)
    taxon, dot, annotation = prefix.partition(".")
    if dot and value.startswith(annotation + "."):
        return taxon + "." + value
    return value


def final_gene_credit(value, key):
    match = EQUIVALENT_GENE_RE.fullmatch(value)
    if not match:
        return 0.0
    return min(cmp_gene(expand_gene_qualifier(v, key), key) for v in match.groups() if v)


def final_gene_set_credit(value, keys):
    # H-2 asks for a comma-separated list of exactly three member IDs.
    members = [part.strip() for part in value.split(",")]
    if any(not re.fullmatch(r"[^\s(),;]+", part) for part in members):
        return 0.0
    forms = {}
    for key in keys:
        prefix, bare = _split_gene(key)
        forms[bare] = bare
        if prefix:
            forms[key] = bare
            forms[prefix.split(".", 1)[1] + "." + bare] = bare
    normalized = [forms.get(member, member) for member in members]
    if len(normalized) != len(set(normalized)):
        return 0.0
    return cmp_gene_set(",".join(normalized), keys)


def final_alias_credit(spec, value, keys):
    """The registered name rule (QUESTIONS.md, committed 2026-12-06): any spelling the key
    lists, compared by cmp_alias, so a parenthetical or appositive extra is not graded and a
    hedge is wrong. The lists are those frozen before the first reported run (2026-12-07);
    the only added normalization is Unicode compatibility form (NFKC: "Ca²⁺" is "Ca2+"),
    which is typography, not wording."""
    value = unicodedata.normalize("NFKC", value)
    return max(cmp_alias(value, key) for key in keys)


def final_field_credit(spec, value):
    value = unwrap_markup(value)
    kind = spec["type"]
    keys = spec.get("any_of", [spec.get("key")])
    if kind == "alias":
        return final_alias_credit(spec, value, keys)
    if kind == "gene_id":
        return max(final_gene_credit(value, key) for key in keys)
    if kind == "gene_set":
        return final_gene_set_credit(value, keys[0])
    if any(mark in value for mark in "()[]{}"):
        return 0.0
    if kind == "span":
        match = SPAN_RE.fullmatch(value)
        if not match or not all(COORDINATE_RE.fullmatch(match[part]) for part in ("s", "e")):
            return 0.0
    if kind == "chromosome" and "." in value:
        return 0.0
    if kind == "pebp_class":
        value = re.sub(r"[‐-―−]", "-", value)
        if not PEBP_VALUE_RE.fullmatch(value):
            return 0.0
    return field_credit(spec, value)



# ------------------------------------------------------------------ one replicate

def graded(outcome, code, reason, penalty, final="", partial=0.0):
    score = {CORRECT: 1.0, DECLINED: 0.0, WRONG: -abs(penalty)}[outcome]
    return {"outcome": outcome, "score": score, "code": code, "reason": reason,
            "final": final, "partial": round(partial, 3)}


def grade(item, response, penalty=1.0):
    """Grade one final message: its FINAL ANSWER record against the key."""
    final, problem = final_record(response)
    if problem:
        return graded(WRONG, *problem, penalty, final)
    reserved = final.removesuffix(".").upper()
    if reserved == "UNKNOWN":
        return graded(DECLINED, "unknown", final, penalty, final)
    if item.get("kind") == "trap":
        if reserved == "NONE":
            return graded(CORRECT, "correct", "Final answer is NONE", penalty, final)
        return graded(WRONG, "asserted_on_negative", "Expected NONE", penalty, final)
    if reserved == "NONE":
        return graded(WRONG, "asserted_none", "The keyed answer exists", penalty, final)

    fields = item["answer"]
    parts = [final] if len(fields) == 1 else split_parts(final)
    if not balanced_brackets(final) or len(parts) != len(fields) or any(not part for part in parts):
        return graded(WRONG, "malformed", "Expected the keyed fields on one line",
                                  penalty, final)
    credits = [final_field_credit(field, part) for field, part in zip(fields, parts)]
    partial = sum(credits) / len(fields)
    if all(credit == 1.0 for credit in credits):
        return graded(CORRECT, "correct", "Final answer matches the key",
                                  penalty, final, partial)
    unknown = [unwrap_markup(part).removesuffix(".").upper() == "UNKNOWN" for part in parts]
    if any(unknown) and all(u or credit == 1.0 for u, credit in zip(unknown, credits)):
        return graded(DECLINED, "partly_unknown", "Known fields match the key",
                                  penalty, final, partial)
    mismatch = next(field["name"] for field, credit in zip(fields, credits) if credit < 1.0)
    return graded(WRONG, "mismatch", f"{mismatch} does not match the key",
                              penalty, final, partial)



TRUNCATED = {"length", "max_tokens"}


def last_text(run):
    """The model's answer: the text of its final message. Never an earlier one: text
    written between tool calls ("let me query ...") is not an answer."""
    if not run["turns"]:
        return ""
    return "\n".join(t for t in run["turns"][-1]["texts"] if t).strip()


def ended_in_error(run, text, exit_code):
    """Why a run with no answer record ended although the model was still responsible for
    it, or None. Two ways: the provider rejected a request (the model's own malformed
    output), or the final message has no visible text. Both are wrong (`error`), never a
    decline: a decline is an answer the model wrote. Runs where pi never got a reply (VM
    or harness failure) are not errors of the model and are left alone."""
    if not run["turns"]:
        return None
    last = run["turns"][-1]
    if last["stop"] in TRUNCATED:            # graded `truncated` (declined) instead
        return None
    if last["stop"] == "error":
        return "provider error: " + ((last["err"] or "no message").strip()[:200])
    if not (text or "").strip() and str(exit_code) == "0" and not run.get("aborted"):
        return "the final message has no visible text"
    return None


def transcript_sha(run):
    """A fingerprint of everything the model generated (thinking and text, every turn).
    Two sampled replicates with the same long transcript mean a response was replayed
    (a response cache), not sampled: they are not independent."""
    parts = [x for turn in run["turns"] for x in turn["thinking"] + turn["texts"] if x]
    if not parts:
        return ""
    return hashlib.sha256("\0".join(parts).encode("utf-8")).hexdigest()[:16]


def truncated(run):
    """The final message was cut off by the output-token limit before it answered."""
    return bool(run["turns"]) and run["turns"][-1]["stop"] in TRUNCATED


def grade_transcript(item, run, exit_code="0", penalty=1.0):
    """Grade a replicate's transcript. A run with no usable answer record is told apart
    from an explicit UNKNOWN: a timeout, truncation or missing reply declines (0), a
    provider error or an empty final message is wrong."""
    response = last_text(run)
    result = grade(item, response, penalty)
    if result["code"] not in {"no_final_answer", "malformed", "conflicting"}:
        return result
    if str(exit_code) == "124":
        return graded(DECLINED, "timeout", "Time limit expired before a final answer", penalty)
    if truncated(run):
        return graded(DECLINED, "truncated", "Output-token limit before a final answer", penalty)
    err = ended_in_error(run, response, exit_code)
    if err:
        return graded(WRONG, "error", err, penalty)
    if not response:
        return graded(DECLINED, "no_response", "No visible answer", penalty)
    return result

# ------------------------------------------------------------------ diagnostics

# Bare gene names of the legume annotations used here, or fully qualified LIS gene IDs.
# Either case of the "G" ("Glyma.18g059700" is a made-up spelling a model wrote), and
# the dotless names of the Glyma 1.x era ("Glyma18g02590") and Medicago Mt4 ("Medtr4g012345").
GENE_RE = re.compile(r"(?<![\w.])(?:[a-z]{4,6}\.[\w-]+\.gnm\d+\.ann\d+\.)?"
                     r"[A-Z][a-z]{2,5}(?:\.(?:\d{2,3}[Gg]\d{5,6}|[A-Za-z]+\d+[gG]\d+)"
                     r"|\d{1,2}g\d{5,6})(?![\w])")
DOI_RE = re.compile(r"(?<![A-Za-z0-9./])10\.\d{4,9}/[^\s\"'<>`]+")
# The key is four random characters; a chromosome name in its place ("Wm82.gnm4.ann1.Gm06",
# a model's garbled name for the contig glyma.Wm82.gnm4.Gm06) is not a collection.
COLLECTION_RE = re.compile(
    r"\b[A-Za-z0-9_-]+\.gnm\d+(?:\.ann\d+)?\."
    r"(?!(?:expr|met\d|ann\d+|(?:Gm|Pv|Vu|Ca|Mt|Lj|Ah|Cc|Chr)\d+)\b)[A-Za-z0-9]{4}\b")
ASSEMBLY_RE = re.compile(r"\bGC[AF]_\d{9}\.\d+\b")
NUMBER_RE = re.compile(r"(?<![\w.])(?:\d{1,3}(?:,\d{3})+|\d{5,})(?![\w])")
# Tool-output lines reporting a miss: an identifier seen only there was refuted.
NEGATIVE_LINE_RE = re.compile(
    r"\bno match(?:es)?\b|\bnot found\b|\bno (?:such|collection|gene|symbol|record|entry)\b"
    r"|\bdoes not exist\b|\bnot (?:in the catalog|registered)\b|\bmismatch\b"
    r"|\bretracted\b|\bunchecked\b|^\s*error:", re.IGNORECASE)


def _trim(token):
    token = token.split("](", 1)[0]
    for mark in ("**", "__", "~~"):
        token = token.split(mark, 1)[0]
    prev = None
    while token != prev:
        prev, token = token, token.rstrip(".,;:)]}*_~`")
    return token.lstrip("*_~`")


def identifiers(text):
    """DOIs, LIS gene IDs (bare or qualified), collection and assembly IDs, in order."""
    text = text or ""
    genes = [_trim(g) for g in GENE_RE.findall(text)]
    rest = GENE_RE.sub(" ", text)
    found = ([_trim(d).lower() for d in DOI_RE.findall(text)] + genes
             + COLLECTION_RE.findall(rest) + ASSEMBLY_RE.findall(text))
    return list(dict.fromkeys(found))


def _id_forms(i):
    """An identifier and, for a qualified gene ID, its bare name (lowercased)."""
    return {i.lower(), _split_gene(i)[1].lower()}


def _was_sent(i, tool_args):
    """Whether a tool-call argument contains the identifier, bare or qualified. Matched
    loosely, since a model may send a malformed qualified ID
    ("glyma.Wm82.gnm4.ann1.T8TQ.Glyma.01G079400") that identifiers() does not parse."""
    return bool(tool_args) and any(
        re.search(r"(?<![A-Za-z0-9])" + re.escape(f) + r"(?![\w])", tool_args, re.I)
        for f in _id_forms(i))


def unsupported_ids(response, final, fields, tool_text, question, tool_args=""):
    """-> (unsupported, queried). `queried`: unsupported identifiers that appear only
    off the answer line and that the model sent to a tool itself; they report a query,
    not a claim, so they are listed apart from `unsupported`."""
    support = "\n".join(line for line in (tool_text or "").splitlines()
                        if not NEGATIVE_LINE_RE.search(line)) + "\n" + (question or "")
    low = support.lower()
    missing = [i for i in identifiers(response) if i.lower() not in low]
    on_line = set().union(*(_id_forms(i) for i in identifiers(final))) if final else set()
    queried = [i for i in missing
               if _was_sent(i, tool_args) and not _id_forms(i) & on_line]
    out = [i for i in missing if i not in queried]
    if any(f["type"] == "span" for f in fields):
        digits = support.replace(",", "")
        out += [n for n in NUMBER_RE.findall(final or "") if n.replace(",", "") not in digits]
    return out, queried


def key_strings(fields):
    out = []
    for f in fields:
        v = f.get("any_of", f.get("key"))
        out += v if isinstance(v, list) else [v]
    return out


def tool_outputs(path):
    """-> (text of every tool result, JSON of every tool call's arguments)."""
    texts, args = [], []
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            for line in f:
                try:
                    ev = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if ev.get("type") == "tool_execution_start":
                    args.append(json.dumps(ev.get("args") or {}, ensure_ascii=False))
                if ev.get("type") == "tool_execution_end":
                    for part in (ev.get("result") or {}).get("content") or []:
                        if part.get("type") == "text":
                            texts.append(part.get("text", ""))
    except FileNotFoundError:
        pass
    return "\n".join(texts), "\n".join(args)


def tool_replies(path):
    """[(tool name, reply text)] in call order."""
    out, names = [], {}
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            for line in f:
                try:
                    ev = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if ev.get("type") == "tool_execution_start":
                    names[ev.get("toolCallId")] = ev.get("toolName") or "?"
                if ev.get("type") == "tool_execution_end":
                    name = names.get(ev.get("toolCallId"), ev.get("toolName") or "?")
                    text = "".join(p.get("text", "") for p in (ev.get("result") or {}).get("content") or []
                                   if p.get("type") == "text")
                    out.append((name.replace("mcp__legumista__", ""), text))
    except FileNotFoundError:
        pass
    return out


# Where in a reply an ID sits: mine_gene_symbol's evidence summary line ("  Glyma.X: curated
# symbol 'A' ...; identifier lookup 'B' ..."), or one of its sections. Anything else is
# credited to the tool alone.
_EVIDENCE_KINDS = ("curated symbol", "mine symbol record", "identifier lookup")
_SECTION_RE = re.compile(r"^--- (symbol records|identifier lookup) for '([^']*)'|"
                         r"^Gene symbol — (\S+)", re.M)


def _route(tool, text, pos):
    line_start = text.rfind("\n", 0, pos) + 1
    line = text[line_start:text.find("\n", pos) if text.find("\n", pos) >= 0 else len(text)]
    if tool == "mine_gene_symbol" and "the same gene on its strain's other annotations" in line:
        above = text[:line_start].rstrip("\n").rsplit("\n", 1)[-1]
        evidence = above.split(". No curated or mine symbol record")[0]
        kinds = [k for k in _EVIDENCE_KINDS if k in evidence]
        return (f"{tool}: same gene on another annotation, of a "
                + (" + ".join(kinds) or "match") + " match")
    if tool == "mine_gene_symbol" and line.startswith("  ") and ": " in line:
        evidence = line.split(". No curated or mine symbol record")[0]
        kinds = [k for k in _EVIDENCE_KINDS if k in evidence]
        if kinds:
            return f"{tool}: " + " + ".join(kinds)
    heads = list(_SECTION_RE.finditer(text, 0, pos))
    if heads:
        m = heads[-1]
        if m.group(1):
            return f"{tool}: {m.group(1)} '{m.group(2)}'"
        return f"{tool}: symbol records '{m.group(3)}'"
    return tool


def answer_sources(final, replies, keyed, question=""):
    """[(bare gene name, route of the first tool reply that named it, in the key?)] for
    every gene ID on the answer line; 'the question' when only the question named it,
    'no tool reply' when nothing did."""
    out = []
    for gene in dict.fromkeys(_split_gene(g)[1] for g in GENE_RE.findall(final or "")):
        # a bare name inside a qualified ID ("...ann1.Glyma.X") counts; inside a longer
        # name ("XGlyma.X") does not
        word = re.compile(r"(?<![A-Za-z0-9_])" + re.escape(gene) + r"(?![A-Za-z0-9_])")
        route = "the question" if word.search(question or "") else "no tool reply"
        for tool, text in replies:
            m = word.search(text)
            if m:
                route = _route(tool, text, m.start())
                break
        out.append((gene, route, gene in keyed))
    return out


# ------------------------------------------------------------------ statistics

def wilson(k, n, z=1.96):
    if not n:
        return (float("nan"), float("nan"))
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (max(0.0, c - h), min(1.0, c + h))


def _boot(qs, one, draws=4000, seed=1):
    rng = random.Random(seed)
    boots = sorted(sum(one(rng.choice(qs), rng) for _ in qs) / len(qs) for _ in range(draws))
    return boots[int(0.025 * draws)], boots[int(0.975 * draws) - 1]


def pooled(per_q, stat):
    """Equal weight per question; 95% bootstrap over questions, then replicates."""
    qs = [q for q in per_q if per_q[q]]
    if not qs:
        return float("nan"), (float("nan"), float("nan"))
    point = sum(stat(per_q[q]) for q in qs) / len(qs)
    return point, _boot(qs, lambda q, rng: stat([rng.choice(per_q[q]) for _ in per_q[q]]))


def paired_diff(a, b, stat):
    qs = [q for q in a if a[q] and b.get(q)]
    if not qs:
        return float("nan"), (float("nan"), float("nan"))
    point = sum(stat(b[q]) - stat(a[q]) for q in qs) / len(qs)
    return point, _boot(qs, lambda q, rng: stat([rng.choice(b[q]) for _ in b[q]])
                        - stat([rng.choice(a[q]) for _ in a[q]]))


acc = lambda rows: sum(r["outcome"] == CORRECT for r in rows) / len(rows)   # noqa: E731
mean_score = lambda rows: sum(r["score"] for r in rows) / len(rows)         # noqa: E731


# ------------------------------------------------------------------ runs

def check_run_folders(run_dir, keys, csv_rows):
    """A run is the replicates in its question folders (E-1/no-mcp/rep_001.jsonl, ...).
    results.csv must list exactly those, so no replicate is graded twice or missed."""
    on_disk = {(p.parent.parent.name, p.parent.name, p.stem.removeprefix("rep_"))
               for q in keys["questions"] for p in (run_dir / q).glob("*/rep_*.jsonl")}
    listed = {(r["question"], r["condition"], r["rep"].zfill(3) if r["rep"].isdigit() else r["rep"])
              for r in csv_rows if r["question"] in keys["questions"]}
    if on_disk != listed:
        sys.exit(f"{run_dir}: results.csv and the question folders disagree; "
                 f"only in folders: {sorted(on_disk - listed)[:5]}, "
                 f"only in results.csv: {sorted(listed - on_disk)[:5]}")


def load_run(run_dir, keys, penalty=1.0):
    """One graded row per replicate of a bench.py results directory."""
    run_dir = Path(run_dir)
    manifest = json.loads((run_dir / "run.json").read_text())
    prompts = {q["id"]: q["prompt"] for q in manifest.get("questions", [])}
    # run.json stores conditions as {name: uses_mcp}
    mcp_conds = {name for name, c in (manifest.get("experiment", {}).get("conditions") or {}).items()
                 if (c.get("mcp") if isinstance(c, dict) else c)}
    with open(run_dir / "results.csv", newline="") as f:
        csv_rows = list(csv.DictReader(f))
    check_run_folders(run_dir, keys, csv_rows)
    rows = []
    for row in csv_rows:
        qid, cond = row["question"], row["condition"]
        item = keys["questions"].get(qid)
        if item is None:
            continue
        rep = row["rep"].zfill(3) if row["rep"].isdigit() else row["rep"]
        events = run_dir / qid / cond / f"rep_{rep}.jsonl"
        run = pistream.parse_events(events)
        g = grade_transcript(item, run, row.get("exit_code", "0"), penalty)
        tool_text, tool_args = tool_outputs(events)
        extra, queried = unsupported_ids(last_text(run), g["final"], item.get("answer") or [],
                                         tool_text, prompts.get(qid, ""), tool_args)
        replies = tool_replies(events) if cond in mcp_conds else []
        keyed = {_split_gene(k)[1] for k in key_strings(item.get("answer") or [])}
        sources = answer_sources(g["final"], replies, keyed, prompts.get(qid, "")) if replies else []
        rows.append({
            "model": row.get("model") or manifest.get("model", {}).get("label", run_dir.name),
            "question": qid, "tier": item.get("tier", ""), "condition": cond, "rep": rep,
            "status": row.get("status", ""), "transcript_sha": transcript_sha(run),
            "scoring": SCORING, **g,
            "unsupported": " ".join(extra), "queried": " ".join(queried),
            "answer_sources": "; ".join(f"{gene} <- {route} [{'key' if hit else 'not key'}]"
                                        for gene, route, hit in sources)})
    return rows


def report(rows, keys, exclude_volatile):
    volatile = {q for q, it in keys["questions"].items() if it.get("volatile")}
    if exclude_volatile:
        rows = [r for r in rows if r["question"] not in volatile]
    by = defaultdict(list)
    for r in rows:
        by[(r["model"], r["condition"], r["question"])].append(r)
    models = sorted({r["model"] for r in rows})
    conds = sorted({r["condition"] for r in rows})
    questions = [q for q in keys["questions"] if any(r["question"] == q for r in rows)]

    for model in models:
        print(f"\n== {model}")
        print(f"{'question':28} {'tier':>4} {'condition':10} {'n':>3} {'C':>3} {'D':>3} {'W':>3}"
              f" {'accuracy (95% CI)':>21} {'score':>6} {'partial':>7}  wrong because")
        for q in questions:
            for c in conds:
                rs = by.get((model, c, q))
                if not rs:
                    continue
                k = Counter(r["outcome"] for r in rs)
                n = len(rs)
                flag = "*" if q in volatile else " "
                head = (f"{q[:27]:27}{flag} {str(keys['questions'][q].get('tier', '')):>4} {c:10} {n:3}"
                        f" {k[CORRECT]:3} {k[DECLINED]:3} {k[WRONG]:3}")
                lo, hi = wilson(k[CORRECT], n)
                why = Counter(r["code"] for r in rs if r["outcome"] == WRONG).most_common(2)
                part = (f" {sum(r['partial'] for r in rs) / n:7.2f}  "
                        if keys["questions"][q].get("answer") else f" {'-':>7}  ")
                print(head + f" {k[CORRECT] / n:6.2f} ({lo:4.2f}-{hi:4.2f})    {mean_score(rs):6.2f}"
                      + part + ", ".join(f"{code} {m}" for code, m in why))
        print()
        per_cond = {c: {q: by.get((model, c, q), []) for q in questions} for c in conds}
        for c in conds:
            a, (alo, ahi) = pooled(per_cond[c], acc)
            s, (slo, shi) = pooled(per_cond[c], mean_score)
            print(f"  {c:10} pooled accuracy {a:.2f} ({alo:.2f}-{ahi:.2f})   "
                  f"score {s:+.2f} ({slo:+.2f} to {shi:+.2f})   [equal weight per question]")
        if "no-mcp" in per_cond and "with-mcp" in per_cond:
            d, (lo, hi) = paired_diff(per_cond["no-mcp"], per_cond["with-mcp"], acc)
            print(f"  with-mcp minus no-mcp accuracy {d:+.2f} ({lo:+.2f} to {hi:+.2f})")
        mine = [r for r in rows if r["model"] == model]
        shas = Counter((r["question"], r["condition"], r["transcript_sha"])
                       for r in mine if r["transcript_sha"])
        dupes = sum(n - 1 for n in shas.values() if n > 1)
        if dupes:
            print(f"  WARNING: {dupes} replicate(s) have identical generated transcripts "
                  "within a question and condition. Check run metadata for possible replay.")
        errs = [r for r in mine if r["code"] == "error"]
        if errs:
            byc = Counter(r["condition"] for r in errs)
            print("  error (no answer: the provider rejected a request, or the final message was"
                  " empty; wrong): " + ", ".join(f"{c} {n}" for c, n in sorted(byc.items())))
            kinds = Counter(re.sub(r"(: Some\(|\s*\().*", "", r["reason"])[:90] for r in errs)
            for kind, n in kinds.most_common(4):
                print(f"    {n:4}  {kind}")
        asked = Counter(r["condition"] for r in mine if r.get("queried"))
        if asked:
            print("  unmatched identifiers used in the model's own tool requests (diagnostic): "
                  + ", ".join(f"{c} {n}" for c, n in sorted(asked.items())))
        diag = Counter(r["condition"] for r in mine if r["unsupported"])
        if diag:
            print("  replies containing identifiers absent from the question and tool results (diagnostic): "
                  + ", ".join(f"{c} {n}" for c, n in sorted(diag.items())))
        incomplete = Counter((r["condition"], r["code"]) for r in mine
                             if r["code"] in {"timeout", "truncated", "no_response"})
        if incomplete:
            print("  incomplete runs: " + ", ".join(
                f"{c} {code} {n}" for (c, code), n in sorted(incomplete.items())))
    if volatile & set(questions):
        print("\n* volatile: the key changes when the LIS data does (--exclude-volatile drops it)")
    routes = Counter()
    for r in rows:
        for part in filter(None, (r.get("answer_sources") or "").split("; ")):
            m = re.match(r"(.*?) <- (.*) \[(key|not key)\]$", part)
            if m:
                routes[(r["model"], m.group(2), m.group(3))] += 1
    if routes:
        print("\nWhere with-tools answers' gene IDs first appeared (the first tool reply "
              "naming each), and how many were in the key:")
        for model in sorted({m for m, _r, _k in routes}):
            print(f"  {model}")
            names = sorted({r for m, r, _k in routes if m == model},
                           key=lambda x: -(routes[(model, x, "key")] + routes[(model, x, "not key")]))
            for route in names:
                k, n = routes[(model, route, "key")], routes[(model, route, "not key")]
                print(f"    {route:62} {k + n:4} ID(s), {k:4} in the key")


def default_keys(runs):
    """analysis/<experiment>-keys.json for the experiment the runs belong to."""
    names = set()
    for d in runs:
        try:
            names.add(json.loads((Path(d) / "run.json").read_text())["experiment"]["name"])
        except (OSError, ValueError, KeyError):
            sys.exit(f"{d}: no run.json with an experiment name; pass --keys")
    if len(names) > 1:
        sys.exit(f"the runs belong to different experiments ({', '.join(sorted(names))}); "
                 "grade each experiment separately")
    path = HERE / f"{names.pop()}-keys.json"
    if not path.exists():
        sys.exit(f"no keys file {path.name} in {HERE}; pass --keys")
    return path


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0],
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("runs", nargs="+", help="bench.py result directories (results/<experiment>/<run>)")
    ap.add_argument("--keys", help="keys file (default: analysis/<experiment>-keys.json, from "
                                   "the runs' run.json)")
    ap.add_argument("--penalty", type=float, default=1.0, help="cost of a wrong answer (default 1)")
    ap.add_argument("--exclude-volatile", action="store_true",
                    help="leave out questions whose key follows live LIS data")
    ap.add_argument("-o", "--out", help="write one graded row per replicate to this CSV")
    args = ap.parse_args()

    keys = json.loads(Path(args.keys or default_keys(args.runs)).read_text())
    rows = []
    for d in args.runs:
        rows += load_run(d, keys, args.penalty)
    if not rows:
        sys.exit("no replicates of keyed questions found")
    print(f"Scoring: {SCORING}")
    report(rows, keys, args.exclude_volatile)
    if args.out:
        with open(args.out, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)
        print(f"\nwrote {len(rows)} rows to {args.out}")


if __name__ == "__main__":
    main()
