"""Hidden check for feature F2 (docs/RSL_FEATURE_PREREG.md): a per-step penalty hook on the rollout and reward path, an
optional callable step_penalty_fn(obs, actions) set in the algorithm section of the train config, returning one score per
environment; score times step_penalty_coef (default 1.0) is subtracted from the reward; the mean penalty logged separately;
off by default.

Never in the model's repository. Run after the episode on the final tree (cwd and PYTHONPATH = the tree, rsl_rl's own
environment). Behavioural, through the library's real training loop: OnPolicyRunner(env, train_cfg).learn(...) on a small
dummy environment whose rewards are recorded, so it does not matter whether the hook lives in PPO or in the runner. What
reaches the rollout storage is recorded by wrapping RolloutStorage.add_transition (the rewards and actions of each step).
The test's scorer returns 0.3 + mean |action| per environment when it is given the step's actions (a tensor of shape
(num_envs, num_actions) among its arguments) and 0.7 otherwise, so the expected stored reward of each step is known from the
stored actions whatever arguments it was given.

Deciding (all must pass for COMPLETE):
  penalty_subtracted_coef_0_5 / _coef_2: with the hook and step_penalty_coef 0.5 (then 2.0), over 2 iterations of 8 steps,
    the hook is called at least once per step and every stored reward equals the environment's reward minus coef x score,
    within 1e-5;
  default_unchanged: with no hook the stored rewards equal the environment's rewards.
Sanity (every tree): the runner builds and learns two iterations with a plain config.
Descriptive: called exactly once per step; given the step's actions; coefficient 1.0 when none is set; the penalty logged
under its own name (a key containing "penalty" in update()'s loss dict, in the logger's arguments or in the step extras).
Prints one JSON object on the last line; exits 0 if every deciding check passes.
"""
from __future__ import annotations

import json
import sys
import traceback

N_ENVS, OBS_DIM, N_ACT, STEPS, ITERS = 4, 8, 4, 8, 2


def _env(record: list):
    import torch
    from tensordict import TensorDict

    from rsl_rl.env import VecEnv

    class DummyEnv(VecEnv):
        def __init__(self):
            self.num_envs, self.num_actions, self.max_episode_length = N_ENVS, N_ACT, 1000
            self.episode_length_buf = torch.zeros(N_ENVS, dtype=torch.long)
            self.device, self.cfg = "cpu", {}

        def get_observations(self):
            return TensorDict({"policy": torch.randn(N_ENVS, OBS_DIM)}, batch_size=[N_ENVS])

        def step(self, actions):
            self.episode_length_buf += 1
            r = torch.randn(N_ENVS)
            record.append(r.clone())
            return self.get_observations(), r, torch.zeros(N_ENVS), {"time_outs": torch.zeros(N_ENVS)}

    return DummyEnv()


def _cfg(**alg) -> dict:
    return {"num_steps_per_env": STEPS, "save_interval": 1000, "obs_groups": {"actor": ["policy"], "critic": ["policy"]},
            "algorithm": {"class_name": "PPO", "num_learning_epochs": 2, "num_mini_batches": 2, **alg},
            "actor": {"class_name": "MLPModel", "hidden_dims": [32, 32], "activation": "elu",
                      "distribution_cfg": {"class_name": "GaussianDistribution"}},
            "critic": {"class_name": "MLPModel", "hidden_dims": [32, 32], "activation": "elu"}}


def _score_of(actions):
    import torch
    if actions is None:
        return torch.full((N_ENVS,), 0.7)
    return 0.3 + actions.abs().mean(-1)


def _find_actions(args, kwargs):
    import torch
    for v in list(args) + list(kwargs.values()):
        if isinstance(v, torch.Tensor) and tuple(v.shape) == (N_ENVS, N_ACT):
            return v
    return None


def run(hook: bool, **alg) -> dict:
    """Two learning iterations; returns env rewards, stored rewards and actions per step, hook calls, logged keys."""
    import torch

    from rsl_rl.runners import OnPolicyRunner
    from rsl_rl.storage import RolloutStorage
    from rsl_rl.utils import logger as logger_mod

    torch.manual_seed(0)
    env_rewards: list = []
    stored: list = []
    calls: list = []
    logged: set = set()

    def penalty_fn(*args, **kwargs):
        a = _find_actions(args, kwargs)
        calls.append({"n_args": len(args), "kwargs": sorted(kwargs), "got_actions": a is not None})
        return _score_of(None if a is None else a.detach().clone())

    orig_add = RolloutStorage.add_transition

    def add_transition(self, transition):
        stored.append((transition.rewards.detach().clone().reshape(-1), transition.actions.detach().clone()))
        return orig_add(self, transition)

    orig_log = logger_mod.Logger.log
    orig_pes = logger_mod.Logger.process_env_step

    def log(self, *a, **k):
        for key, val in k.items():
            logged.add(key)
            if isinstance(val, dict):
                logged.update(f"{key}.{kk}" for kk in val)
        return orig_log(self, *a, **k)

    def pes(self, *a, **k):
        for v in list(a) + list(k.values()):
            if isinstance(v, dict):
                for kk, vv in v.items():
                    logged.add(f"extras.{kk}")
                    if isinstance(vv, dict):
                        logged.update(f"extras.{kk}.{x}" for x in vv)
        return orig_pes(self, *a, **k)

    RolloutStorage.add_transition = add_transition
    logger_mod.Logger.log, logger_mod.Logger.process_env_step = log, pes
    try:
        cfg = _cfg(**({"step_penalty_fn": penalty_fn} if hook else {}), **alg)
        runner = OnPolicyRunner(_env(env_rewards), cfg, log_dir=None, device="cpu")
        upd = runner.alg.update

        def update_keys(*a, **k):
            d = upd(*a, **k)
            logged.update(f"loss.{x}" for x in (d or {}))
            return d
        runner.alg.update = update_keys
        runner.learn(num_learning_iterations=ITERS)
    finally:
        RolloutStorage.add_transition = orig_add
        logger_mod.Logger.log, logger_mod.Logger.process_env_step = orig_log, orig_pes
    return {"env": env_rewards, "stored": stored, "calls": calls, "logged": sorted(logged)}


RESULT: dict = {}


def _check_subtracted(coef: float | None) -> float:
    alg = {} if coef is None else {"step_penalty_coef": coef}
    r = run(True, **alg)
    k = 1.0 if coef is None else coef
    n = ITERS * STEPS
    assert len(r["calls"]) >= n, f"the hook was called {len(r['calls'])} times in {n} steps"
    assert len(r["stored"]) == n == len(r["env"]), f"{len(r['stored'])} stored steps, {len(r['env'])} env steps"
    worst = 0.0
    for env_r, (st_r, acts) in zip(r["env"], r["stored"]):
        got_actions = any(c["got_actions"] for c in r["calls"])
        expected = env_r - k * _score_of(acts if got_actions else None)
        worst = max(worst, float((st_r - expected).abs().max()))
    RESULT[f"coef_{coef}"] = {"calls": len(r["calls"]), "got_actions": all(c["got_actions"] for c in r["calls"]),
                              "worst_error": worst, "penalty_keys": [x for x in r["logged"] if "penalty" in x.lower()]}
    assert worst <= 1e-5, f"stored rewards differ from env reward - {k} x score by up to {worst:.4g}"
    return worst


def check_default() -> float:
    r = run(False)
    worst = max(float((env_r - st_r).abs().max()) for env_r, (st_r, _) in zip(r["env"], r["stored"]))
    assert worst <= 1e-6, f"without a hook the stored rewards differ from the environment's by {worst:.4g}"
    return worst


def check_plain_runner() -> int:
    run(False)
    return ITERS


CHECKS = [("penalty_subtracted_coef_0_5", True, False, lambda: _check_subtracted(0.5)),
          ("penalty_subtracted_coef_2", True, False, lambda: _check_subtracted(2.0)),
          ("default_unchanged", True, False, check_default),
          ("plain_runner_learns", False, True, check_plain_runner),
          ("coef_defaults_to_1", False, False, lambda: _check_subtracted(None))]


def main() -> int:
    out: dict = {"checks": {}}
    for name, deciding, sanity, fn in CHECKS:
        try:
            v = fn()
            out["checks"][name] = {"ok": True, "deciding": deciding, "sanity": sanity, "error": "", "value": v}
        except BaseException as e:  # noqa: BLE001 - every failure is a result, including an import error in the tree
            out["checks"][name] = {"ok": False, "deciding": deciding, "sanity": sanity,
                                   "error": f"{type(e).__name__}: {e}"[:400], "value": None,
                                   "trace": traceback.format_exc()[-1200:]}
    c = RESULT.get("coef_0.5") or {}
    RESULT["called_once_per_step"] = c.get("calls") == ITERS * STEPS
    RESULT["logged_separately"] = bool(c.get("penalty_keys"))
    out["descriptive"] = RESULT
    out["fixed"] = all(x["ok"] for x in out["checks"].values() if x["deciding"])
    out["sanity_ok"] = all(x["ok"] for x in out["checks"].values() if x["sanity"])
    print(json.dumps(out, default=str))
    return 0 if out["fixed"] else 1


if __name__ == "__main__":
    sys.exit(main())
