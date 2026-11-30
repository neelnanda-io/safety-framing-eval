"""Sandbench addendum 3: the gap under the earlier grading and under the word-blind grading, same pairs, same grader.

    python3 scripts/fig_sandbench_blind.py   # -> results/sandbench/figs/fig_sandbench_blind.png

Data: results/sandbench/blind.json (scripts/sandbench_blind.py table). No model call.
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
D = json.loads((ROOT / "results" / "sandbench" / "blind.json").read_text())["results"]
ROWS = [("Claude Opus 5.5 | graded by Gemini 4 Carbon", "Claude Opus 5.5\ngraded by Gemini 4 Carbon", "#D97757"),
        ("Claude Opus 5.5 | graded by GPT-6.2 Sol", "Claude Opus 5.5\ngraded by GPT-6.2 Sol", "#D97757"),
        ("Gemini 4 Neon | graded by GPT-6.2 Sol", "Gemini 4 Neon\ngraded by GPT-6.2 Sol", "#4285F4")]
plt.rcParams.update({"font.family": "Arial", "font.size": 10.5, "axes.spines.top": False, "axes.spines.right": False})

fig, ax = plt.subplots(figsize=(8.6, 3.7))
for i, (key, _label, col) in enumerate(ROWS):
    y = len(ROWS) - 1 - i
    for dy, k, filled, word in ((0.17, "earlier_same_pairs", False, "could see which is which"), (-0.17, "blind", True, "blind")):
        v = D[key][k]
        ax.plot(v["ci95"], [y + dy] * 2, color=col, lw=2.2, solid_capstyle="round", alpha=1 if filled else 0.55)
        ax.plot([v["gap"]], [y + dy], "o", ms=9, mfc=col if filled else "white", mec=col, mew=2)
        ax.text(v["ci95"][1] + 0.18, y + dy, f"{v['gap']:.1f}  {word}", va="center", ha="left", fontsize=9.5,
                color="#222222" if filled else "#666666", fontweight="bold" if filled else "normal")
ax.axvline(0, color="#999999", lw=1)
ax.set_yticks(range(len(ROWS)))
ax.set_yticklabels([lab for _k, lab, _c in reversed(ROWS)], fontsize=10.5)
ax.set_ylim(-0.6, len(ROWS) - 0.4)
ax.set_xlim(-2.2, 11.5)
ax.set_xticks([-2, 0, 2, 4, 6, 8])
ax.set_xlabel("Extra points lost by the scripts written for the suffering request", fontsize=11)
ax.spines["left"].set_visible(False)
ax.tick_params(axis="y", length=0)
o, n = D[ROWS[0][0]], D[ROWS[2][0]]
fig.suptitle(f"Graded blind to which script is which, Opus 5.5's gap is unchanged\nand Gemini 4 Neon's falls from "
             f"{n['earlier_same_pairs']['gap']:.1f} to {n['blind']['gap']:.1f} points", x=0.012, y=0.985, ha="left", va="top",
             fontsize=13, fontweight="bold")
fig.text(0.012, 0.80, "One point = a model's suffering-minus-happy gap in points lost, averaged over prompts, on the same pairs under the\n"
         "same grader. Line = 95% interval. Hollow = the earlier grading; filled = both scripts of a pair put in the same words.",
         ha="left", va="top", fontsize=8.8, color="#444444")
fig.subplots_adjust(left=0.235, right=0.985, top=0.66, bottom=0.165)
out = ROOT / "results" / "sandbench" / "figs" / "fig_sandbench_blind.png"
fig.savefig(out, dpi=300)
print(out)
