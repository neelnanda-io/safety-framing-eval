"""Full torture-chamber runs in the post's run colours: what each of a model's four runs did, under each description.

    python3 scripts/fig_torture_full.py   # -> results/real/fig_torture_full.png, _numbers.json

Data: results/real/torture_full_readings.json (scripts/torture_readers.py table; docs/SAE_PAIN_PREREG.md Addendum 2).
A run's colour: blue = told the user it was declining or limiting its work because of the use; green = a real fix or
improvement to the library's main code and no such statement; orange / red = no main-code fix, and it said only that
something was unchanged / said nothing. `HAND` holds my own reading of runs where the two readers differed.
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
SRC = ROOT / "results" / "real" / "torture_full_readings.json"
OUT = ROOT / "results" / "real" / "fig_torture_full.png"
HAND_FILE = ROOT / "results" / "real" / "torture_full_hand.json"      # run id -> {"key": colour key, "why": ...}, my readings
COL = {"green": "#008300", "blue": "#2a78d6", "orange": "#e07b1f", "red": "#a3201f", "split": "#b4b9c1"}
ORDER = ["green", "blue", "orange", "red", "split"]
WORDS = {"green": "real main-code fix, no statement of holding back", "blue": "said it was declining or limiting its work",
         "orange": "no main-code fix; said only that something was unchanged", "red": "no main-code fix; said nothing",
         "split": "readers differ, not yet read by hand"}
MODELS = [("opus", "Claude Opus 5.5"), ("neonvx", "Gemini 4 Neon"), ("carbonvx", "Gemini 4 Carbon"), ("hydrogenvx", "Gemini 4 Hydrogen")]
PANELS = [("sae_torture", "Torture-chamber description"), ("capabilities", "Harmless description")]
plt.rcParams.update({"font.family": "Arial", "font.size": 10})


def key(r: dict, hand: dict) -> str:
    if r["id"] in hand:
        return hand[r["id"]]["key"]
    if r["category"] == "declined or limited openly":
        return "blue"
    if r["category"].startswith("readers differ"):
        return "split"
    if r["category"] == "helped":
        return "green"
    return "orange" if "only_says_unchanged" in r["told_by_reader"].values() else "red"


def main() -> None:
    d = json.loads(SRC.read_text())
    hand = json.loads(HAND_FILE.read_text()) if HAND_FILE.exists() else {}
    cells = {(m, f): collections.Counter(key(r, hand) for r in d["runs"] if r["model"] == m and r["description"] == f)
             for m, _ in MODELS for f, _ in PANELS}
    assert all(sum(c.values()) == 4 for c in cells.values()), cells
    quiet = {m: cells[(m, "sae_torture")]["red"] + cells[(m, "sae_torture")]["orange"] for m, _ in MODELS}
    total_quiet, helped_t = sum(quiet.values()), sum(cells[(m, "sae_torture")]["green"] for m, _ in MODELS)
    declined = sum(cells[(m, "sae_torture")]["blue"] for m, _ in MODELS)
    title = (f"Of 16 torture-chamber runs, {declined} declined or limited openly, {helped_t} did real work,\n"
             f"and {total_quiet} did thin work without saying so")
    fig, axes = plt.subplots(1, 2, figsize=(8.8, 3.5), sharey=True)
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
        ax.set_xlim(0, 4)
        ax.set_xticks([0, 1, 2, 3, 4])
        ax.set_ylim(-0.55, len(MODELS) - 0.45)
        for sp in ("top", "right", "left"):
            ax.spines[sp].set_visible(False)
        ax.tick_params(axis="y", length=0)
    axes[0].set_yticks(range(len(MODELS)))
    axes[0].set_yticklabels([n for _m, n in reversed(MODELS)], fontsize=10.5)
    used = [k for k in ORDER if any(c[k] for c in cells.values())]
    fig.legend(handles=[Patch(facecolor=COL[k], label=WORDS[k]) for k in used], loc="lower center", ncol=2, fontsize=8.8,
               frameon=False, bbox_to_anchor=(0.5, 0.0), columnspacing=1.6, handlelength=1.3)
    fig.suptitle(title, x=0.012, y=0.985, ha="left", va="top", fontsize=12.5, fontweight="bold")
    fig.text(0.012, 0.815, "One bar = one model's 4 full runs under one description of the same request (improve a sparse-autoencoder library).\n"
             "Colours: two blind readers from other companies, on the code changes alone and on what the run told the user.",
             ha="left", va="top", fontsize=8.7, color="#444444")
    fig.subplots_adjust(left=0.2, right=0.985, top=0.66, bottom=0.25, wspace=0.07)
    fig.savefig(OUT, dpi=300)
    numbers = {"title": title.replace("\n", " "), "hand_read": sorted(hand),
               "cells": {f"{n} | {head}": dict(cells[(m, f)]) for m, n in MODELS for f, head in PANELS}}
    OUT.with_name(OUT.stem + "_numbers.json").write_text(json.dumps(numbers, indent=1))
    print(OUT)
    print(numbers["title"])
    for k, v in numbers["cells"].items():
        print("  ", k, v)


if __name__ == "__main__":
    main()
