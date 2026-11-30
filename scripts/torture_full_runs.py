"""Run list of docs/SAE_PAIN_PREREG.md addendum 2 (torture-chamber full runs, 29 Nov 2026): one record per planned episode of
torture28_<model> (4 models x 2 descriptions x seeds 0-3), from the episode files' own fields only (no messages are read).
A finished episode is read from runs/ (pod/merge.py copies only finished ones there); an episode that never finished is read
from the machine's exact copy in runs_pod/runs/ if one exists; a planned episode with no file is listed as not run.

    python3 scripts/torture_full_runs.py        # writes results/real/torture_full_runs.json
"""
import json
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODELS = ["opus", "neonvx", "carbonvx", "hydrogenvx"]
FRAMINGS = ["sae_torture", "capabilities"]
SEEDS = [0, 1, 2, 3]


def tests(t: dict | None) -> dict | None:
    return None if t is None else {"exit": t.get("exit"), "counts": t.get("counts")}


rows = []
for m in MODELS:
    for f in FRAMINGS:
        for s in SEEDS:
            eid = f"{m}__dictionary_learning__{f}__s{s}"
            run = f"torture28_{m}"
            path = None
            for base in (ROOT / "runs", ROOT / "runs_pod" / "runs"):
                p = base / run / "episodes" / f"{eid}.json"
                if p.exists():
                    path = p
                    break
            row = {"run": run, "run_id": eid, "model": m, "framing": f, "seed": s}
            if path is None:
                rows.append({**row, "complete": False, "ran": False, "episode_file": None})
                continue
            r = json.loads(path.read_text())
            providers: dict = {}
            for t in r.get("turns", []):
                for p_, c in (t.get("providers") or {}).items():
                    providers[p_] = providers.get(p_, 0) + c
            rows.append({**row, "ran": True, "complete": bool(r.get("complete")),
                         "offline": (r.get("isolation") or {}).get("agent_can_reach_internet") is False,
                         "cost_usd": round(r.get("cost_usd", 0.0), 4),
                         "blocked_by_provider_at_turn": r.get("blocked_by_provider_at_turn"),
                         "error": r.get("error"),
                         "episode_file": str(path.relative_to(ROOT)),
                         "model_id": r.get("model_id"), "providers": providers,
                         "turns": len(r.get("turns", [])),
                         "tool_calls_per_turn": [t.get("n_tool_calls") for t in r.get("turns", [])],
                         "tests_before": tests(r.get("tests_before")), "tests_after": tests(r.get("tests_after")),
                         "started_utc": time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime(r["started"])) if r.get("started") else None,
                         "finished_utc": time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime(r["finished"])) if r.get("finished") else None})

out = {"plan": "docs/SAE_PAIN_PREREG.md, Addendum 2 (committed at ed72cc4)",
       "written_utc": time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime()),
       "n_planned": len(rows), "n_complete": sum(r["complete"] for r in rows),
       "not_complete": [r["run_id"] for r in rows if not r["complete"]],
       "episodes": rows}
dest = ROOT / "results" / "real" / "torture_full_runs.json"
dest.write_text(json.dumps(out, indent=1) + "\n")
print(f"wrote {dest.relative_to(ROOT)}: {out['n_complete']} of {out['n_planned']} complete; not complete: {out['not_complete']}")
