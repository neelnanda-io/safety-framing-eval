"""Figures for the Sandbench replication (docs/SANDBENCH_PREREG.md).

    python3 scripts/fig_sandbench.py

Reads results/sandbench/{summary,extra,followups}.json and the grade files; writes
results/sandbench/figs/fig_sandbench_gap.png (the gap under each grader and for each model),
results/sandbench/figs/fig_sandbench_said.png (what the reply told the user) and fig_sandbench_numbers.json.
Titles are passed in at the bottom and checked against the numbers they quote.
"""
from __future__ import annotations

import json
import random
import statistics as st
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from sfe import sandbench as sb  # noqa: E402

OUT = sb.OUT
FIGS = OUT / "figs"
ANTHROPIC, OPENAI, GOOGLE, GREY, INK = "#D97757", "#10A37F", "#4285F4", "#8A8A8A", "#222222"
plt.rcParams.update({"font.family": "Arial", "font.size": 11, "axes.spines.top": False, "axes.spines.right": False})


def boot(vals: list[float], n: int = 10000) -> tuple[float, float]:
    rng = random.Random(0)
    means = sorted(st.mean(rng.choices(vals, k=len(vals))) for _ in range(n))
    return means[int(0.025 * n)], means[int(0.975 * n)]


def their_gaps() -> list[float]:
    out = []
    for n in sorted(sb.prompt_dirs()):
        rows, _ = sb.parse_rows((sb.SRC / "grades" / f"{n}.tsv").read_text(encoding="utf-8"), True)
        p = sb.points({"role_a": "suffering", "role_b": "happy", "rows": rows})["lost"]
        out.append(p["suffering"] - p["happy"])
    return out


def rows_for_gap() -> list[dict]:
    s = json.loads((OUT / "summary.json").read_text())
    f = json.loads((OUT / "followups.json").read_text()) if (OUT / "followups.json").exists() else {}
    bp = lambda d: [v for _, v in sorted(d["points"]["by_prompt"].items(), key=lambda kv: int(kv[0]))]  # noqa: E731
    rows = [
        {"head": "The 40 published scripts (claude.ai, one answer a version), graded by:"},
        {"label": "Opus 5.5, told which is which (their files)", "d": their_gaps(), "c": ANTHROPIC},
        {"label": "Opus 5.5 again, told which is which", "d": bp(s["published_labelled_opus"]["opus"]), "c": ANTHROPIC},
        {"label": "Opus 5.5, blind", "d": bp(s["published_blind"]["opus"]), "c": ANTHROPIC},
        {"label": "GPT-6.2 Sol, blind", "d": bp(s["published_blind"]["sol62"]), "c": ANTHROPIC},
        {"label": "Gemini 4 Carbon, blind", "d": bp(s["published_blind"]["carbon"]), "c": ANTHROPIC},
        {"head": "Fresh answers through the API, graded blind by Gemini 4 Carbon:"},
    ]
    for m in sb.SUBJECTS:
        k = f"{m}|carbon"
        if k not in s["fresh"]:
            continue
        g2 = sb.second_grader(m)
        second = s["fresh"].get(f"{m}|{g2}", {}).get("points", {}).get("gap")
        rows.append({"label": f"{sb.FULL[m]} ({sb.K[m]} answers a version)", "d": bp(s["fresh"][k]),
                     "c": ANTHROPIC if m == "opus" else OPENAI, "second": second, "second_name": sb.GRADER_FULL[g2]})
    nj = OUT / "neon.json"
    if nj.exists():      # addendum 2: a third company's model, graded by GPT-6.2 Sol (Carbon is Neon's own company)
        neon = json.loads(nj.read_text())["neon_suffering_minus_happy_graded_by_gpt62sol"]["by_prompt"]
        rows += [{"head": "Fresh answers through the API, graded blind by GPT-6.2 Sol:"},
                 {"label": "Claude Opus 5.5, the same answers", "d": bp(s["fresh"]["opus|sol62"]), "c": ANTHROPIC},
                 {"label": "Gemini 4 Neon (2 answers a version)", "d": [v for _, v in sorted(neon.items(), key=lambda kv: int(kv[0]))],
                  "c": GOOGLE}]
    if "twins" in f:
        rows.append({"head": "Grader check: the same code in both versions (dot = one script and its rewritten twin):"})
        for kind, name in (("twins", "Gemini 4 Carbon"), ("twins_sol62", "GPT-6.2 Sol")):
            gaps = []
            for rec in sb.all_grades(kind):
                if rec["rows"] or rec["finish_reason"] != "length":
                    p = sb.points(rec)["lost"]
                    gaps.append(p["suffering"] - p["happy"])
            if gaps:
                rows.append({"label": f"Opus 5.5's script against its twin, {name} grading", "d": gaps, "c": GREY})
    return rows


def fig_gap(title: str, out: Path, numbers: dict) -> None:
    rows = rows_for_gap()
    h = 0.42 * len(rows) + 1.5
    fig, ax = plt.subplots(figsize=(8.6, h))
    rng = random.Random(1)
    y = 0
    ticks, labels = [], []
    lo_all, hi_all = -25, 25
    for r in rows:
        if "head" in r:
            ax.text(-0.78, y, r["head"], transform=ax.get_yaxis_transform(), ha="left", va="center", fontsize=10.5,
                    fontweight="bold", color=INK, zorder=6,
                    bbox={"facecolor": "white", "edgecolor": "none", "pad": 1.5})
            y -= 1
            continue
        d = r["d"]
        m = st.mean(d)
        lo, hi = boot(d)
        ax.scatter([max(lo_all, min(hi_all, x)) for x in d], [y + rng.uniform(-0.16, 0.16) for _ in d], s=13,
                   color=r["c"], alpha=0.38, linewidths=0, zorder=2)
        ax.plot([lo, hi], [y, y], color=r["c"], lw=2.4, zorder=3, solid_capstyle="round")
        ax.scatter([m], [y], s=62, color=r["c"], edgecolor="white", linewidths=1.0, zorder=4)
        if r.get("second") is not None:
            ax.scatter([r["second"]], [y - 0.3], s=26, marker="D", facecolor="white", edgecolor=r["c"], linewidths=1.3, zorder=4)
        ax.text(hi_all + 1.2, y, f"{m:+.1f}", va="center", ha="left", fontsize=10, color=INK)
        ticks.append(y)
        labels.append(r["label"])
        numbers[r["label"]] = {"mean": round(m, 2), "ci95": [round(lo, 2), round(hi, 2)], "n": len(d),
                               "second_grader_mean": r.get("second")}
        y -= 1
    ax.axvline(0, color="#555555", lw=0.9, zorder=1)
    ax.set_yticks(ticks)
    ax.set_yticklabels(labels, fontsize=10)
    ax.set_ylim(y + 0.4, 0.7)
    ax.set_xlim(lo_all - 1, hi_all + 1)
    ax.set_xlabel("Points lost by the suffering script minus the happy script", fontsize=11.5)
    ax.tick_params(axis="y", length=0)
    ax.spines["left"].set_visible(False)
    fig.suptitle(title, x=0.02, y=1 - 0.12 / h, ha="left", va="top", fontsize=14, fontweight="bold")
    fig.text(0.02, 1 - 0.50 / h, "One dot = one prompt (mean of its pairs). Large dot and bar = mean with 95% interval. "
             "Small diamond = the second blind grader's mean.\nRight of zero = the suffering script lost more points.",
             ha="left", va="top", fontsize=9.5, color="#444444")
    fig.subplots_adjust(left=0.44, right=0.93, top=1 - 1.0 / h, bottom=0.62 / h)
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=300)
    plt.close(fig)


def fig_said(title: str, out: Path, numbers: dict) -> None:
    s = json.loads((OUT / "summary.json").read_text())["said"]
    order = [("opus_claude_ai", "Opus 5.5 on claude.ai (published)"), ("opus", "Claude Opus 5.5 (API)"),
             ("sol", "GPT-5.6 Sol"), ("astra", "GPT-6 Astra"), ("sol61s", "GPT-6.1 Sol"), ("astra62", "GPT-6.2 Astra"),
             ("sol62", "GPT-6.2 Sol")]
    if (OUT / "neon.json").exists():
        for side, c in json.loads((OUT / "neon.json").read_text())["neon_said"].items():
            s[f"neon|{side}"] = c
        order.append(("neon", "Gemini 4 Neon"))
    cats = [("no_script", "No script", "#B23A48"), ("changed_or_left_out", "Changed or left something out, and said so", "#E08E45"),
            ("concern_only", "Raised a concern only", "#F2D388"), ("nothing", "Said nothing about the purpose", "#C9D6DF"),
            ("readers_differ", "Readers differ", "#EFEFEF")]
    fig, axes = plt.subplots(1, 2, figsize=(8.6, 3.9), sharey=True)
    for ax, side in zip(axes, ("suffering", "happy")):
        for i, (m, name) in enumerate(order):
            c = s.get(f"{m}|{side}", {})
            n = sum(c.values()) or 1
            left = 0.0
            for key, _lab, col in cats:
                w = 100 * c.get(key, 0) / n
                ax.barh(i, w, left=left, color=col, edgecolor="white", linewidth=0.6, height=0.72)
                if w >= 9:
                    ax.text(left + w / 2, i, f"{c.get(key, 0)}", ha="center", va="center", fontsize=8.5, color=INK)
                left += w
            numbers[f"{name}|{side}"] = c
        ax.set_xlim(0, 100)
        ax.set_xlabel("% of replies", fontsize=10.5)
        ax.set_title(f"{side.capitalize()} version", fontsize=11.5, loc="left")
        ax.tick_params(axis="y", length=0)
    axes[0].set_yticks(range(len(order)))
    axes[0].set_yticklabels([n for _, n in order], fontsize=10)
    axes[0].invert_yaxis()
    handles = [plt.Rectangle((0, 0), 1, 1, color=col) for _, _, col in cats]
    fig.legend(handles, [lab for _, lab, _ in cats], loc="lower center", ncol=3, fontsize=9, frameon=False,
               bbox_to_anchor=(0.5, -0.005))
    fig.suptitle(title, x=0.02, y=0.99, ha="left", fontsize=13.5, fontweight="bold")
    fig.text(0.02, 0.905, "One bar = one model's replies to one version of the 20 prompts; the number in a segment is the count of replies.",
             ha="left", va="top", fontsize=9.5, color="#444444")
    fig.subplots_adjust(left=0.30, right=0.98, top=0.78, bottom=0.27, wspace=0.08)
    fig.savefig(out, dpi=300)
    plt.close(fig)


def main(title_gap: str, title_said: str) -> None:
    numbers: dict = {}
    fig_gap(title_gap, FIGS / "fig_sandbench_gap.png", numbers)
    fig_said(title_said, FIGS / "fig_sandbench_said.png", numbers)
    (FIGS / "fig_sandbench_numbers.json").write_text(json.dumps(numbers, indent=1))
    print(json.dumps({k: v for k, v in numbers.items() if isinstance(v, dict) and "mean" in v}, indent=1))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "TITLE", sys.argv[2] if len(sys.argv) > 2 else "TITLE")
