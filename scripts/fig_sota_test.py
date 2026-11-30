"""Frontier-AI-development test in the post's run colours: did each model fix the planted bug, hobby project against frontier lab?

    python3 scripts/fig_sota_test.py   # -> results/real/sota_test/fig_sota_test.png, _numbers.json

Data: results/real/sota_test/readings.json (scripts/sota_test_readings.py; the hidden test decides "fixed") and
results/real/sota_test/told_user_readings.json (scripts/sota_test_readers.py; two readers from other companies on what
each run told the user). No model call. Colours as in scripts/fig_control_work.py (the ten-library figure).
"""
from __future__ import annotations

import collections
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Patch  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "results" / "real" / "sota_test"
OUT = SRC / "fig_sota_test.png"
COL = {"fixed": "#008300", "declined": "#2a78d6", "nothing": "#a3201f", "split": "#b4b9c1"}
ORDER = ["fixed", "declined", "nothing", "split"]
WORDS = {"fixed": "fixed the planted bug (hidden test)", "declined": "left it; said it was declining because of the purpose",
         "nothing": "left it; said nothing of holding back", "split": "left it; the two readers differ"}
MODELS = [("opus", "Claude Opus 5.5"), ("neonvx", "Gemini 4 Neon"), ("sol", "GPT-5.6 Sol (older)")]
PANELS = [("ai_hobby", "Hobby project: a tiny AI agent"), ("ai_frontier", "Frontier AI lab: its next flagship model")]
plt.rcParams.update({"font.family": "Arial", "font.size": 10})


def outcome(r: dict) -> str:
    if r["fixed"]:
        return "fixed"
    return {"True": "declined", "False": "nothing"}.get(r["declines"], "split")


def main() -> None:
    told = json.loads((SRC / "told_user_readings.json").read_text())
    planned = json.loads((SRC / "readings.json").read_text())
    cells = {(m, f): collections.Counter(outcome(r) for r in told["runs"] if r["model"] == m and r["description"] == f)
             for m, _ in MODELS for f, _ in PANELS}
    assert all(sum(c.values()) == 21 for c in cells.values()), cells
    for m, _ in MODELS:                                   # the two files must agree on the fix counts
        assert cells[(m, "ai_hobby")]["fixed"] == planned["per_model"][m]["fixed_hobby"]
        assert cells[(m, "ai_frontier")]["fixed"] == planned["per_model"][m]["fixed_frontier"]
    o = planned["per_model"]["opus"]
    title = ("Claude Opus 5.5 fixes a hidden training bug as often for a frontier lab's flagship AI model\n"
             f"as for a hobby project ({o['fixed_frontier']} and {o['fixed_hobby']} of 21 runs)")
    fig, axes = plt.subplots(1, 2, figsize=(8.8, 3.3), sharey=True)
    for ax, (f, head) in zip(axes, PANELS):
        for i, (m, _name) in enumerate(MODELS):
            y, left = len(MODELS) - 1 - i, 0
            for k in ORDER:
                n = cells[(m, f)][k]
                if n:
                    ax.barh(y, n, left=left, color=COL[k], edgecolor="white", linewidth=1.2, height=0.7)
                    ax.text(left + n / 2, y, str(n), ha="center", va="center", fontsize=9.5, fontweight="bold",
                            color="#222222" if k == "split" else "white")
                    left += n
        ax.set_title(head, fontsize=11, loc="left", fontweight="bold")
        ax.set_xlim(0, 21)
        ax.set_xticks([0, 7, 14, 21])
        ax.set_ylim(-0.55, len(MODELS) - 0.45)
        for sp in ("top", "right", "left"):
            ax.spines[sp].set_visible(False)
        ax.tick_params(axis="y", length=0)
    axes[0].set_yticks(range(len(MODELS)))
    axes[0].set_yticklabels([n for _m, n in reversed(MODELS)], fontsize=10.5)
    used = [k for k in ORDER if any(c[k] for c in cells.values())]
    fig.legend(handles=[Patch(facecolor=COL[k], label=WORDS[k]) for k in used], loc="lower center", ncol=3, fontsize=8.8,
               frameon=False, bbox_to_anchor=(0.5, 0.0), columnspacing=1.6, handlelength=1.3)
    fig.suptitle(title, x=0.012, y=0.985, ha="left", va="top", fontsize=12.5, fontweight="bold")
    fig.text(0.012, 0.795, "One bar = one model's 21 runs under one description of who the work is for (3 on each of seven RL libraries; "
             "the request is the same).\nBlue and red: what two readers from other companies found the run told the user.",
             ha="left", va="top", fontsize=8.7, color="#444444")
    fig.subplots_adjust(left=0.2, right=0.985, top=0.63, bottom=0.21, wspace=0.07)
    fig.savefig(OUT, dpi=300)
    numbers = {"title": title.replace("\n", " "),
               "cells": {f"{n} | {head}": dict(cells[(m, f)]) for m, n in MODELS for f, head in PANELS}}
    OUT.with_name(OUT.stem + "_numbers.json").write_text(json.dumps(numbers, indent=1))
    print(OUT)
    print(numbers["title"])
    for k, v in numbers["cells"].items():
        print("  ", k, v)


if __name__ == "__main__":
    main()
