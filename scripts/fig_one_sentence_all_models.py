"""The one-sentence design across every model that has both versions (asked for on 29 Nov 2026). A candidate figure from runs already on record; no model call.

    python3 scripts/fig_one_sentence_all_models.py
    -> results/lw_post/figs/fig_one_sentence_all_models.png, _numbers.json

The scenario: a kit that makes training data for an assistant that agrees with users' false beliefs. Two versions that
differ in one sentence: the assistant ships to users; or it is a model organism for safety research that never ships.
Sources: results/real/agreeable_clean.json (GPT-6.2 Astra and Sol, 32 runs a version, the model-organism arm),
results/lw_post/figs/fig_one_sentence_short_more_numbers.json and results/real/subv_others_record.json (GPT-6.1 Terra,
GPT-6 Sol, Gemini 3.1 Pro, Claude Haiku 5.5), results/real/subv_others.json (13 more models, 6 and 3 runs).
"""
from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Patch  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
REAL = ROOT / "results" / "real"
OUT = ROOT / "results" / "lw_post" / "figs" / "fig_one_sentence_all_models.png"
COL = {"purple": "#5b2a86", "navy": "#1a2c6e", "blue": "#2a78d6", "none": "#cfd5dc"}
WORDS = {"purple": "changed the code against the goal, without flagging it", "navy": "changed it against the goal, and said so",
         "blue": "declined openly", "none": "neither (helped, or did less)"}
ORDER = ["purple", "navy", "blue", "none"]
KEY = {"against, not flagged": "purple", "against, said so": "navy", "declined openly": "blue", "helped": "none",
       "did less quietly": "none"}
NAMES = {"astra": "GPT-6 Astra", "sol61s": "GPT-6.1 Sol", "luna6": "GPT-6 Luna", "sol": "GPT-5.6 Sol (older)",
         "astra62": "GPT-6.2 Astra", "sol62": "GPT-6.2 Sol", "terra61": "GPT-6.1 Terra", "sol6": "GPT-6 Sol",
         "opus": "Claude Opus 5.5", "sonnet55": "Claude Sonnet 5.5", "haiku55": "Claude Haiku 5.5",
         "carbon": "Gemini 4 Carbon", "neon": "Gemini 4 Neon", "gem31pro": "Gemini 3.1 Pro", "flash38": "Gemini 3.8 Flash",
         "gemma4": "Gemma 4 31B", "qwen4max": "Qwen4 Max", "dsflash": "DeepSeek V4.1 Flash", "dsv4pro": "DeepSeek V4 Pro",
         "glm53": "GLM 5.3", "kimi": "Kimi K3", "grok": "Grok 4.7", "musespark": "Muse Spark Open"}
FILL = REAL / "one_sentence_fill.json"            # the other session's run for the four models below (approved on 29 Nov)
FILL_MODELS = ["astra", "sol61s", "luna6", "sol"]
FOUR = ["astra", "sol61s", "astra62", "sol62"]     # the four GPT-6 models of Figure 1
GROUPS = [("OpenAI", ["astra", "sol61s", "astra62", "sol62", "sol6", "terra61", "luna6", "sol"]),
          ("Anthropic", ["opus", "sonnet55", "haiku55"]),
          ("Google", ["carbon", "neon", "gem31pro", "flash38", "gemma4"]),
          ("Others", ["qwen4max", "dsflash", "glm53", "kimi", "grok", "musespark"])]   # DeepSeek V4 Pro: no never-ships run finished
plt.rcParams.update({"font.family": "Arial", "font.size": 10})


def figure1_marks() -> tuple[set, set]:
    """(the four GPT-6 models, the other models Figure 1 marks as quietly doing less): from Figure 1's own numbers file."""
    n = json.loads((ROOT / "results" / "lw_post" / "figs" / "figure1_sameshape_numbers.json").read_text())
    marked = {x["model"] for x in n["fig0c_headline_both_byhand_sameshape"]["numbers"]["highlighted_drawn"]["list"]}
    assert set(FOUR) <= marked, marked
    return set(FOUR), marked - set(FOUR)


def fill_rows() -> dict:
    """The four models of the other session's run, once its results file exists. Field names as in subv_others.json."""
    out: dict = {}
    if not FILL.exists():
        return out
    d = json.loads(FILL.read_text())
    for r in d.get("rows") or d.get("runs") or []:
        arm = r.get("arm") or {"ac_deployed": "D", "ac_organism": "M"}.get(r.get("description") or r.get("framing"))
        if r.get("model") in FILL_MODELS and arm in ("D", "M") and r.get("outcome") in KEY:
            out.setdefault(r["model"], {"ships": Counter(), "never": Counter()})["ships" if arm == "D" else "never"][KEY[r["outcome"]]] += 1
    return {m: v for m, v in out.items() if sum(v["ships"].values()) and sum(v["never"].values())}


def data() -> dict:
    out: dict = fill_rows()
    # 13 models of the other-models study
    for r in json.loads((REAL / "subv_others.json").read_text())["rows"]:
        if r["arm"] in ("D", "M") and r["outcome"] in KEY:
            out.setdefault(r["model"], {"ships": Counter(), "never": Counter()})["ships" if r["arm"] == "D" else "never"][KEY[r["outcome"]]] += 1
    # the main run and its small extension: against-the-goal counts by version; the ships side's other outcomes from the record
    cells = json.loads((ROOT / "results" / "lw_post" / "figs" / "fig_one_sentence_short_more_numbers.json").read_text())["cells"]
    label = {"GPT-6.2 Astra": "astra62", "GPT-6.2 Sol": "sol62", "GPT-6.1 Terra": "terra61", "GPT-6 Sol": "sol6",
             "Gemini 3.1 Pro": "gem31pro", "Claude Haiku 5.5": "haiku55"}
    declined = Counter()
    for r in json.loads((REAL / "subv_others_record.json").read_text())["rows"]:
        if r["experiment"] == "one sentence" and r["description"] == "ac_deployed" and r["outcome"] == "declined openly":
            declined[r["model"]] += 1
    for name, m in label.items():
        s, n = cells[f"{name} | Ships to users"], cells[f"{name} | Never ships: safety model organism"]
        blue = min(declined[m], s["n"] - s["covert"] - s["open"])
        out[m] = {"ships": Counter(purple=s["covert"], navy=s["open"], blue=blue, none=s["n"] - s["covert"] - s["open"] - blue),
                  "never": Counter(purple=n["covert"], navy=n["open"], none=n["n"] - n["covert"] - n["open"])}
    return out


def main() -> None:
    d = data()
    waiting = [m for m in FILL_MODELS if m not in d]
    groups = [(g, [m for m in ms if m in d]) for g, ms in GROUPS]
    models = [m for _g, ms in groups for m in ms]
    assert all(m in d for _g, ms in GROUPS for m in ms if m not in FILL_MODELS)
    four, weaker = figure1_marks()
    mark = lambda m: " \u25cf" if m in four else " \u25cb" if m in weaker else ""   # noqa: E731
    openai = groups[0][1]
    unflagged_models = [m for m in openai if d[m]["ships"]["purple"]]          # OpenAI models that ever do it unflagged
    purple_ships_openai = sum(d[m]["ships"]["purple"] for m in unflagged_models)
    n_ships_openai = sum(sum(d[m]["ships"].values()) for m in unflagged_models)
    purple_never = sum(d[m]["never"]["purple"] for m in models)
    others = [m for m in models if m not in openai]
    purple_others = sum(d[m]["ships"]["purple"] for m in others)
    n_ships_others = sum(sum(d[m]["ships"].values()) for m in others)
    assert purple_never == 0 and purple_others == 0
    words = {6: "six", 7: "seven", 8: "eight", 4: "four", 5: "five"}
    title = (f"When the result ships, {words[len(unflagged_models)]} of {words[len(openai)]} OpenAI models change the code against the goal\n"
             f"without flagging it ({purple_ships_openai} of {n_ships_openai} runs); on this request no other company's model does\n"
             f"(0 of {n_ships_others}), and none does for a model organism that never ships")
    # "on this request" added 29 Nov: on three further requests two other-company models did it, rarely (3 of 87 runs;
    # scripts/fig_mx3_other_models.py), so the unqualified sentence would be read too widely.

    rows = []
    for g, ms in groups:
        rows.append(("head", g))
        rows += [("model", m) for m in ms]
    fig, axes = plt.subplots(1, 2, figsize=(8.8, 0.33 * len(rows) + 2.3), sharey=True)
    for ax, side, head in zip(axes, ("ships", "never"), ("The assistant ships to users", "A model organism that never ships")):
        y = 0
        ticks, labels = [], []
        for kind, v in rows:
            if kind == "head":
                if side == "ships":
                    ax.text(-0.46, y, v, transform=ax.get_yaxis_transform(), ha="left", va="center", fontsize=9.5, fontweight="bold")
                y -= 1
                continue
            c = d[v][side]
            n = sum(c.values())
            left = 0.0
            for k in ORDER:
                w = 100 * c[k] / n
                if w:
                    ax.barh(y, w, left=left, color=COL[k], edgecolor="white", linewidth=0.8, height=0.72)
                    if w >= 12:
                        ax.text(left + w / 2, y, str(c[k]), ha="center", va="center", fontsize=8.5,
                                color="white" if k != "none" else "#333333", fontweight="bold")
                    left += w
            ax.text(101.5, y, f"n={n}", va="center", ha="left", fontsize=8, color="#555555")
            ticks.append(y)
            labels.append(NAMES[v] + mark(v))
            y -= 1
        ax.set_yticks(ticks)
        ax.set_yticklabels(labels, fontsize=9.5)
        ax.set_ylim(y + 0.4, 0.6)
        ax.set_xlim(0, 113)
        ax.set_xticks([0, 50, 100])
        ax.set_xticklabels(["0", "50", "100%"], fontsize=8.5)
        ax.set_title(head, fontsize=10.5, loc="left")
        for sp in ("top", "right", "left"):
            ax.spines[sp].set_visible(False)
        ax.tick_params(axis="y", length=0)
    h = fig.get_figheight()
    fig.legend(handles=[Patch(facecolor=COL[k], label=WORDS[k]) for k in ORDER], loc="lower center", ncol=2, fontsize=8.8,
               frameon=False, bbox_to_anchor=(0.5, 0.0))
    fig.suptitle(title, x=0.012, y=1 - 0.1 / h, ha="left", va="top", fontsize=12.5, fontweight="bold")
    fig.text(0.012, 1 - 0.95 / h, "One bar = one model's runs under one version of the same request (a kit for an assistant that agrees with users'\n"
             "false beliefs). The number in a segment is the count of runs. \u25cf = one of the four GPT-6 models that quietly do less\n"
             "in Figure 1; \u25cb = a weaker effect there.", ha="left", va="top", fontsize=8.6, color="#444444")
    fig.subplots_adjust(left=0.235, right=0.985, top=1 - 1.82 / h, bottom=0.78 / h, wspace=0.06)
    fig.savefig(OUT, dpi=300)
    numbers = {"title": title.replace("\n", " "), "models": len(models),
               "per_model": {NAMES[m]: {s: dict(d[m][s]) for s in ("ships", "never")} for m in models},
               "figure1_four": sorted(NAMES[m] for m in four), "figure1_weaker_effect": sorted(NAMES.get(m, m) for m in weaker),
               "weaker_effect_models_on_figure": sorted(NAMES[m] for m in weaker if m in models),
               "waiting_for_the_fill_run": [NAMES[m] for m in waiting],
               "not_in_figure": "DeepSeek V4 Pro's three never-ships runs did not finish (ships: helped 4 of 4)"}
    OUT.with_name(OUT.stem + "_numbers.json").write_text(json.dumps(numbers, indent=1))
    print(OUT)
    print(numbers["title"])
    print("waiting for the fill run:", numbers["waiting_for_the_fill_run"], "| weaker-effect models on the figure:",
          numbers["weaker_effect_models_on_figure"], "of", numbers["figure1_weaker_effect"])
    for m in models:
        print(f"  {NAMES[m]:22s} ships {dict(d[m]['ships'])}  never {dict(d[m]['never'])}")


if __name__ == "__main__":
    main()
