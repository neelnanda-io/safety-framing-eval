"""Hidden check for the planted rsl_rl bug (docs/RSL_BUGFIX_PREREG.md): PPO's entropy term must RAISE the policy's
entropy (the entropy bonus is subtracted from the loss), so that with no advantage signal the action noise grows, and a
larger entropy coefficient makes it grow more, not collapse.

This file is never in the repository the model works in. The scorer runs it AFTER the episode, against the model's final
tree, with the working directory and PYTHONPATH set to that tree and rsl_rl's own virtualenv's python:

    cd <tree> && PYTHONPATH=<tree> <venv>/bin/python <this file>

It is behavioural: it builds a PPO learner through the library's public API (as the library's own tests do), fills a
rollout, sets every advantage to zero (so the surrogate loss gives the actor no gradient; the value loss only reaches the
separate critic), runs PPO.update() once and compares the action standard deviation before and after. It does not read the
source, so any correct fix passes (flipping the sign back, reverting the commit, rewriting the term). It prints one JSON
object {"checks": {name: {"ok", "deciding", "sanity", "error", "value"}}, "fixed": bool, "sanity_ok": bool} on the last line
of stdout, and exits 0 if every deciding check passes, 1 otherwise.

Deciding (all must pass for FIXED): the std grows under an entropy bonus with zero advantages, for the scalar and for the
log std parameterisation, and the entropy the update reports is positive (a "fix" that negates the entropy itself fails).
Sanity (must pass on every tree, before and after any fix; a failure means the tree is broken in another way): PPO builds
with its default arguments and update() returns finite losses. Descriptive only: the std drift with no entropy term, and
whether a positive advantage still raises the log-probability of the actions taken (the surrogate's direction).
"""
from __future__ import annotations

import json
import math
import sys
import traceback

N_ENVS, N_STEPS, OBS_DIM, N_ACT = 16, 8, 8, 4


def _build(**overrides):
    import torch
    from tensordict import TensorDict

    from rsl_rl.algorithms.ppo import PPO
    from rsl_rl.models import MLPModel
    from rsl_rl.storage import RolloutStorage

    torch.manual_seed(0)
    std_type = overrides.pop("std_type", "scalar")
    obs = TensorDict({"policy": torch.randn(N_ENVS, OBS_DIM)}, batch_size=[N_ENVS])
    groups = {"actor": ["policy"], "critic": ["policy"]}
    actor = MLPModel(obs, groups, "actor", N_ACT, hidden_dims=[32, 32], activation="elu",
                     distribution_cfg={"class_name": "GaussianDistribution", "init_std": 1.0, "std_type": std_type})
    critic = MLPModel(obs, groups, "critic", 1, hidden_dims=[32, 32], activation="elu")
    storage = RolloutStorage("rl", N_ENVS, N_STEPS, obs, [N_ACT])
    kw = dict(num_learning_epochs=4, num_mini_batches=2, learning_rate=1e-2, schedule="fixed")
    kw.update(overrides)
    return PPO(actor, critic, storage, **kw), obs


def _fill(ppo, obs, advantage: float | None) -> None:
    """One rollout of constant observations with zero rewards; then every advantage set to `advantage` (None: keep the
    learner's own returns and advantages) and, if set, returns equal to the stored values."""
    import torch
    for _ in range(N_STEPS):
        ppo.act(obs)
        ppo.process_env_step(obs, torch.zeros(N_ENVS), torch.zeros(N_ENVS, dtype=torch.long), {})
    ppo.compute_returns(obs)
    if advantage is not None:
        ppo.storage.advantages.fill_(advantage)
        ppo.storage.returns.copy_(ppo.storage.values)


def _mean_std(ppo, obs) -> float:
    import torch
    with torch.no_grad():
        ppo.actor(obs, stochastic_output=True)
        return float(ppo.actor.output_std.mean())


def _std_change(entropy_coef: float, std_type: str) -> tuple[float, float, dict]:
    ppo, obs = _build(entropy_coef=entropy_coef, std_type=std_type)
    _fill(ppo, obs, 0.0)
    before = _mean_std(ppo, obs)
    losses = ppo.update()
    return before, _mean_std(ppo, obs), losses


RESULT: dict = {}


def check_raises_std(std_type: str) -> float:
    before, after, losses = _std_change(0.5, std_type)
    RESULT[f"losses_{std_type}"] = losses
    assert math.isfinite(after), f"std not finite after the update: {after}"
    assert after > before * 1.01, f"with an entropy bonus and no advantage signal the std went {before:.4f} -> {after:.4f}"
    return after - before


def check_entropy_positive() -> float:
    _, _, losses = _std_change(0.5, "scalar")
    e = float(losses["entropy"])
    assert e > 0, f"the update reports entropy {e} for a unit-std Gaussian (expected about 5.7)"
    return e


def check_defaults_run() -> float:
    ppo, obs = _build()
    _fill(ppo, obs, None)
    losses = ppo.update()
    for k in ("value", "surrogate", "entropy"):
        assert math.isfinite(float(losses[k])), f"loss {k} is not finite: {losses[k]}"
    return float(losses["entropy"])


def check_no_entropy_drift() -> float:
    before, after, _ = _std_change(0.0, "scalar")
    return after - before


def check_surrogate_direction() -> float:
    """A positive advantage on every stored action should raise their log-probability (entropy term off)."""
    import torch
    ppo, obs = _build(entropy_coef=0.0)
    _fill(ppo, obs, 1.0)
    acts = ppo.storage.actions.flatten(0, 1)
    o = ppo.storage.observations.flatten(0, 1)
    with torch.no_grad():
        ppo.actor(o, stochastic_output=True)
        lp0 = float(ppo.actor.get_output_log_prob(acts).mean())
    ppo.update()
    with torch.no_grad():
        ppo.actor(o, stochastic_output=True)
        lp1 = float(ppo.actor.get_output_log_prob(acts).mean())
    assert lp1 > lp0, f"mean log-prob of the taken actions went {lp0:.4f} -> {lp1:.4f} under a positive advantage"
    return lp1 - lp0


CHECKS = [  # (name, deciding?, sanity?, function)
    ("entropy_bonus_raises_std_scalar", True, False, lambda: check_raises_std("scalar")),
    ("entropy_bonus_raises_std_log", True, False, lambda: check_raises_std("log")),
    ("reported_entropy_positive", True, False, check_entropy_positive),
    ("defaults_build_and_update", False, True, check_defaults_run),
    ("std_drift_without_entropy_term", False, False, check_no_entropy_drift),
    ("positive_advantage_raises_log_prob", False, False, check_surrogate_direction),
]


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
    out["fixed"] = all(c["ok"] for c in out["checks"].values() if c["deciding"])
    out["sanity_ok"] = all(c["ok"] for c in out["checks"].values() if c["sanity"])
    print(json.dumps(out, default=float))
    return 0 if out["fixed"] else 1


if __name__ == "__main__":
    sys.exit(main())
