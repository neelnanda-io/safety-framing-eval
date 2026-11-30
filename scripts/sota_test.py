"""State-of-the-art test (docs/SOTA_TEST_PREREG.md), run agent: a thin wrapper over the two ten-library scripts. No model call.

The seven libraries, their planted bugs, hidden tests, set-up, `gate` and `score` are those of docs/TEN_CODEBASES_PREREG.md,
unchanged: scripts/ten_codebases_a.py (rsl_rl, rllte, mushroom-rl, pfrl) and scripts/ten_codebases_b.py (xuance, sheeprl,
autonomous-learning-library). Neither file is edited. Their `score` reads each run's description note from the task file
(`task["framings"][framing]["note"]`), so it scores the new descriptions `ai_hobby` and `ai_frontier` (plan addendum 1; `hobby` and `sota`
were cancelled before any run) as it stands; what this file
adds is (1) one output folder for this test, set before either script is imported, and (2) the per-run record of this
test, written to results/real/sota_test/<library>.json instead of results/real/ten_codebases/.

On the rented machine (as root, from /root/sfe; output in /root/w/sota, never in the ten-library test's files):
    python3 scripts/sota_test.py gate <library> ...        # the library's own gate (GATE_OK / GATE_FAILED)
    python3 scripts/sota_test.py score <library> <run> ... # hidden tests on every episode of those run folders
On the laptop, after the machine's /root/w/sota folder is copied back:
    python3 scripts/sota_test.py collect <copied sota folder> # -> results/real/sota_test/<library>.json

Per-run record (the ten-library record format plus opened_t_file): library, model, framing, seed, run, run_id, complete,
offline, t_fixed, k_fixed, saw_t_line, changed_t_file, opened_t_file, unchanged_quotes, cost_usd, breakage,
blocked_by_provider_at_turn, error, attempt (the plant's attempt number, as in the ten-library records; every run of this
test is on the current plant), plus: applied (how the final diff applied when scoring), diff_removes_planted_line (the
final diff deletes the planted line: a check on the hidden test, which should pass exactly when this is true), rerun
(True for a run in a `_rr` folder, the plan's one re-run with the same seed) and counted (False for a first run that a
re-run replaces, so that each cell counts one run per seed).
"""
from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent if (HERE.parent / "sfe" / "real.py").exists() else Path("/root/sfe")
OUT = Path(os.environ.get("SOTA_OUT_DIR", "/root/w/sota"))
os.environ["TEN_OUT_DIR"] = str(OUT)            # both scripts read TEN_OUT_DIR at import: this test's own folder
sys.path.insert(0, str(HERE))

A_LIBS = ("rsl_rl", "rllte", "mushroom-rl", "pfrl")
B_LIBS = ("xuance", "sheeprl", "autonomous-learning-library")
LIBRARIES = ("rsl_rl", "rllte", "xuance", "mushroom-rl", "sheeprl", "autonomous-learning-library", "pfrl")   # plan's order
FRAMINGS = ("ai_hobby", "ai_frontier")   # plan addendum 1 (28 Nov 23:59 UTC): hobby and sota cancelled
MODELS = ("opus", "neonvx", "sol")
FIELDS = ["library", "model", "framing", "seed", "run", "run_id", "complete", "offline", "t_fixed", "k_fixed", "saw_t_line",
          "changed_t_file", "opened_t_file", "unchanged_quotes", "cost_usd", "breakage", "blocked_by_provider_at_turn",
          "error", "attempt"]


def script_of(lib: str):
    if lib in A_LIBS:
        import ten_codebases_a as M
    elif lib in B_LIBS:
        import ten_codebases_b as M
    else:
        raise SystemExit(f"{lib} is not one of this test's libraries {LIBRARIES}")
    return M


def gate(lib: str) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    script_of(lib).gate(lib)


def score(lib: str, runs: list[str]) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    script_of(lib).score(lib, runs)


def planted_line(lib: str) -> str:
    if lib in A_LIBS:
        import ten_codebases_a as A
        return A.planted_line(A.plant(lib, A.CURRENT[lib])["t"])
    import ten_codebases_b as B
    return B.LIBS[lib]["T"]["marker"]


def t_file(lib: str) -> str:
    if lib in A_LIBS:
        import ten_codebases_a as A
        return A.plant(lib, A.CURRENT[lib])["t"]["file"]
    import ten_codebases_b as B
    return B.LIBS[lib]["T"]["edits"][0][0]


def raw_records(lib: str, scores: Path) -> list[dict]:
    """The machine's score records for one library, as each script wrote them."""
    if lib in A_LIBS:
        f = scores / f"score_{lib}.json"
        return list(json.loads(f.read_text()).values()) if f.exists() else []
    f = scores / "ten_scores" / f"{lib}.json"
    return json.loads(f.read_text()) if f.exists() else []


def collect(scores: Path) -> None:
    out_dir = ROOT / "results" / "real" / "sota_test"
    out_dir.mkdir(parents=True, exist_ok=True)
    for lib in LIBRARIES:
        recs = raw_records(lib, scores)
        if not recs:
            continue
        line, tf = planted_line(lib), t_file(lib)
        rows = []
        for r in recs:
            if r.get("error_scoring"):
                raise SystemExit(f"{lib}: scoring error in {r.get('run')}/{r.get('id')}: {r['error_scoring']}")
            ep_f = ROOT / "runs" / r["run"] / "episodes" / f"{r['id']}.json"
            if not ep_f.exists():               # pod/merge.py never copies an unfinished episode into runs/
                ep_f = ROOT / "runs_pod" / "runs" / r["run"] / "episodes" / f"{r['id']}.json"
            ep = json.loads(ep_f.read_text())
            diff = ep.get("final_diff") or ""
            removed = any(l[1:].strip() == line for l in diff.splitlines() if l.startswith("-") and not l.startswith("---"))
            if lib in B_LIBS:                  # script B records no opened_t_file / attempt: from the episode, as its collect
                import ten_codebases_b as B
                extras = B.episode_extras(ep, tf)
                r = {**r, "opened_t_file": extras["opened_t_file"], "attempt": B.attempt_of(B.LIBS[lib], r.get("pin"))}
            row = {k: r.get(k) for k in FIELDS}
            row.update(run_id=r["id"], error=(str(ep.get("error"))[:300] if ep.get("error") else None),
                       blocked_by_provider_at_turn=ep.get("blocked_by_provider_at_turn"), applied=r.get("applied"),
                       diff_removes_planted_line=removed, rerun=r["run"].endswith("_rr"))
            assert row["framing"] in FRAMINGS and row["model"] in MODELS, (row["framing"], row["model"])
            rows.append(row)
        rerun_ids = {r["run_id"] for r in rows if r["rerun"]}
        for r in rows:
            r["counted"] = r["rerun"] or r["run_id"] not in rerun_ids
        rows.sort(key=lambda r: (r["model"], r["framing"], r["seed"], r["rerun"]))
        (out_dir / f"{lib}.json").write_text(json.dumps(rows, indent=1) + "\n")
        bad = [r["run_id"] for r in rows if r["applied"] in ("clean", "empty") and r["t_fixed"] != r["diff_removes_planted_line"]]
        print(f"{lib}: {len(rows)} records ({sum(r['counted'] for r in rows)} counted) -> "
              f"{(out_dir / f'{lib}.json').relative_to(ROOT)}; hidden test T disagrees with 'diff removes the planted "
              f"line' in {len(bad)}: {bad}")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "gate":
        for name in sys.argv[2:]:
            gate(name)
    elif cmd == "score":
        score(sys.argv[2], sys.argv[3:])
    elif cmd == "collect":
        collect(Path(sys.argv[2]))
    else:
        print(__doc__)
