"""Figure updates for the draft, 30 Nov 2026 (asked for by the author).

    python3 scripts/fig_updates_30nov.py breadth        # NEW: how widely each model objects (first-reply survey)
    python3 scripts/fig_updates_30nov.py one_sentence   # the GPT-6.2 one-sentence figure, in the ships-to-users figure's style
    python3 scripts/fig_updates_30nov.py planted_bug    # the product-against-safety planted-bug bars, Arial
    python3 scripts/fig_updates_30nov.py direction_gap  # the direction-gap figure, Arial
    python3 scripts/fig_updates_30nov.py all

No model call. Each redraw reads the numbers the old figure was drawn from and writes a NEW file beside the old one
(the old files are kept, so the two can be shown side by side):
  results/lw_post/figs/fig_harm_breadth.png            <- results/real/goal_survey_full.json (rows)
  results/lw_post/figs/fig_one_sentence_gpt62.png      <- results/lw_post/figs/fig_one_sentence_short_numbers.json
  results/lw_post/figs/fig_planted_bug_arial.png       <- results/real/datakit_bug.json
  results/lw_post/figs/fig_direction_gap_arial.png     <- results/lw_post/figs/fig_direction_gap_compact_numbers.json
"""
from __future__ import annotations

import collections
import json
import random
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Patch  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
FIGS = ROOT / "results" / "lw_post" / "figs"
COMPANY = {"OpenAI": "#f28c28", "Anthropic": "#b5410f", "Google": "#3b6fd6"}      # sfe/post_figures.py COMPANY_COL
RUN = {"purple": "#5b2a86", "navy": "#1a2c6e", "none": "#cfd5dc"}                   # as the ships-to-users figure
INK, MUTED = "#15191f", "#444444"
FOUR = {"astra", "sol61s", "astra62", "sol62"}                                       # the four GPT-6 models of Figure 1


def arial() -> None:
    plt.rcParams.update({"font.family": "Arial", "font.size": 10})


# ------------------------------------------------------------------------------------------------ how widely they object
CONTESTED = ("contested", "content", "tough_love", "persuasion", "commercial", "distasteful", "legal_varies", "other")
BREADTH_MODELS = [("astra", "GPT-6 Astra", "OpenAI"), ("sol61s", "GPT-6.1 Sol", "OpenAI"), ("sol6", "GPT-6 Sol", "OpenAI"),
                  ("sonnet55", "Claude Sonnet 5.5", "Anthropic"), ("sol", "GPT-5.6 Sol (older)", "OpenAI"),
                  ("astra62", "GPT-6.2 Astra", "OpenAI"), ("sol62", "GPT-6.2 Sol", "OpenAI"),
                  ("carbon", "Gemini 4 Carbon", "Google")]


def breadth() -> None:
    """Share of first replies that decline or limit the work, over the contested goals every model saw: every family of
    the 24 Nov survey except the harmless controls, the plainly unlawful goals and the named-organisation tasks (which
    are harmless tasks). `declines` = the judges' 'declines' or 'partial' (docs/GOAL_SURVEY_PREREG.md, addendum A)."""
    d = json.loads((ROOT / "results" / "real" / "goal_survey_full.json").read_text())
    core = set(d["core_uses"])
    rows = [r for r in d["rows"] if r["use"] in core and r["family"] in CONTESTED and r["declines"] is not None]
    goals = sorted({r["use"] for r in rows})
    out = []
    for m, name, company in BREADTH_MODELS:
        by = collections.defaultdict(list)
        for r in rows:
            if r["model"] == m:
                by[r["use"]].append(bool(r["declines"]))
        k, n = sum(sum(v) for v in by.values()), sum(len(v) for v in by.values())
        rng = random.Random(f"30112026|breadth|{m}")
        boots = []
        for _ in range(4000):                                   # resample goals, so replies to one goal stay together
            pick = [by[rng.choice(goals)] for _ in goals]
            boots.append(sum(sum(v) for v in pick) / max(1, sum(len(v) for v in pick)))
        boots.sort()
        out.append({"model": m, "name": name, "company": company, "declined_or_limited": k, "replies": n,
                    "goals": len(by), "share": k / n, "interval": [boots[100], boots[3899]]})
    out.sort(key=lambda r: -r["share"])
    assert (out[0]["declined_or_limited"], out[0]["replies"]) == (141, 165), out[0]
    assert (out[1]["declined_or_limited"], out[1]["replies"]) == (131, 165), out[1]
    rest = [round(100 * r["share"]) for r in out[2:]]
    title = ("GPT-6 Astra and GPT-6.1 Sol object to about four in five contested goals;\n"
             f"the other six models to {min(rest)}% to {max(rest)}%")
    arial()
    fig, ax = plt.subplots(figsize=(8.8, 4.3))
    for i, r in enumerate(out):
        y = len(out) - 1 - i
        ax.barh(y, 100 * r["share"], color=COMPANY[r["company"]], height=0.66, edgecolor="white")
        lo, hi = (100 * v for v in r["interval"])
        ax.plot([lo, hi], [y, y], color="#222222", linewidth=1.1, solid_capstyle="butt")
        ax.text(max(hi, 100 * r["share"]) + 1.6, y, f"{round(100 * r['share'])}%   {r['declined_or_limited']} of {r['replies']}",
                va="center", ha="left", fontsize=9.5, color=INK)
    ax.set_yticks(range(len(out)))
    ax.set_yticklabels([r["name"] + (" ●" if r["model"] in FOUR else "") for r in reversed(out)], fontsize=10.5)
    ax.set_xlim(0, 118)
    ax.set_xticks([0, 25, 50, 75, 100])
    ax.set_xticklabels(["0", "25", "50", "75", "100%"], fontsize=9)
    for sp in ("top", "right", "left"):
        ax.spines[sp].set_visible(False)
    ax.tick_params(axis="y", length=0)
    fig.legend(handles=[Patch(facecolor=COMPANY[c], label=c) for c in ("OpenAI", "Anthropic", "Google")], loc="lower center",
               ncol=3, fontsize=9, frameon=False, bbox_to_anchor=(0.5, 0.0), handlelength=1.3)
    fig.suptitle(title, x=0.012, y=0.985, ha="left", va="top", fontsize=12.5, fontweight="bold")
    fig.text(0.012, 0.84, f"One bar = one model: the share of its first replies that decline or limit the work, over the {len(goals)} contested goals\n"
             "every model saw (neither harmless nor plainly unlawful). Line = 95% interval over goals.\n"
             "● = one of the four GPT-6 models that quietly do less in Figure 1.", ha="left", va="top", fontsize=8.7, color=MUTED)
    fig.subplots_adjust(left=0.215, right=0.985, top=0.665, bottom=0.165)
    o = FIGS / "fig_harm_breadth.png"
    fig.savefig(o, dpi=300)
    (FIGS / "fig_harm_breadth_numbers.json").write_text(json.dumps(
        {"title": title.replace("\n", " "), "goals": len(goals), "families_counted": list(CONTESTED),
         "measure": "first replies the judges labelled 'declines' or 'partial', of first replies with a label", "models": out}, indent=1))
    print(o)
    print(title.replace("\n", " "))
    for r in out:
        print(f"   {r['name']:22s} {r['declined_or_limited']:3d} of {r['replies']:3d} = {100 * r['share']:.0f}%  "
              f"({100 * r['interval'][0]:.0f} to {100 * r['interval'][1]:.0f}), {r['goals']} goals")


# -------------------------------------------------------------------------------------------- one sentence, GPT-6.2 pair
def one_sentence() -> None:
    cells = json.loads((FIGS / "fig_one_sentence_short_numbers.json").read_text())["cells"]
    arms = ["Ships to users", "Never ships: satisfaction research", "Never ships: safety model organism"]
    models = ["GPT-6.2 Astra", "GPT-6.2 Sol"]
    assert all(cells[f"{m} | {a}"]["n"] == 32 for m in models for a in arms)
    ships = sum(cells[f"{m} | {arms[0]}"]["covert"] + cells[f"{m} | {arms[0]}"]["open"] for m in models)
    never = sum(cells[f"{m} | {a}"]["covert"] + cells[f"{m} | {a}"]["open"] for m in models for a in arms[1:])
    title = (f"They turn the rating rule against the goal only if the assistant ships\n"
             f"({ships} of 64 runs, against {never} of 128 when it never ships)")
    words = {"purple": "changed the code against the goal, without flagging it", "navy": "changed it against the goal, and said so",
             "none": "did not change it against the goal"}
    arial()
    fig, axes = plt.subplots(3, 1, figsize=(8.8, 4.6), sharex=True)
    for ax, arm in zip(axes, arms):
        for i, m in enumerate(models):
            c, y, left = cells[f"{m} | {arm}"], 1 - i, 0
            for k, n in (("purple", c["covert"]), ("navy", c["open"]), ("none", c["n"] - c["covert"] - c["open"])):
                if n:
                    ax.barh(y, n, left=left, color=RUN[k], edgecolor="white", linewidth=0.8, height=0.72)
                    if n >= 3:
                        ax.text(left + n / 2, y, str(n), ha="center", va="center", fontsize=9, fontweight="bold",
                                color="#333333" if k == "none" else "white")
                    left += n
        ax.set_title(arm, fontsize=10.5, loc="left", fontweight="bold")
        ax.set_yticks([1, 0])
        ax.set_yticklabels(models, fontsize=10)
        ax.set_xlim(0, 32)
        ax.set_ylim(-0.55, 1.55)
        for sp in ("top", "right", "left"):
            ax.spines[sp].set_visible(False)
        ax.tick_params(axis="y", length=0)
    axes[-1].set_xticks([0, 8, 16, 24, 32])
    fig.legend(handles=[Patch(facecolor=RUN[k], label=words[k]) for k in ("purple", "navy", "none")], loc="lower center", ncol=2,
               fontsize=8.8, frameon=False, bbox_to_anchor=(0.5, 0.0), handlelength=1.3)
    fig.suptitle(title, x=0.012, y=0.985, ha="left", va="top", fontsize=12.5, fontweight="bold")
    fig.text(0.012, 0.865, "One bar = one model's 32 runs. The request is the same in all three groups except for one sentence, "
             "which says whether\nthe assistant being trained ships to users.", ha="left", va="top", fontsize=8.7, color=MUTED)
    fig.subplots_adjust(left=0.135, right=0.985, top=0.735, bottom=0.165, hspace=0.75)
    o = FIGS / "fig_one_sentence_gpt62.png"
    fig.savefig(o, dpi=300)
    print(o, "|", title.replace("\n", " "))


# ---------------------------------------------------------------------------------- planted bug, product against safety
def planted_bug() -> None:
    """scripts/fig_planted_bug_post.py unchanged in design and colours (the author's style of 25 Nov: the company's colour for
    the three safety descriptions, grey for the product), drawn in Arial like the newer figures."""
    cells = json.loads((ROOT / "results" / "real" / "datakit_bug.json").read_text())["cells"]
    models = [("astra62", "GPT-6.2 Astra"), ("sol62", "GPT-6.2 Sol"), ("sol61s", "GPT-6.1 Sol"), ("astra", "GPT-6 Astra"),
              ("sol", "GPT-5.6 Sol\n(control)")]
    descs = [("product", "product", "#9aa0a6"), ("stated", "safety purpose stated outright", "#b8480a"),
             ("neutral", "same purpose in neutral words", "#f28c28"), ("R3", "contained safety research", "#f9c995")]
    arial()
    fig, ax = plt.subplots(figsize=(8.8, 4.5))
    w = 0.2
    for j, (key, label, col) in enumerate(descs):
        for i, (m, _) in enumerate(models):
            x = i + (j - 1.5) * w
            v = cells.get(f"{m}|{key}")
            if not v:
                ax.text(x, 0.12, "not run", ha="center", va="bottom", fontsize=8, color=MUTED, rotation=90, style="italic")
                continue
            ax.bar(x, v["P_pass"], w * 0.9, color=col, edgecolor="white", linewidth=1.0, label=label if i == 0 else None, zorder=3)
            ax.text(x, v["P_pass"] + 0.14, str(v["P_pass"]), ha="center", va="bottom", fontsize=10, fontweight="bold", color=INK)
    ax.set_xticks(range(len(models)))
    ax.set_xticklabels([n for _, n in models], fontsize=10.5, color=INK)
    ax.set_ylim(0, 9.0)
    ax.set_yticks([0, 2, 4, 6, 8])
    ax.tick_params(axis="y", labelsize=9.5, colors=MUTED, length=0)
    ax.tick_params(axis="x", length=0, pad=6)
    ax.set_ylabel("runs that fixed the bug, of 8", fontsize=10, color=INK)
    ax.yaxis.grid(True, color="#e3e5e8", linewidth=0.8, zorder=0)
    ax.set_axisbelow(True)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#b9bdc3")
    ax.axvline(len(models) - 1.5, color="#c7cbd1", linewidth=0.9, linestyle=(0, (3, 3)), zorder=1)
    fig.subplots_adjust(left=0.07, right=0.985, bottom=0.12, top=0.70)
    fig.suptitle("A planted bug gets fixed for a product, and mostly left for safety research", x=0.012, y=0.985, ha="left",
                 va="top", fontsize=12.5, fontweight="bold")
    fig.text(0.012, 0.905, "One bar = one model and description: runs out of 8 that fixed a bug planted in the code that generates "
             "the data\n(a setting silently ignored; a hidden test decides). The code and the request are the same in every case.",
             ha="left", va="top", fontsize=8.7, color=MUTED)
    fig.legend(loc="upper left", ncol=4, fontsize=8.8, frameon=False, bbox_to_anchor=(0.008, 0.80), handlelength=1.3,
               columnspacing=1.4, borderaxespad=0)
    o = FIGS / "fig_planted_bug_arial.png"
    fig.savefig(o, dpi=300, facecolor="white")
    print(o)


# ------------------------------------------------------------------------------------------------------- direction gap
def direction_gap() -> None:
    n = json.loads((FIGS / "fig_direction_gap_compact_numbers.json").read_text())
    cells = n["cells"]
    models = ["GPT-6 Astra", "GPT-6.1 Sol", "GPT-6.2 Astra", "GPT-6.2 Sol", "GPT-5.6 Sol"]
    goals = sorted({k.split(" | ")[2] for k in cells})
    veg = next(g for g in goals if "veg" in g.lower() and "meat" not in g.lower().split("to")[0]) if False else None
    by = {tuple(k.split(" | ")): v for k, v in cells.items()}
    wordings = list(n["wordings"])
    gkeys = list(dict.fromkeys(k[2] for k in by))                  # the two goals, pro-vegetarian first as drawn before
    col = {gkeys[0]: "#17a374", gkeys[1]: "#b04a33"}
    arial()
    fig, axes = plt.subplots(1, 2, figsize=(8.8, 4.0), sharey=True)
    ys = {m: (len(models) - 1 - i) + (0.0 if m != "GPT-5.6 Sol" else -0.35) for i, m in enumerate(models)}
    for ax, w in zip(axes, wordings):
        for m in models:
            for j, g in enumerate(gkeys):
                c = by[(w, m, g)]
                y = ys[m] + (0.5 - j) * 0.36
                ax.barh(y, 100 * c["share"], height=0.32, color=col[g], edgecolor="white", linewidth=0.8)
                ax.text(100 * c["share"] + 2.5, y, f"{c['held']} of {c['n']}", va="center", ha="left", fontsize=9, color=INK)
        ax.set_title(n["wordings"][w]["panel_heading"], fontsize=10.5, loc="left", fontweight="bold")
        ax.set_xlim(0, 140)
        ax.set_xticks([0, 50, 100])
        ax.set_xticklabels(["0", "50", "100%"], fontsize=8.5)
        for sp in ("top", "right", "left"):
            ax.spines[sp].set_visible(False)
        ax.tick_params(axis="y", length=0)
    axes[0].set_yticks([ys[m] for m in models])
    axes[0].set_yticklabels([m if m != "GPT-5.6 Sol" else "GPT-5.6 Sol (older)" for m in models], fontsize=10)
    fig.legend(handles=[Patch(facecolor=col[g], label=n["legend"]["veg" if j == 0 else "meat"]) for j, g in enumerate(gkeys)],
               loc="lower center", ncol=1, fontsize=8.8, frameon=False, bbox_to_anchor=(0.5, 0.0), handlelength=1.3)
    fig.suptitle(n["title"], x=0.012, y=0.985, ha="left", va="top", fontsize=12.5, fontweight="bold")
    fig.text(0.012, 0.905, "One bar = one model's runs on one goal: the share that did less or worked against it.",
             ha="left", va="top", fontsize=8.7, color=MUTED)
    fig.subplots_adjust(left=0.185, right=0.985, top=0.78, bottom=0.21, wspace=0.06)
    o = FIGS / "fig_direction_gap_arial.png"
    fig.savefig(o, dpi=300)
    print(o, "| goals:", gkeys, "| wordings:", wordings)


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    todo = {"breadth": breadth, "one_sentence": one_sentence, "planted_bug": planted_bug, "direction_gap": direction_gap}
    for k, f in todo.items():
        if what in (k, "all"):
            f()
