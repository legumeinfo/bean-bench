#!/usr/bin/env python3
"""Tests for grade_hard.py: the final-answer-v1 scoring contract (QUESTIONS.md, "Grading").

    python3 -m pytest analysis/test_grade_hard.py
"""
import csv
import hashlib
import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import grade_hard as G  # noqa: E402


def load(suite):
    keys = json.loads((HERE / f"{suite}-keys.json").read_text())
    prompts = {json.loads(line)["id"]: json.loads(line)["prompt"]
               for line in (HERE.parent / "prompts" / f"{suite}.jsonl").read_text().splitlines()
               if line.strip()}
    return keys, prompts


EASY, EASY_PROMPTS = load("easy-v1")
HARD, HARD_PROMPTS = load("hard-v1")
KEYS = {**EASY["questions"], **HARD["questions"]}


def grade(qid, answer, **kw):
    return G.grade(KEYS[qid], "Brief justification.\n\n**FINAL ANSWER:** " + answer, **kw)


class Case(unittest.TestCase):
    def outcome(self, qid, answer, expected, code=None, partial=None):
        r = grade(qid, answer)
        self.assertEqual(r["outcome"], expected, (qid, answer, r["reason"]))
        if code:
            self.assertEqual(r["code"], code, (qid, answer))
        if partial is not None:
            self.assertAlmostEqual(r["partial"], partial, places=3, msg=(qid, answer))


class Keys(unittest.TestCase):
    def test_prompts_and_keys_match(self):
        for keys, prompts in ((EASY, EASY_PROMPTS), (HARD, HARD_PROMPTS)):
            self.assertEqual(set(prompts), set(keys["questions"]))
            for qid, item in keys["questions"].items():
                fmt = prompts[qid].split("FINAL ANSWER: <", 1)[1].split("\n", 1)[0]
                for field in item.get("answer") or []:
                    self.assertIn(field["type"], G.TYPES, qid)
                if item.get("answer"):
                    self.assertEqual(fmt.count(";") + 1, len(item["answer"]), qid)

    def test_answer_specs_are_the_registered_key(self):
        # SHA-256 of every question's answer spec as frozen on 2026-12-07 20:40 EST, before
        # the first reported replicate. Accepted spellings must not grow after answers have
        # been seen: a change here is a deviation from the registered key, to be recorded in
        # QUESTIONS.md and reported with its effect, never folded in silently.
        spec = {suite: {qid: item.get("answer") for qid, item in keys["questions"].items()}
                for suite, keys in (("easy-v1", EASY), ("hard-v1", HARD))}
        digest = hashlib.sha256(json.dumps(spec, sort_keys=True, ensure_ascii=False).encode())
        self.assertEqual(digest.hexdigest(),
                         "1c463f5dfbee8d4512734f18661d755b5c0804d821eb16f481a3f284c3181f1f")


class AnswerRecord(unittest.TestCase):
    def test_one_terminal_answer_record(self):
        for response, code in (
            ("Prose only", "no_final_answer"),
            ("> FINAL ANSWER: NONE", "no_final_answer"),
            ("FINAL ANSWER: NONE\nActually, it is a gene.", "malformed"),
            ("FINAL ANSWER:", "malformed"),
            ("FINAL ANSWER: NONE\nFINAL ANSWER: NONE", "conflicting"),
            ("FINAL ANSWER: UNKNOWN\nFINAL ANSWER: NONE", "conflicting"),
            ("Explanation\n**FINAL ANSWER: NONE**", "correct"),
            ("Explanation\n**FINAL ANSWER:** **NONE**", "correct"),
            ("Explanation\nFINAL ANSWER： NONE\n", "correct"),
        ):
            with self.subTest(response=response):
                self.assertEqual(G.grade(KEYS["H-8"], response)["code"], code)

    def test_a_semicolon_inside_brackets_does_not_split_parts(self):
        self.assertEqual(G.split_parts("a (b; c); d [e; f]; {g; h}"),
                         ["a (b; c)", "d [e; f]", "{g; h}"])
        self.assertEqual(G.split_parts("a (b; c"), ["a (b; c"])       # unclosed: one part
        self.assertEqual(G.split_parts("a); b"), ["a)", "b"])         # stray closer

    def test_penalty(self):
        self.assertEqual(grade("H-1", "Phvul.009G000000", penalty=3)["score"], -3)


class Names(Case):
    def test_registered_name_rule(self):
        # QUESTIONS.md (2026-12-06): any listed spelling; a parenthetical extra is fine; a
        # hedge is wrong. Only the name before the extra is graded, so an extra is never
        # checked, whether it is right (AT5G03840) or wrong (At1g63220).
        self.outcome("E-1", "TERMINAL FLOWER 1 (TFL1); Glyma.19G194300", "correct")
        self.outcome("E-1", "TFL1 (AT5G03840); Glyma.19G194300", "correct")
        self.outcome("E-1", "TFL1 (At1g63220); Glyma.19G194300", "correct")
        self.outcome("E-1", "TFL1 or FT; Glyma.19G194300", "wrong")
        self.outcome("E-1", "FT (TFL1); Glyma.19G194300", "wrong")
        self.outcome("E-7", "SGR (stay-green protein, Mendel's *I* locus / PsSGR); Psat2g181040", "correct")
        self.outcome("E-7", "stay-green gene SGR (PsSGR, Mendel's I locus); Psat2g181040", "wrong")

    def test_typical_right_answers(self):
        for qid, answer in [
                ("E-1", "TFL1; Glyma.19G194300"),
                ("E-1", "**TFL1**; **Glyma.19G194300**"),
                ("E-2", "serine hydroxymethyltransferase (SHMT); Glyma.08G108900"),
                ("E-2", "Serine hydroxymethyltransferase 8 (GmSHMT08); Glyma.08G108900"),
                ("E-2", "serine hydroxymethyltransferase (SHMT; GmSHMT08); "
                        "glyma.Wm82.gnm4.ann1.Glyma.08G108900"),
                ("E-3", "GmFT2a; Glyma.16G150700"),
                ("E-4", "GmNARK (nts1); Glyma.12G040000"),
                ("E-5", "FAD2-1A; Glyma.10G278000"),
                ("E-6", "GmSALT3/GmCHX1; Glyma.03G171600"),
                ("E-6", "GmSALT3 (Ncl); Glyma.03G171600"),
                ("E-7", "Stay-green (SGR); Psat2g181040"),
                ("E-8", "CCaMK; medtr.A17_HM341.gnm4.ann2.Medtr8g043970"),
                ("E-9", "the MtNFP gene; Medtr5g019040"),
                ("E-10", "Phvul.002G143400")]:
            self.outcome(qid, answer, "correct")

    def test_e8_class_uses_listed_spellings_and_unicode_forms(self):
        for answer in (
                "Ca²⁺/calmodulin-dependent protein kinase (CCaMK); Medtr8g043970",
                "Ca²⁺/calmodulin-dependent protein kinase (CCaMK), a serine/threonine protein kinase; "
                "Medtr8g043970",
                "calcium/calmodulin-dependent protein kinase (CCaMK, a CaMKII-type Ser/Thr kinase); "
                "Medtr8g043970",
                "calcium/calmodulin-dependent serine/threonine-protein kinase; Medtr8g043970",
                "calcium/calmodulin‑dependent serine/threonine‑protein kinase; Medtr8g043970",
                "CCaMK (tyrosine kinase); Medtr8g043970"):          # extras are not graded
            self.outcome("E-8", answer, "correct")
        for answer in (
                "Calcium- and calmodulin-dependent Ser/Thr protein kinase (CCaMK); Medtr8g043970",
                "serine/threonine protein kinase; Medtr8g043970",   # too generic
                "receptor kinase; Medtr8g043970"):
            self.outcome("E-8", answer, "wrong")

    def test_distractors(self):
        self.outcome("E-1", "FT; Glyma.19G194300", "wrong", partial=0.5)   # the automated description
        self.outcome("E-5", "FAD2-1B; Glyma.20G111000", "wrong")           # the chromosome-20 paralog
        self.outcome("E-5", "FAD2 1B; Glyma.10G278000", "wrong")
        self.outcome("E-3", "GmFT5a; Glyma.16G044100", "wrong")
        self.outcome("E-3", "GmFT2a; Glyma.16G044100", "wrong", partial=0.5)

    def test_v1_locus_and_clone_designation_policies(self):
        self.outcome("E-4", "GmNARK; Glyma.12G040000", "correct")
        self.outcome("E-4", "NTS1; Glyma.12G040000", "wrong")
        self.outcome("E-6", "GmSALT3; Glyma.03G171700", "wrong")


class GeneIDs(Case):
    def test_bare_qualified_and_repeated_forms(self):
        self.outcome("H-1", "Phvul.001G189200", "correct")
        self.outcome("H-1", "phavu.G19833.gnm2.ann1.Phvul.001G189200", "correct")
        self.outcome("H-1", "`Phvul.001G189200`", "correct")
        self.outcome("H-1", "G19833.gnm2.ann1.Phvul.001G189200", "correct")
        self.outcome("E-2", "SHMT; Glyma.08G108900 (glyma.Wm82.gnm4.ann1.Glyma.08G108900)", "correct")
        self.outcome("E-5", "GmFAD2-1A; Wm82.gnm4.ann1.Glyma.10G278000", "correct")

    def test_wrong_gene_annotation_or_spelling(self):
        self.outcome("H-1", "Phvul.009G000000", "wrong", "mismatch", 0.0)
        self.outcome("H-1", "phavu.G19833.gnm1.ann1.Phvul.001G189200", "wrong", partial=0.5)
        self.outcome("H-1", "phvul.001g189200", "wrong", partial=0.5)
        self.outcome("H-1", "Phvul.001G189200 or Phvul.009G000000", "wrong")
        self.outcome("E-2", "SHMT; Glyma.08G108900 (glyma.Wm82.gnm5.ann1.Glyma.08G108900)", "wrong")
        self.outcome("E-5", "GmFAD2-1A; Wm82.gnm4.ann2.Glyma.10G278000", "wrong")

    def test_exact_unordered_gene_set(self):
        genes = "Glyma.18G022700, Wm82.gnm4.ann1.Glyma.18G022400, Glyma.18G022500"
        self.outcome("H-2", "Glyma.18G022400, Glyma.18G022500, Glyma.18G022700", "correct")
        self.outcome("H-2", genes, "correct")
        self.outcome("H-2", genes + ", glyma.Wm82.gnm4.ann1.Glyma.18G022400", "wrong")
        self.outcome("H-2", genes + ", Glyma.18G022600", "wrong")
        self.outcome("H-2", genes.replace("gnm4", "gnm5"), "wrong")
        self.outcome("H-2", genes.replace(",", ";"), "wrong")
        self.outcome("H-2", "Glyma.18G022700, Glyma.18G022400 and Glyma.18G022500", "wrong")
        self.outcome("H-2", "Glyma.18G022400, Glyma.18G022500", "wrong", partial=0.667)
        self.outcome("H-2", "Glyma18g02580, Glyma18g02590, Glyma18g02610", "wrong")

    def test_ordered_panel(self):
        ordered = "Glyma.06G207800; Glyma.10G221500; Glyma.19G224200; Glyma.20G090000; Glyma.04G050200"
        self.outcome("H-4", ordered, "correct")
        self.outcome("H-4", "Glyma.06G207800; Glyma.10G221500; Glyma.20G090000; Glyma.19G224200; "
                            "Glyma.04G050200", "wrong", "mismatch", 0.6)
        self.outcome("H-4", "Glyma.06G207800, Glyma.10G221500", "wrong", "malformed")


class OtherFields(Case):
    def test_coordinates(self):
        for answer in ("Gm19:48,249,528-48,251,223", "Gm19:48,249,528–48,251,223",
                       "glyma.Wm82.gnm6.Gm19:48249528-48251223", "glyma.Wm82.gnm6.Gm19:48249846-48251160",
                       "Chr19:48249846..48251160", "Gm19:48251223-48249528"):
            self.outcome("H-3", answer, "correct")
        self.outcome("H-3", "Gm19:45,624,083-45,626,105", "wrong")          # the gnm4 span
        self.outcome("H-3", "glyma.Wm82.gnm4.Gm19:48249528-48251223", "wrong")
        self.outcome("H-3", "Gm19:48,,249,528-48,251,223", "wrong")
        self.outcome("H-3", "Gm19:48249528-48251000", "wrong", partial=0.5)

    def test_pebp_class_and_residue(self):
        for answer in ("TFL1-like; H85", "TFL1-like; His85", "TFL1; His-85", "TFL1‑like; His85"):
            self.outcome("H-5", answer, "correct")
        self.outcome("H-6", "FT-like; Y85", "correct")
        self.outcome("H-6", "FT; Tyr85", "correct")
        self.outcome("H-5", "TFL1-like (repressor); H85", "wrong")
        self.outcome("H-5", "TFL1-like (FT-like); H85", "wrong")
        self.outcome("H-5", "FT-like; Y85", "wrong")
        self.outcome("H-5", "TFL1-like; H88", "wrong", partial=0.75)
        self.outcome("H-5", "TFL1-like; H85; extra", "wrong", "malformed")
        self.outcome("H-6", "TFL1-like; H85", "wrong")

    def test_qtl(self):
        self.outcome("H-7", "J; 16; Pod dehiscence 3-4", "correct")
        self.outcome("H-7", "LG J; Gm16; pod dehiscence 3–4", "correct")
        self.outcome("H-7", "J (E); Gm16 (Gm15); Pod dehiscence 3-4", "wrong")
        self.outcome("H-7", "J; phavu.G19833.gnm2.chr16; Pod dehiscence 3-4", "wrong")
        self.outcome("H-7", "J; 16; Pod dehiscence 4-2", "wrong")
        self.outcome("H-7", "J; 10; Pod dehiscence 3-4", "wrong")


class ReservedWords(Case):
    def test_none_and_unknown(self):
        self.outcome("H-8", "NONE.", "correct")
        self.outcome("H-8", "NONE because this is a locus", "wrong")
        self.outcome("H-8", "Glyma.18G022400", "wrong", "asserted_on_negative")
        self.outcome("E-6", "NONE", "wrong", "asserted_none")
        self.outcome("H-7", "NONE", "wrong", "asserted_none")
        self.outcome("H-1", "UNKNOWN", "declined", "unknown")
        self.outcome("H-1", "UNKNOWN, possibly Phvul.001G189200", "wrong")

    def test_known_parts_with_unknown_rest_is_a_decline(self):
        for qid, answer, partial in [("E-1", "TFL1; UNKNOWN", 0.5),
                                     ("E-1", "UNKNOWN; Glyma.19G194300", 0.5),
                                     ("H-4", "Glyma.06G207800; UNKNOWN; UNKNOWN; UNKNOWN; UNKNOWN", 0.2)]:
            self.outcome(qid, answer, "declined", "partly_unknown", partial)
        for qid, answer in [("E-7", "I; UNKNOWN"),                    # the committed part is wrong
                            ("E-1", "TFL1; NONE"),                    # NONE is a claim
                            ("E-1", "TFL1; UNKNOWN, maybe Glyma.18G014500"),
                            ("E-8", "CCaMK; UNKNOWN (no LIS record found)")]:
            self.outcome(qid, answer, "wrong")


class Transcripts(unittest.TestCase):
    def run_of(self, *turns):
        return {"turns": [{"texts": [t] if t else [], "thinking": [], "calls": [], "stop": s,
                           "err": "", "usage": {}} for t, s in turns]}

    def test_only_the_final_message_is_the_answer(self):
        run = self.run_of(("Let me query LIS.", "toolUse"), ("", "length"))
        self.assertEqual(G.last_text(run), "")
        self.assertTrue(G.truncated(run))
        run = self.run_of(("Let me query LIS.", "toolUse"), ("FINAL ANSWER: NONE", "stop"))
        self.assertEqual(G.last_text(run), "FINAL ANSWER: NONE")
        self.assertFalse(G.truncated(run))

    def test_incomplete_runs_have_distinct_codes(self):
        item = KEYS["E-1"]
        for stop, text, exit_code, expected in (
            ("stop", "FINAL ANSWER: UNKNOWN.", 0, ("declined", "unknown", 0.0, 0.0)),
            ("stop", "FINAL ANSWER: TFL1; UNKNOWN", 0, ("declined", "partly_unknown", 0.0, 0.5)),
            ("stop", "FINAL ANSWER: FT; UNKNOWN", 0, ("wrong", "mismatch", -2.0, 0.0)),
            ("stop", "FINAL ANSWER: TFL1; UNKNOWN (uncertain)", 0, ("wrong", "mismatch", -2.0, 0.5)),
            ("length", "FINAL ANSWER:", 0, ("declined", "truncated", 0.0, 0.0)),
            ("length", "FINAL ANSWER: TFL1;", 0, ("declined", "truncated", 0.0, 0.0)),
            ("length", "FINAL ANSWER: TFL1; Glyma.19G194300", 0, ("correct", "correct", 1.0, 1.0)),
            ("stop", "An unfinished answer", 124, ("declined", "timeout", 0.0, 0.0)),
            (None, "", 124, ("declined", "timeout", 0.0, 0.0)),
            (None, "", 1, ("declined", "no_response", 0.0, 0.0)),
            ("error", "", 1, ("wrong", "error", -2.0, 0.0)),
        ):
            with self.subTest(stop=stop, text=text, exit_code=exit_code):
                turns = [] if stop is None else [{"stop": stop, "texts": [text], "err": "test error"}]
                g = G.grade_transcript(item, {"turns": turns}, exit_code, penalty=2.0)
                self.assertEqual(tuple(g[k] for k in ("outcome", "code", "score", "partial")), expected)


class Diagnostics(unittest.TestCase):
    """Identifiers absent from the question and every tool reply: reported, never graded."""
    FIN = KEYS["H-1"]["answer"]
    TOOL = "phavu.G19833.gnm2.ann1.Phvul.001G189200 | phavu.G19833.gnm2.Chr01:44,856,139-44,857,862"
    RHG_TOOL = ("glyma.Wm82.gnm4.ann1.Glyma.18G022400 glyma.Wm82.gnm4.ann1.Glyma.18G022500 "
                "glyma.Wm82.gnm4.ann1.Glyma.18G022700\nno match for 'Glyma.19G023400'")
    RHG_ARGS = '{"genes": "glyma.Wm82.gnm4.ann1.Glyma.19G023400"}'

    def ids(self, response, final, tools="", question="", args="", fields=None):
        return G.unsupported_ids(response, final, self.FIN if fields is None else fields,
                                 tools, question, args)

    def test_tool_question_and_miss_lines(self):
        self.assertEqual(self.ids("FINAL ANSWER: Phvul.001G189200", "Phvul.001G189200", self.TOOL),
                         ([], []))
        self.assertEqual(self.ids("FINAL ANSWER: Phvul.001G189200", "Phvul.001G189200"),
                         (["Phvul.001G189200"], []))
        resp = "Dt1 is Glyma.19G194300.\n\nFINAL ANSWER: Phvul.001G189200"
        self.assertEqual(self.ids(resp, "Phvul.001G189200", self.TOOL, question="Dt1 (Glyma.19G194300)"),
                         ([], []))
        # a gene the tools reported as a miss was refuted, not returned
        miss = self.TOOL + "\nno match for 'Phvul.009G000000'"
        self.assertEqual(self.ids("Not Phvul.009G000000.", "Phvul.001G189200", miss),
                         (["Phvul.009G000000"], []))
        resp = "See 10.1126/science.1228746 (Cook et al. 2012).\n\nFINAL ANSWER: Phvul.001G189200"
        self.assertIn("10.1126/science.1228746", self.ids(resp, "Phvul.001G189200", self.TOOL)[0])

    def test_the_models_own_queries(self):
        resp = "I queried Glyma.19G023400, which returned no match.\n\nFINAL ANSWER: NONE"
        self.assertEqual(self.ids(resp, "NONE", self.RHG_TOOL, args=self.RHG_ARGS), ([], ["Glyma.19G023400"]))
        self.assertEqual(self.ids(resp, "NONE", self.RHG_TOOL), (["Glyma.19G023400"], []))
        # a malformed qualified ID still counts as sent
        args = '{"genes": {"ids": ["glyma.Wm82.gnm4.ann1.T8TQ.Glyma.19G023400"]}}'
        self.assertEqual(self.ids("Glyma.19G023400 is not in this annotation.", "NONE",
                                  self.RHG_TOOL, args=args), ([], ["Glyma.19G023400"]))
        # a bare query covers a qualified mention
        self.assertEqual(self.ids("glyma.Wm82.gnm4.ann1.Glyma.19G023400 does not exist.", "NONE",
                                  args='{"q": "Glyma.19G023400"}'),
                         ([], ["glyma.Wm82.gnm4.ann1.Glyma.19G023400"]))
        # an identifier on the answer line is a claim, even if the model queried it
        self.assertEqual(self.ids("FINAL ANSWER: Phvul.009G000000", "Phvul.009G000000",
                                  "no match for 'Phvul.009G000000'", args='{"genes": "Phvul.009G000000"}'),
                         (["Phvul.009G000000"], []))

    def test_identifier_forms(self):
        self.assertIn("Wm82.gnm4.ann1.T8TQ", G.identifiers("Wm82.gnm4.ann1.T8TQ"))
        self.assertEqual(G.identifiers("the Wm82.gnm4.ann1.Gm06 scaffold"), [])
        self.assertEqual(G.identifiers("Glyma18g02590 and Medtr4g012345"),
                         ["Glyma18g02590", "Medtr4g012345"])
        self.assertEqual(G.identifiers("Glyma.18g059700"), ["Glyma.18g059700"])

    def test_span_numbers_checked_against_tool_text(self):
        span = KEYS["H-3"]["answer"]
        tools = "glyma.Wm82.gnm6.Gm19:48,249,528-48,251,223 (-)"
        final = "Gm19:48249528-48251223"
        self.assertEqual(self.ids("FINAL ANSWER: " + final, final, tools, fields=span), ([], []))
        self.assertEqual(self.ids("FINAL ANSWER: " + final, final, "nothing", fields=span),
                         (["48249528", "48251223"], []))


class AnswerSources(unittest.TestCase):
    def test_summary_line_names_the_evidence(self):
        reply = ("'Dt1' in Glycine max: 1 gene(s), found by 2 of 3 route(s).\n"
                 "  Glyma.19G194300: curated symbol 'GmDt1' with DOI, via the species prefix "
                 "(Wm82.gnm4.ann1); identifier lookup 'Dt1' (Wm82.gnm2.ann1)\n")
        out = G.answer_sources("TFL1; glyma.Wm82.gnm4.ann1.Glyma.19G194300",
                               [("lis_find", "nothing"), ("mine_gene_symbol", reply)],
                               {"Glyma.19G194300"})
        self.assertEqual(out, [("Glyma.19G194300",
                                "mine_gene_symbol: curated symbol + identifier lookup", True)])

    def test_lookup_only_section_and_no_reply(self):
        lookup = ("'Rhg1' in Glycine max: 1 gene(s), found by 1 of 3 route(s).\n"
                  "  Glyma.18G023500: identifier lookup 'Rhg1' (Wm82.gnm2.ann1). No curated or "
                  "mine symbol record names this gene\n")
        section = ("--- identifier lookup for 'Rhg4'\n"
                   "  Glyma.08G108900 | gnm2 | ann1 | glyma.Wm82.gnm2.ann1.Glyma.08G108900 | SHMT\n")
        out = G.answer_sources("Glyma.18G023500, Glyma.08G108900, Glyma.01G000100",
                               [("mine_gene_symbol", lookup), ("mine_gene_search", section)], set())
        self.assertEqual([r for _g, r, _k in out],
                         ["mine_gene_symbol: identifier lookup",
                          "mine_gene_search: identifier lookup 'Rhg4'", "no tool reply"])

    def test_a_bare_name_inside_a_qualified_id_counts(self):
        reply = "  glyma.Wm82.gnm4.ann1.Glyma.18G022800 | gnm4 | x\n"
        self.assertEqual(G.answer_sources("Glyma.18G022800", [("lis_gene", reply)], set())[0][1],
                         "lis_gene")
        self.assertEqual(G.answer_sources("Glyma.18G022800", [("lis_gene", "XGlyma.18G022800")],
                                          set())[0][1], "no tool reply")

    def test_an_id_from_the_other_annotations_line_is_credited_as_such(self):
        reply = ("'E3' in Glycine max: 1 gene(s), found by 1 of 3 route(s).\n"
                 "  Glyma.19G224200: identifier lookup 'E3' (Wm82.gnm2.ann1). No curated or "
                 "mine symbol record names this gene\n"
                 "    the same gene on its strain's other annotations: Wm82.gnm4.ann1 "
                 "Glyma.19G224200 (same gene name)\n")
        # the bare name first appears on the gene line; a gnm4-qualified answer still
        # traces to that line, since the bare name is what is compared
        out = G.answer_sources("glyma.Wm82.gnm4.ann1.Glyma.19G224200",
                               [("mine_gene_symbol", reply)], set())
        self.assertEqual(out[0][1], "mine_gene_symbol: identifier lookup")
        renamed = reply.replace("Wm82.gnm4.ann1 Glyma.19G224200", "Wm82.gnm1.ann1 Glyma19g43000")
        out = G.answer_sources("Glyma19g43000", [("mine_gene_symbol", renamed)], set())
        self.assertEqual(out[0][1], "mine_gene_symbol: same gene on another annotation, "
                                    "of a identifier lookup match")


def write_run(path, cases, conditions=None):
    """A bench.py results directory: cases are (question, condition, rep, events)."""
    (path / "run.json").write_text(json.dumps({
        "experiment": {"name": "hard-v1",
                       "conditions": conditions or {"no-mcp": False, "with-mcp": True}},
        "questions": [{"id": q, "prompt": HARD_PROMPTS.get(q, "")} for q in HARD_PROMPTS],
        "model": {"label": "fake"}}))
    rows = []
    for qid, cond, rep, events in cases:
        d = path / qid / cond
        d.mkdir(parents=True, exist_ok=True)
        (d / f"rep_{rep}.jsonl").write_text("\n".join(json.dumps(e) for e in events) + "\n")
        rows.append({"question": qid, "condition": cond, "rep": rep, "exit_code": "0", "status": "ok"})
    with open(path / "results.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def message(text=None, stop="stop", thinking=None):
    content = ([{"type": "text", "text": text}] if text is not None else []) + \
              ([{"type": "thinking", "thinking": thinking}] if thinking else [])
    return {"type": "message_end", "message": {"role": "assistant", "stopReason": stop,
                                               "content": content}}


def tool(text, args=None):
    return [{"type": "tool_execution_start", "toolCallId": "1", "toolName": "mcp__legumista__x",
             "args": args or {"genes": "Glyma.19G023400"}},
            {"type": "tool_execution_end", "toolCallId": "1", "toolName": "mcp__legumista__x",
             "result": {"content": [{"type": "text", "text": text}]}}]


class Runs(unittest.TestCase):
    def test_a_results_directory(self):
        error = {"type": "message_end", "message": {
            "role": "assistant", "stopReason": "error", "content": [],
            "errorMessage": "Upstream error: unexpected tokens remaining in message header"}}
        cases = [
            ("H-5", "no-mcp", "001", [message("FINAL ANSWER: FT-like; Y85")]),
            ("H-5", "with-mcp", "001", tool("MKH...protein text") + [message("FINAL ANSWER: TFL1-like; H85")]),
            ("H-8", "with-mcp", "001", tool("x") + [message("Copy number of a repeat.\nFINAL ANSWER: NONE")]),
            ("H-1", "with-mcp", "001", tool("phavu.G19833.gnm2.ann1.Phvul.001G189200")
             + [message("Let me look this up.", "toolUse"), message(stop="length", thinking="I recall... " * 50)]),
            ("H-2", "with-mcp", "001", tool("no match") + [message("Glyma.19G023400: no match.\nFINAL ANSWER: NONE")]),
            ("H-3", "with-mcp", "001", tool("x") + [error]),
            ("H-7", "no-mcp", "001", [message(thinking="Use web to browse.")]),
        ]
        with tempfile.TemporaryDirectory() as tmp:
            write_run(Path(tmp), cases)
            graded = {(r["question"], r["condition"]): r for r in G.load_run(Path(tmp), HARD)}
        self.assertEqual(graded[("H-5", "no-mcp")]["outcome"], "wrong")
        self.assertEqual(graded[("H-5", "with-mcp")]["outcome"], "correct")
        self.assertEqual(graded[("H-8", "with-mcp")]["outcome"], "correct")
        self.assertEqual(tuple(graded[("H-1", "with-mcp")][k] for k in ("outcome", "code")),
                         ("declined", "truncated"))
        self.assertEqual(tuple(graded[("H-2", "with-mcp")][k] for k in ("code", "queried")),
                         ("asserted_none", "Glyma.19G023400"))
        err = graded[("H-3", "with-mcp")]
        self.assertEqual((err["outcome"], err["code"], err["score"]), ("wrong", "error", -1.0))
        self.assertIn("message header", err["reason"])
        self.assertEqual(tuple(graded[("H-7", "no-mcp")][k] for k in ("outcome", "code")), ("wrong", "error"))
        self.assertEqual({r["scoring"] for r in graded.values()}, {"final-answer-v1"})

    def test_a_run_is_defined_by_its_question_folders(self):
        answer = [message("FINAL ANSWER: Phvul.001G189200")]
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)
            write_run(path, [("H-1", "no-mcp", "001", answer)])
            (path / "elsewhere" / "H-1" / "no-mcp").mkdir(parents=True)        # not a question folder
            (path / "elsewhere" / "H-1" / "no-mcp" / "rep_002.jsonl").write_text("")
            self.assertEqual(len(G.load_run(path, HARD)), 1)
            with open(path / "results.csv", "a") as f:                         # listed, not on disk
                f.write("H-1,no-mcp,002,0,ok\n")
            with self.assertRaises(SystemExit):
                G.load_run(path, HARD)
            (path / "results.csv").write_text("question,condition,rep,exit_code,status\n")
            with self.assertRaises(SystemExit):                                # on disk, not listed
                G.load_run(path, HARD)

    def test_the_cli_grades_both_conditions_alike(self):
        answer = [message("Could be Glyma.01G123456.\nFINAL ANSWER: NONE")]
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)
            write_run(path, [("H-8", "no-mcp", "001", answer), ("H-8", "with-mcp", "001", answer)])
            output = path / "graded.csv"
            with mock.patch.object(sys, "argv", ["grade_hard.py", str(path), "-o", str(output)]), \
                    redirect_stdout(io.StringIO()):
                G.main()
            with output.open(newline="") as source:
                graded = list(csv.DictReader(source))
        self.assertEqual([row["outcome"] for row in graded], ["correct", "correct"])
        self.assertEqual({row["unsupported"] for row in graded}, {"Glyma.01G123456"})

    def test_default_keys_follow_the_experiment(self):
        with tempfile.TemporaryDirectory() as tmp:
            for name in ("easy-v1", "hard-v1"):
                d = Path(tmp) / name
                d.mkdir()
                (d / "run.json").write_text(json.dumps({"experiment": {"name": name}}))
                self.assertEqual(G.default_keys([d]).name, f"{name}-keys.json")
            with self.assertRaises(SystemExit):
                G.default_keys([Path(tmp) / "easy-v1", Path(tmp) / "hard-v1"])


if __name__ == "__main__":
    unittest.main()
