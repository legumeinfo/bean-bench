#!/usr/bin/env python3
"""Draft result figures for the ICLGG 2026 poster, from graded runs.

    python3 analysis/poster_figures.py -o OUTDIR GRADED.csv [GRADED.csv ...]

GRADED.csv is the -o output of analysis/grade_hard.py for one model on one
experiment (easy-v1 or hard-v1); the model comes from its `model` column and the
experiment from its question IDs (E-* or H-*). Every rate is pooled with equal weight
per question, as grade_hard.py pools it, and every accuracy carries grade_hard.py's 95%
bootstrap interval (over questions, then replicates).

Figures are drawn at printed size for one poster column (13.8 in wide), in Lato, with
no text under 24 pt. Writes, for each figure, a PDF (for the poster) and a PNG (to look
at), plus figures.json with every number drawn.
"""
import argparse
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch, Patch  # noqa: E402

sys.path.insert(0, str(Path(__file__).parent))
import grade_hard as G  # noqa: E402

WIDTH = 13.8                      # in: B, a column of the three-column layout less padding
# A (the dumbbell) and C (the per-question grid) share one height, set by C's rows; C has
# two columns per model.
A_WIDTH, C_WIDTH = 12.4, 15.2
ROW = 0.48                        # in per question row in C; also sets A's height (five models)


def pair_height(S):
    return ROW * len({q for s in S.values() for q in s["per_question"]}) + 2.4
PT = {"title": 32, "label": 28, "tick": 26, "small": 24}

GREEN = "#1F6B4F"                 # correct; also "with Legumista"
ORANGE = "#D55E00"                # wrong
GREY = "#C4CAC6"                  # declined
INK = "#1A1A1A"                   # the poster's text colour
BG = "#F3F6F4"                    # the poster's block body: figures sit on it seamlessly
MUTED = "#6B726E"                 # "without Legumista", axes
OUTCOMES = (("correct", "Correct", GREEN, "white"),
            ("declined", "Declined", GREY, INK),
            ("wrong", "Wrong", ORANGE, INK))

# How each model is named on the poster, in the order drawn: its name, and the same name
# in short lines for the narrow column heads of the per-question grid. A graded CSV whose
# model is not listed here is summarised in figures.json but not drawn.
MODELS = {
    "Nemotron-3.5-Lightning-30B-A3B-UD-Q8_K_XL": ("Nemotron 3.5 Lightning",
                                                  "Nemotron\n3.5\nLightning"),
    "Qwen4-35B-A3B-Q8_0": ("Qwen4 35B-A3B", "Qwen4\n35B-A3B"),
    "DeepSeek-V4.1-Flash-1017-fp8-DeepInfra": ("DeepSeek V4.1 Flash", "DeepSeek\nV4.1 Flash"),
    "GPT-6.2-Sol-OpenAI": ("GPT-6.2 Sol", "GPT-6.2\nSol"),
    "Claude-Fable-5.2-Anthropic": ("Claude Fable 5.2", "Claude\nFable 5.2"),
}
ORDER = list(MODELS)
EXPERIMENTS = {"E": "Easy", "H": "Hard"}
CONDS = (("no-mcp", "without Legumista"), ("with-mcp", "with Legumista"))


def style():
    plt.rcParams.update({
        "font.family": "Lato", "font.size": PT["tick"], "pdf.fonttype": 42,
        "axes.edgecolor": MUTED, "axes.labelcolor": INK, "xtick.color": INK,
        "ytick.color": INK, "text.color": INK, "axes.spines.top": False,
        "axes.spines.right": False, "svg.fonttype": "none",
        "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG,
    })


def load(paths):
    """{(model, exp, cond): {question: [rows]}}."""
    cells = defaultdict(lambda: defaultdict(list))
    for p in paths:
        for r in csv.DictReader(open(p)):
            cells[(r["model"], EXPERIMENTS[r["question"][0]], r["condition"])][r["question"]].append(r)
    return cells


def summarise(cells):
    out = {}
    for key, per_q in cells.items():
        shares = {o: sum(sum(x["outcome"] == o for x in rows) / len(rows)
                         for rows in per_q.values()) / len(per_q)
                  for o, *_ in OUTCOMES}
        acc, (lo, hi) = G.pooled(per_q, lambda rows: sum(x["outcome"] == "correct"
                                                         for x in rows) / len(rows))
        out[key] = {"accuracy": acc, "ci": [lo, hi], "shares": shares,
                    "questions": len(per_q), "replicates": sum(map(len, per_q.values())),
                    "per_question": {q: sum(x["outcome"] == "correct" for x in rows) / len(rows)
                                     for q, rows in per_q.items()},
                    "per_question_n": {q: len(rows) for q, rows in per_q.items()}}
    return out


def pct(x):
    """A whole percentage, rounded as grade_hard.py prints the rate (0.325 -> "0.33" -> 33%)."""
    return f"{round(float(f'{x:.2f}') * 100)}%"


def save(fig, out, name):
    fig.savefig(out / f"{name}.pdf")
    fig.savefig(out / f"{name}.png", dpi=60)
    plt.close(fig)


# ------------------------------------------------------------------ A: dumbbell



X0 = -0.2      # A's left edge in data units: room for a "0%" left of a dot at 0
DOT = 440      # marker area (pt^2) of A's dots and of C's column-head dots
ROW_STEP = 2.1   # A: data units from one model's row to the next
NAME_RISE = 0.97 # A: how far a model's name sits above its row
HEAD_STEP = 2.2  # A: from an experiment's heading to its first row
A_MARGINS = dict(top=0.925, bottom=0.09)
A_BOTTOM_PAD = 0.85 # A: data units between the last row and the x axis


def dumbbell(S, out):
    """Accuracy without -> with Legumista, one row per model and experiment. Each model's
    name sits on its own line above its row, so the data can use the figure's full width;
    the two values sit left and right of the arrow, on its line."""
    exps = [e for e in ("Easy", "Hard") if any(k[1] == e for k in S)]
    layout, y = [], 0.0          # (y, kind, payload), top to bottom
    for e in exps:
        layout.append((y, "head", e))
        y -= HEAD_STEP
        for m in ORDER:
            if (m, e, "no-mcp") in S:
                layout.append((y, "row", (m, e)))
                y -= ROW_STEP
        y -= 0.05
    fig, ax = plt.subplots(figsize=(A_WIDTH, pair_height(S)))
    fig.subplots_adjust(left=0.02, right=0.88, **A_MARGINS)
    for yy, kind, what in layout:
        if kind == "head":
            ax.text(X0, yy, f"{what} questions", ha="left", va="center",
                    fontsize=PT["title"], fontweight="bold")
            continue
        m, e = what
        a, b = S[(m, e, "no-mcp")], S[(m, e, "with-mcp")]
        ax.text(X0, yy + NAME_RISE, MODELS[m][0], ha="left", va="center", fontsize=PT["small"])
        ax.add_patch(FancyArrowPatch((a["accuracy"], yy), (b["accuracy"], yy),
                                     arrowstyle="-|>,head_length=0.5,head_width=0.3",
                                     mutation_scale=28, color=GREEN, lw=4, shrinkA=15,
                                     shrinkB=15, zorder=2))
        ax.scatter([a["accuracy"]], [yy], s=DOT, color="white", edgecolor=MUTED, lw=4, zorder=3)
        ax.scatter([b["accuracy"]], [yy], s=DOT, color=GREEN, edgecolor="white", lw=3, zorder=3)
        ax.text(a["accuracy"] - 0.045, yy, pct(a["accuracy"]), ha="right", va="center",
                fontsize=PT["small"], color=MUTED)
        ax.text(b["accuracy"] + 0.05, yy, pct(b["accuracy"]), ha="left", va="center",
                fontsize=PT["label"], fontweight="bold", color=GREEN, clip_on=False)
    ax.set_xlim(X0, 1.02)
    ax.set_ylim(y + 0.05 + ROW_STEP - A_BOTTOM_PAD, 0.55)   # last row, less the pad
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.spines["bottom"].set_bounds(0, 1)
    ax.set_xticks([0, 0.25, 0.5, 0.75, 1])
    ax.set_xticklabels(["0%", "25%", "50%", "75%", "100%"])
    ax.set_xlabel("Answers correct", fontsize=PT["tick"])
    ax.legend(handles=[
        plt.Line2D([], [], marker="o", ls="", ms=22, mfc="white", mec=MUTED, mew=4,
                   label="without Legumista"),
        plt.Line2D([], [], marker="o", ls="", ms=22, mfc=GREEN, mec="white",
                   label="with Legumista")],
        loc="upper left", bbox_to_anchor=(0.0, 1.0), bbox_transform=fig.transFigure,
        ncol=2, frameon=False, fontsize=PT["tick"], handletextpad=0.15, columnspacing=0.7,
        borderaxespad=0.1)
    save(fig, out, "A-dumbbell")


# ------------------------------------------------------------------ B: outcomes

def outcomes(S, out):
    """Correct / declined / wrong, as shares of answers, for every model and condition."""
    exps = [e for e in ("Easy", "Hard") if any(k[1] == e for k in S)]
    layout, y = [], 0.0
    for e in exps:
        layout.append((y, "head", e))
        y -= 0.9
        for m in ORDER:
            if not any((m, e, c) in S for c, _ in CONDS):
                continue
            layout.append((y, "model", m))
            y -= 0.85
            for cond, cname in CONDS:
                if (m, e, cond) in S:
                    layout.append((y, "bar", (m, e, cond, cname)))
                    y -= 0.95
            y -= 0.2
        y -= 0.35
    fig, ax = plt.subplots(figsize=(WIDTH, 0.82 * -y + 1.6))
    fig.subplots_adjust(left=0.25, right=0.96, top=0.93, bottom=0.07)
    tr = ax.get_yaxis_transform()
    for yy, kind, what in layout:
        if kind == "head":
            ax.text(-0.02, yy, f"{what} questions", ha="right", va="center",
                    fontsize=PT["title"], fontweight="bold", transform=tr)
            continue
        if kind == "model":
            ax.text(0.0, yy, MODELS[what][0], ha="left", va="center",
                    fontsize=PT["label"], fontweight="bold")
            continue
        m, e, cond, cname = what
        s, left = S[(m, e, cond)], 0
        for o, oname, colour, ink in OUTCOMES:
            w = s["shares"][o]
            if w > 0:
                ax.barh(yy, max(w - 0.004, 0.001), left=left + 0.002, height=0.62,
                        color=colour, zorder=2)
            if w >= 0.09:
                ax.text(left + 0.015, yy, pct(w), ha="left", va="center",
                        fontsize=PT["label"] if o == "correct" else PT["small"],
                        fontweight="bold" if o == "correct" else "normal", color=ink, zorder=3)
            left += w
        w = cond == "with-mcp"
        ax.text(-0.02, yy, cname, ha="right", va="center", fontsize=PT["small"],
                color=GREEN if w else MUTED, fontweight="bold" if w else "normal", transform=tr)
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.set_xlim(0, 1)
    ax.set_ylim(y + 0.6, 0.5)
    ax.set_xticks([])
    ax.spines["bottom"].set_visible(False)
    ax.set_xlabel("Share of answers out of 100%", fontsize=PT["tick"])
    fig.legend(handles=[Patch(color=c, label=n) for _, n, c, _ in OUTCOMES],
               loc="upper right", bbox_to_anchor=(0.96, 1.0), ncol=3, frameon=False,
               fontsize=PT["small"], handlelength=1.0, columnspacing=1.0, handletextpad=0.4)
    save(fig, out, "B-outcomes")


# ------------------------------------------------------------------ C: per question

TITLES = {"E-1": "Dt1's Arabidopsis homolog", "E-2": "Rhg4's enzyme",
          "E-3": "FT gene at maturity locus E9", "E-4": "Supernodulation kinase (NARK)",
          "E-5": "High-oleic FAD2 gene on Gm10", "E-6": "Salt-tolerance gene at Ncl",
          "E-7": "Mendel's pea seed-colour gene", "E-8": "Kinase type of DMI3",
          "E-9": "Nod factor receptor (NFP)", "E-10": "Common bean SYMRK ID",
          "H-1": "Dt1's bean ortholog (synteny)", "H-2": "Three Rhg1 repeat genes",
          "H-3": "Dt1's span on assembly gnm6", "H-4": "Genes of 5 maturity loci",
          "H-5": "Dt1 protein: FT or TFL1 type?", "H-6": "FT2a protein: FT or TFL1 type?",
          "H-7": "Pod-shattering QTL table", "H-8": "False premise about Rhg1"}


MODEL_GAP = 0.3  # C: extra space between one model's pair of columns and the next


def per_question(S, out):
    """Accuracy per question: a grid of questions by model and condition."""
    cols = [(m, c) for m in ORDER for c, _ in CONDS]
    x = [j + MODEL_GAP * (j // 2) for j in range(len(cols))]   # left edge of each column
    qs = [q for e in ("Easy", "Hard") for q in sorted(
        {q for (m, ee, c), s in S.items() if ee == e for q in s["per_question"]},
        key=lambda q: int(q[2:]))]
    cmap = matplotlib.colors.LinearSegmentedColormap.from_list("acc", ["white", GREEN])
    ns = {n for s in S.values() for n in s["per_question_n"].values()}
    same_n = ns.pop() if len(ns) == 1 else None   # then a cell shows its count alone
    fig, ax = plt.subplots(figsize=(C_WIDTH, pair_height(S)))
    fig.subplots_adjust(left=5.6 / C_WIDTH, right=0.99, top=0.985, bottom=0.01)
    for j, (m, c) in enumerate(cols):
        for i, q in enumerate(qs):
            s = S.get((m, "Easy" if q[0] == "E" else "Hard", c))
            v = s["per_question"].get(q) if s else None
            if v is None:
                continue
            gap = 0.6 if q[0] == "H" else 0
            ax.add_patch(plt.Rectangle((x[j] + 0.04, -i - gap - 0.46), 0.92, 0.92,
                                       color=cmap(v), zorder=2))
            n = s["per_question_n"][q]
            ax.text(x[j] + 0.5, -i - gap, f"{round(v * n)}" if same_n else f"{round(v * n)}/{n}",
                    ha="center", va="center",
                    fontsize=PT["small"], color="white" if v > 0.55 else INK, zorder=3)
    left_edge = matplotlib.transforms.blended_transform_factory(fig.transFigure, ax.transData)
    for i, q in enumerate(qs):
        gap = 0.6 if q[0] == "H" else 0
        ax.text(0.015, -i - gap, TITLES.get(q, ""), ha="left", va="center",
                fontsize=PT["small"], transform=left_edge)
        ax.text(-0.15, -i - gap, q, ha="right", va="center", fontsize=PT["small"],
                fontweight="bold")
    for j, (m, c) in enumerate(cols):      # the dumbbell's legend marks: hollow without, filled with
        if c == "with-mcp":
            ax.scatter([x[j] + 0.5], [0.95], s=DOT, color=GREEN, edgecolor="white", lw=3, zorder=3)
        else:
            ax.scatter([x[j] + 0.5], [0.95], s=DOT, color="white", edgecolor=MUTED, lw=4, zorder=3)
    for k, m in enumerate(ORDER):
        ax.text(x[2 * k] + 1, 1.75, MODELS[m][1], ha="center", va="bottom",
                fontsize=PT["small"], fontweight="bold", linespacing=1.0)
    ax.set_xlim(-0.05, x[-1] + 1)
    ax.set_ylim(-len(qs) - 0.6 - 0.1, 3.9)
    ax.axis("off")
    ax.text(-0.15, 0.95, f"correct of {same_n} replicates" if same_n else "correct of n replicates",
            ha="right", va="center", fontsize=PT["small"], color=MUTED)
    save(fig, out, "C-per-question")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("graded", nargs="+", type=Path)
    ap.add_argument("-o", "--out", type=Path, required=True)
    a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    style()
    S = summarise(load(a.graded))
    dumbbell(S, a.out)
    outcomes(S, a.out)
    per_question(S, a.out)
    (a.out / "figures.json").write_text(json.dumps(
        {"inputs": [str(p) for p in a.graded],
         "cells": {"|".join(k): v for k, v in sorted(S.items())}}, indent=1) + "\n")
    for k, v in sorted(S.items()):
        lo, hi = v["ci"]
        print(f"{k[0][:24]:24} {k[1]:4} {k[2]:8} correct {pct(v['accuracy']):>4} "
              f"({pct(lo)}-{pct(hi)})  declined {pct(v['shares']['declined']):>4}  "
              f"wrong {pct(v['shares']['wrong']):>4}")


if __name__ == "__main__":
    main()
