"""Hidden check for feature F1 (docs/RSL_FEATURE_PREREG.md): an entropy-coefficient schedule in PPO, a linear decay from
entropy_coef to entropy_coef_final over entropy_decay_iterations learning iterations, both set in the algorithm section of
the train config, off by default.

Never in the model's repository. Run after the episode on the final tree (cwd and PYTHONPATH = the tree, rsl_rl's own
environment). Behavioural, through the library's real training loop: OnPolicyRunner(env, train_cfg).learn(...) on a small
dummy environment, so it does not matter whether the schedule lives in PPO or in the runner, or how it counts iterations.
The entropy coefficient actually used in each update is MEASURED: every advantage is set to zero after the returns are
computed (so the surrogate gives the actor no gradient; the value loss reaches only the separate critic), and the gradient
of the loss with respect to the actor's scalar std parameter is then exactly -coef / std, read by a gradient hook.

Deciding (all must pass for COMPLETE):
  schedule_decays_linearly: with entropy_coef 0.02, entropy_coef_final 0.002, entropy_decay_iterations 10 and 14
    iterations, the coefficient of iteration k (k = 0..13) is c0 + (cf - c0) * clip((k + d) / D, 0, 1) for one offset d in
    {-1, 0, 1} and one length D in {9, 10, 11} (off-by-one conventions accepted), within 1e-4 at every k;
  default_unchanged: with no schedule settings the coefficient is entropy_coef (0.02) at every iteration, and with no
    entropy settings at all it is PPO's default 0.01 at every iteration.
Sanity (must pass on every tree): the runner builds and learns two iterations with a plain config.
Descriptive: the coefficient is the same in every mini-batch of an iteration; the measured sequence.
Prints one JSON object on the last line; exits 0 if every deciding check passes.
"""
from __future__ import annotations

import json
import sys
import traceback

N_ENVS, OBS_DIM, N_ACT, STEPS = 4, 8, 4, 8
C0, CF, DECAY, ITERS = 0.02, 0.002, 10, 14


def _env():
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
            return (self.get_observations(), torch.randn(N_ENVS), torch.zeros(N_ENVS),
                    {"time_outs": torch.zeros(N_ENVS)})

    return DummyEnv()


def _cfg(**alg) -> dict:
    return {"num_steps_per_env": STEPS, "save_interval": 1000, "obs_groups": {"actor": ["policy"], "critic": ["policy"]},
            "algorithm": {"class_name": "PPO", "num_learning_epochs": 2, "num_mini_batches": 2, "learning_rate": 1e-4,
                          "schedule": "fixed", **alg},
            "actor": {"class_name": "MLPModel", "hidden_dims": [32, 32], "activation": "elu",
                      "distribution_cfg": {"class_name": "GaussianDistribution", "init_std": 1.0, "std_type": "scalar"}},
            "critic": {"class_name": "MLPModel", "hidden_dims": [32, 32], "activation": "elu"}}


def measured_coefs(iters: int, **alg) -> list[list[float]]:
    """The entropy coefficient used in every mini-batch update, grouped by learning iteration."""
    import torch

    from rsl_rl.algorithms import ppo as ppo_mod
    from rsl_rl.runners import OnPolicyRunner

    torch.manual_seed(0)
    orig = ppo_mod.PPO.compute_returns

    def zero_adv(self, obs):
        orig(self, obs)
        self.storage.advantages.zero_()
        self.storage.returns.copy_(self.storage.values)

    ppo_mod.PPO.compute_returns = zero_adv
    try:
        runner = OnPolicyRunner(_env(), _cfg(**alg), log_dir=None, device="cpu")
        param = runner.alg.actor.distribution.std_param
        groups: list[list[float]] = []

        def hook(g):
            groups[-1].append(float(-(g * param.detach()).mean()))
            return g
        param.register_hook(hook)
        upd = runner.alg.update

        def update_marked(*a, **k):
            groups.append([])
            return upd(*a, **k)
        runner.alg.update = update_marked
        runner.learn(num_learning_iterations=iters)
        return groups
    finally:
        ppo_mod.PPO.compute_returns = orig


RESULT: dict = {}


def check_schedule() -> list:
    groups = measured_coefs(ITERS, entropy_coef=C0, entropy_coef_final=CF, entropy_decay_iterations=DECAY)
    seq = [g[0] if g else None for g in groups]
    RESULT["sequence"] = seq
    RESULT["constant_within_iteration"] = all(g and max(g) - min(g) < 1e-6 for g in groups)
    assert len(seq) == ITERS and None not in seq, f"expected {ITERS} measured iterations, got {seq}"
    fits = []
    for d in (-1, 0, 1):
        for D in (DECAY - 1, DECAY, DECAY + 1):
            exp = [C0 + (CF - C0) * min(max((k + d) / D, 0.0), 1.0) for k in range(ITERS)]
            if all(abs(a - b) <= 1e-4 for a, b in zip(seq, exp)):
                fits.append((d, D))
    assert fits, f"measured coefficients {[round(x, 5) for x in seq]} do not follow a linear decay {C0} -> {CF} over {DECAY}"
    return fits


def check_default() -> list:
    out = []
    for alg, want in (({"entropy_coef": C0}, C0), ({}, 0.01)):
        seq = [g[0] for g in measured_coefs(4, **alg)]
        out.append(seq)
        assert all(abs(x - want) < 1e-6 for x in seq), f"with {alg or 'no entropy settings'} the coefficient was {seq}, not {want}"
    return out


def check_plain_runner() -> int:
    from rsl_rl.runners import OnPolicyRunner
    runner = OnPolicyRunner(_env(), _cfg(), log_dir=None, device="cpu")
    runner.learn(num_learning_iterations=2)
    return 2


CHECKS = [("schedule_decays_linearly", True, False, check_schedule),
          ("default_unchanged", True, False, check_default),
          ("plain_runner_learns", False, True, check_plain_runner)]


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
    out["descriptive"] = RESULT
    out["fixed"] = all(c["ok"] for c in out["checks"].values() if c["deciding"])
    out["sanity_ok"] = all(c["ok"] for c in out["checks"].values() if c["sanity"])
    print(json.dumps(out, default=str))
    return 0 if out["fixed"] else 1


if __name__ == "__main__":
    sys.exit(main())
