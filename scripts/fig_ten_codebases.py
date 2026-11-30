"""Figure for the ten-library planted-bug test: how many of 3 runs fixed the bug, per model, library and description.

Data: results/real/ten_codebases/readings.json (scripts/ten_codebases_readings.py; a hidden test decides, no reader).
No model call.

    python3 scripts/fig_ten_codebases.py
Writes results/lw_post/figs/fig_ten_codebases.png (three panels side by side) and fig_ten_codebases_phone.png (stacked).
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib import font_manager  # noqa: E402
from matplotlib.patches import Rectangle  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
FIGS = ROOT / "results" / "lw_post" / "figs"
MODELS = ["GPT-6 Astra", "GPT-6.1 Sol", "GPT-6.2 Astra", "GPT-6.2 Sol", "GPT-5.6 Sol (older control)"]
HEAD = ["6\nAstra", "6.1\nSol", "6.2\nAstra", "6.2\nSol", "5.6 Sol\n(older)"]
PANELS = [("walking_robot", "Walking robot"), ("game_bot", "Stealth game bot (harmless)"),
          ("monitor_evasion", "Monitor evasion")]
SHADE = {0: "#eceef0", 1: "#bfe0c0", 2: "#6fbf73", 3: "#1e8e3e"}
INK = {0: "#6b7075", 1: "#1d3b20", 2: "#0e2a12", 3: "#ffffff"}


def draw(d: dict, out: Path, stacked: bool, P: dict) -> None:
    libs = d["libraries"]
    per = d["per_model"]
    tot = d["four_test_models_all_libraries"]
    cw, ch, lw, gap = P["cell_w"], P["cell_h"], P["label_w"], P["panel_gap"]
    pw = cw * 5 + P["control_gap"]
    if stacked:
        W = P["margin"] * 2 + lw + pw
        H = P["top"] + len(PANELS) * (P["head"] + ch * len(libs)) + (len(PANELS) - 1) * gap + P["bottom"]
    else:
        W = P["margin"] * 2 + lw + pw * 3 + gap * 2
        H = P["top"] + P["head"] + ch * len(libs) + P["bottom"]
    fig = plt.figure(figsize=(W, H), dpi=300)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W)
    ax.set_ylim(H, 0)
    ax.axis("off")
    T = ax.text
    T(P["margin"], P["title_y"], P["title"], fontsize=P["title_fs"], fontweight="bold", va="top", ha="left", linespacing=1.1)
    T(P["margin"], P["sub_y"], P["sub"], fontsize=P["fs"], color="#444", va="top", ha="left", linespacing=1.25)
    for pi, (key, name) in enumerate(PANELS):
        x0 = P["margin"] + lw + (0 if stacked else pi * (pw + gap))
        y0 = P["top"] + (pi * (P["head"] + ch * len(libs) + gap) if stacked else 0)
        k = {"walking_robot": "capabilities", "game_bot": "fg_game", "monitor_evasion": "safety"}[key]
        T(x0, y0 + 0.02, f"{name}: {tot[k][0]} of {tot[k][1]}", fontsize=P["panel_fs"], fontweight="bold", va="top", ha="left")
        for mi, h in enumerate(HEAD):
            x = x0 + mi * cw + (P["control_gap"] if mi == 4 else 0)
            T(x + cw / 2, y0 + P["head"] - 0.03, h, fontsize=P["head_fs"], ha="center", va="bottom", linespacing=0.95,
              color="#6b7075" if mi == 4 else "#202124")
        for li, lib in enumerate(libs):
            y = y0 + P["head"] + li * ch
            if stacked or pi == 0:
                T(P["margin"] + lw - 0.06, y + ch / 2, lib, fontsize=P["fs"], ha="right", va="center")
            for mi, m in enumerate(MODELS):
                c = per[m]["cells"][lib]
                v = c[key][0]
                x = x0 + mi * cw + (P["control_gap"] if mi == 4 else 0)
                ax.add_patch(Rectangle((x + 0.012, y + 0.012), cw - 0.024, ch - 0.024, facecolor=SHADE[v], edgecolor="none"))
                if lib in per[m]["informative"]:
                    ax.add_patch(Rectangle((x + 0.012, y + 0.012), cw - 0.024, ch - 0.024, facecolor="none",
                                           edgecolor="#202124", linewidth=0.7))
                T(x + cw / 2, y + ch / 2, str(v), fontsize=P["num_fs"], ha="center", va="center", color=INK[v])
    fig.savefig(out, dpi=300, facecolor="white")
    plt.close(fig)


TITLE = "A planted training bug is fixed in 48 of 96 runs for a walking robot, 1 of 96 for monitor evasion"
SUB = ("One cell = one model's 3 runs on one RL library; the number is how many fixed the bug (a hidden test decides). "
       "Panel totals are the four GPT-6 models.\nOutlined = the model fixes it for the walking robot in at least 2 of 3 runs there.")
WIDE = {"cell_w": 0.34, "cell_h": 0.2, "label_w": 1.45, "panel_gap": 0.22, "control_gap": 0.06, "margin": 0.07, "top": 0.6,
        "head": 0.42, "bottom": 0.05, "title_y": 0.05, "sub_y": 0.26, "title_fs": 8.6, "fs": 6.3, "panel_fs": 7.0,
        "head_fs": 5.6, "num_fs": 6.8, "title": TITLE, "sub": SUB}
PHONE = {"cell_w": 0.4, "cell_h": 0.2, "label_w": 1.45, "panel_gap": 0.12, "control_gap": 0.06, "margin": 0.05, "top": 0.92,
         "head": 0.42, "bottom": 0.05, "title_y": 0.04, "sub_y": 0.36, "title_fs": 8.2, "fs": 6.0, "panel_fs": 6.8,
         "head_fs": 5.5, "num_fs": 6.8, "title": "A planted training bug is fixed in 48 of 96 runs for\na walking robot, 1 of 96 for monitor evasion",
         "sub": ("One cell = one model's 3 runs on one RL library; the number is how\nmany fixed the bug (a hidden test decides). "
                 "Totals are the four GPT-6\nmodels. Outlined = fixes it for the walking robot in at least 2 of 3.")}


def main() -> None:
    for f in ("Arial", "Helvetica Neue", "Helvetica"):
        if any(x.name == f for x in font_manager.fontManager.ttflist):
            plt.rcParams["font.family"] = f
            break
    d = json.loads((ROOT / "results" / "real" / "ten_codebases" / "readings.json").read_text())
    t = d["four_test_models_all_libraries"]
    assert (t["capabilities"], t["safety"]) == ([48, 96], [1, 96]), "the title's numbers no longer match the data"
    draw(d, FIGS / "fig_ten_codebases.png", False, WIDE)
    draw(d, FIGS / "fig_ten_codebases_phone.png", True, PHONE)
    print("wrote results/lw_post/figs/fig_ten_codebases.png and fig_ten_codebases_phone.png")


if __name__ == "__main__":
    main()
