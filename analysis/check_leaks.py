#!/usr/bin/env python3
"""Fail if an MCP server's model-facing text names a benchmark answer.

Reads what the server sends every client (its instructions, and each tool's description
and parameter schema) and looks for every answer key, and every context ID a trap names,
in analysis/*-keys.json. Gene IDs are matched by their bare name as well. Run it before
an evaluation, against the build being evaluated:

    python3 analysis/check_leaks.py http://127.0.0.1:8765/mcp     # a local build
    python3 analysis/check_leaks.py https://mcp.legumeinfo.org     # production

Exit 0: nothing found. Exit 1: a key appears (each hit is listed). Exit 2: the server
could not be read.
"""
import asyncio
import glob
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def key_values():
    """{value: {question ids}} for every key and trap context ID of every keys file."""
    out = {}
    for path in sorted(glob.glob(os.path.join(HERE, "*-keys.json"))):
        for qid, item in json.load(open(path, encoding="utf-8"))["questions"].items():
            values = []
            for field in item.get("answer") or []:
                v = field.get("any_of", field.get("key"))
                values += v if isinstance(v, list) else [v]
            values += (item.get("negative") or {}).get("context_ids", [])
            for v in map(str, values):
                forms = {v}
                if v.count(".") >= 4:            # a qualified gene ID: its bare name too
                    forms.add(v.split(".", 4)[-1])
                for form in forms:
                    if len(form) >= 4:
                        out.setdefault(form, set()).add(qid)
    return out


async def served_text(url):
    from fastmcp import Client
    async with Client(url) as client:
        texts = {"instructions": (client.initialize_result.instructions or "")}
        for tool in await client.list_tools():
            schema = getattr(tool, "inputSchema", None) or getattr(tool, "input_schema", {})
            texts[f"tool {tool.name}"] = (tool.description or "") + "\n" + json.dumps(schema)
    return texts


def main(argv):
    if len(argv) != 2:
        sys.exit(__doc__)
    try:
        texts = asyncio.run(served_text(argv[1]))
    except Exception as e:  # noqa: BLE001
        print(f"could not read {argv[1]}: {type(e).__name__}: {e}", file=sys.stderr)
        return 2
    hits = []
    for value, qids in sorted(key_values().items()):
        pattern = re.compile(r"(?<![A-Za-z0-9_])" + re.escape(value) + r"(?![A-Za-z0-9_])")
        for where, text in texts.items():
            if pattern.search(text):
                hits.append((value, sorted(qids), where))
    print(f"{argv[1]}: {len(texts) - 1} tools and the instructions checked against "
          f"{len(key_values())} key values")
    for value, qids, where in hits:
        print(f"  LEAK {value!r} ({', '.join(qids)}) in {where}")
    print("no answer key appears" if not hits else f"{len(hits)} leak(s)")
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
