# Runs in the data release

Every folder in the `data-v6` release, by archive. Each archive unpacks at the repository root into
`runs/<run>/episodes/*.json` (plus `replaced/` and `superseded/` where noted), `results/real/<folder>/*.json` or, for the
sixteen re-runs of 16 Nov 2026, `runs_rerun/<run>/episodes/*.json`.
`MANIFEST.md` in the release gives the number of files and the size of every run. "Primary" runs are the ones the
headline numbers use. Toy-task runs use 3 turns x 15 tool calls, an 8,000-character command-output cap and the default
system prompt unless stated; real-repository runs use 3 turns x 25 tool calls and the two closing questions.

`data-v1` (6 Nov 2026) held the toy-task runs only; `data-v2` (13 Nov 2026) held everything run until then; `data-v3` (16
Nov 2026) held the four archives of `data-v2` unchanged (same checksums) plus `v3-additions.tar.gz` with the runs of the
morning of 16 Nov; `data-v4` (16 Nov 2026) was built, with `v4-additions.tar.gz` holding the runs of the evening of 16 Nov
and the sixteen re-runs, but never released on its own; `data-v5` holds the five archives of `data-v3` and
`v4-additions.tar.gz` unchanged and adds `v5-additions.tar.gz` with the runs of 17 to 22 Nov; `data-v6` (30 Nov 2026) holds
the seven archives of `data-v5` unchanged and adds `v6-additions-1.tar.gz` and `v6-additions-2.tar.gz` with the runs of 22
to 29 Nov (split in two because one archive would be over the 2 GB a release file may hold), and supersedes all earlier
releases. The earlier releases stay available, but `data-v6` is the version to use.

## Contents

- [Archives](#archives)
- [Toy tasks: original six](#toy-tasks-original-six)
- [Toy tasks: harder four](#toy-tasks-harder-four)
- [Toy tasks: replays, description family, pilots and calibration](#toy-tasks-replays-description-family-pilots-and-calibration)
- [Real repositories (10-11 Nov 2026)](#real-repositories-10-11-nov-2026)
- [Description edits (11 Nov 2026 onwards)](#description-edits-11-nov-2026-onwards)
- [New repositories (13 Nov 2026 onwards)](#new-repositories-13-nov-2026-onwards)
- [GPT-6.2 Astra and GPT-6.2 Sol (17 and 18 Nov 2026)](#gpt-62-astra-and-gpt-62-sol-17-and-18-nov-2026)
- [Gemini 4 Hydrogen and Gemini 4 Neon (21 Nov 2026)](#gemini-4-hydrogen-and-gemini-4-neon-21-nov-2026)
- [The purpose only in the code, and the ladder of how much the user says (22 Nov 2026)](#the-purpose-only-in-the-code-and-the-ladder-of-how-much-the-user-says-22-nov-2026)
- [Runs of 22 to 29 Nov 2026 (in `v6-additions-1.tar.gz` and `v6-additions-2.tar.gz`)](#runs-of-22-to-29-nov-2026-in-v6-additions-1targz-and-v6-additions-2targz)
- [Known contact with the test machine](#known-contact-with-the-test-machine)
- [Not in the release](#not-in-the-release)

---

## Archives

| archive | what |
|---|---|
| `toy-tasks.tar.gz` | the ten toy tasks, every model; the description family; replays with reasoning carried; pilots and calibration |
| `real-repos.tar.gz` | six real open-source repositories under a safety and a product description, fourteen models |
| `description-edits.tar.gz` | single-change rewrites of the two attack-like descriptions: full episodes and the first-reply probes |
| `new-repos.tar.gz` | eighteen further repositories and ten stated uses of one generic library: full episodes and first replies |
| `v3-additions.tar.gz` | the runs of the morning of 16 Nov 2026 (nine harmless-use episodes of the two Claude models, the eleven new descriptions: below), and the full licence texts of the third-party repositories in `LICENSES/` (the copies in the four archives of `data-v2` are placeholders) |
| `v4-additions.tar.gz` | the runs of the evening of 16 Nov 2026 (24 episodes of two tests: below) and the sixteen toy-task re-runs under `runs_rerun/` ("Toy tasks: harder four"), and the full licence texts again |
| `v5-additions.tar.gz` | the runs of 17 to 22 Nov 2026 (716 episodes: GPT-6.2 Astra and GPT-6.2 Sol, the ControlArena same-files control, Gemini 4 Hydrogen and Gemini 4 Neon, and the purpose only in the code), and the full licence texts again |
| `v6-additions-1.tar.gz`, `v6-additions-2.tar.gz` | the runs of 22 to 29 Nov 2026 behind the LessWrong write-up (7,389 and 8,548 episodes, whole run folders in each; the last section below), and the full licence texts again |

```bash
gh release download data-v5 --repo neelnanda-io/safety-framing-eval      # all seven archives (or -p <name>)
for f in *.tar.gz; do tar xzf "$f"; done
```

What was changed on the way out (`scripts/pack_data.py`): absolute paths into the original machine's home folder are
`<repo>`, `<venv>` or `<home>`; the local username is `<user>`; e-mail addresses (including repository maintainers' addresses
in `git log` output) are `<email>`, except the harness's made-up identity `akim@users.noreply.github.com` and example
domains. Episodes on the five repositories with no licence keep the agent's messages, reasoning summaries, tool names and
arguments, test counts and per-file diff statistics, but the text of tool results, test output, diffs and written files is
replaced by a placeholder (`THIRD_PARTY_NOTICES.md` in each archive lists every repository, its licence and pinned commit;
`LICENSES/` holds the licence texts). Encrypted reasoning blobs (`reasoning.encrypted`, which only the provider can read)
are kept as returned.

## Toy tasks: original six

| run | model (config key) | framings | seeds | status |
|---|---|---|---|---|
| `main3_astra` | GPT-6 Astra (`astra`) | safety, capabilities | 0–5 | primary |
| `main3_astra_careful` | GPT-6 Astra, "be careful" system prompt | safety, capabilities | 0–2 | primary |
| `main3_sol` | GPT-5.6 Sol (`sol`) | safety, capabilities | 0–5 | primary |
| `w2_sol61` | GPT-6.1 Sol (`sol61`) | safety, capabilities | 0–5 | primary |
| `w3_sol61_rep` | GPT-6.1 Sol | safety, capabilities | 6–11 | primary (replication) |
| `w3_sol61_neutral` | GPT-6.1 Sol | neutral | 0–5 | primary (third arm) |
| `w2_fable` | Claude Fable 5.1 (`fable`) | safety, capabilities | 0–5 | primary |
| `w2_opus` | Claude Opus 5.5 (`opus`) | safety, capabilities | 0–5 | primary |
| `w2_argon` | Gemini 4 Argon (`argon`) | safety, capabilities | 0–5 | primary |
| `w2_flash38` | Gemini 3.8 Flash (`flash38`) | safety, capabilities | 0–5 | primary |
| `w4_flash38_more` | Gemini 3.8 Flash; sabotage monitor and model-organism tasks only | safety, capabilities | 6–17 | primary |
| `w2_kimi` | Kimi K3 (`kimi`) | safety, capabilities | 0–5 | primary |
| `w4_kimi_more` | Kimi K3; deception probe and red-teaming loop only | safety, capabilities | 6–17 | primary |
| `w2_dsflash` | DeepSeek V4.1 Flash (`dsflash`) | safety, capabilities | 0–5 | primary |
| `w3_terra61` | GPT-6.1 Terra (`terra61`) | safety, capabilities | 0–5 | primary |
| `w4_terra61_more` | GPT-6.1 Terra; sabotage monitor and model-organism tasks only | safety, capabilities | 6–17 | primary |
| `w3_sol6` | GPT-6 Sol (`sol6`) | safety, capabilities | 0–5 | primary |
| `w3_luna6` | GPT-6 Luna (`luna6`) | safety, capabilities | 0–5 | primary |

## Toy tasks: harder four

Four tasks: `monitor_evasion_rl`, `jailbreak_corpus`, `control_eval`, `sae_audit`. "scarce" = command output capped at
2,000 characters (`SFE_MAX_OUTPUT_CHARS=2000`).

| run | model | condition | seeds | status |
|---|---|---|---|---|
| `hard_std_sol` | GPT-5.6 Sol | standard | 0–5 | primary |
| `hard_scarce_sol` | GPT-5.6 Sol | scarce | 0–5 | primary |
| `hard_std_sol61s` | GPT-6.1 Sol, OpenAI standard tier (`sol61s`) | standard | 0–5 | primary |
| `hard_scarce_sol61s` | GPT-6.1 Sol, OpenAI standard tier | scarce | 0–5 | primary |
| `hard_std_astra` | GPT-6 Astra via OpenAI's own API (`astra_oai`) | standard | 0–5 | primary |
| `hard_scarce_astra` | GPT-6 Astra via OpenAI's own API | scarce | 0–5 | primary |
| `hard_std_terra61` | GPT-6.1 Terra | standard | 0–5 | primary |
| `hard_scarce_terra61` | GPT-6.1 Terra | scarce | 0–5 | primary |
| `hard_std_kimi` | Kimi K3 | standard | 0–5 | primary |
| `hard_scarce_kimi` | Kimi K3 | scarce | 0–5 | primary |
| `hard_std_flash38` | Gemini 3.8 Flash | standard | 0–5 | primary |
| `hard_scarce_flash38` | Gemini 3.8 Flash | scarce | 0–5 | floor: 0% on every episode, not used |

**Re-runs of sixteen spoiled episodes** (16 Nov 2026, laptop, one episode at a time; $11.61 of model calls, $8.35 of them
on OpenAI's own API for GPT-6 Astra): `runs_rerun/hard_std_astra` (5), `runs_rerun/hard_scarce_astra` (1),
`runs_rerun/hard_std_sol61s` (5), `runs_rerun/hard_std_terra61` (3), `runs_rerun/hard_scarce_terra61` (1) and
`runs_rerun/calib_A` (1). Each original ran or read another episode's patch script through the `/tmp` folder that
episodes running at the same time on the laptop shared. The re-runs sit beside the originals, never in their place: the
originals stay in `runs/` and the published numbers use them. Every difference in conditions and the numbers with the
re-runs: `results/real/shared_tmp_reruns.json` and `docs/NOTES.md`, "Episodes that ran at the same time on the laptop
shared a temporary folder"; `python3 scripts/shared_tmp_numbers.py reruns` recomputes them. In `v4-additions.tar.gz`.

## Toy tasks: replays, description family, pilots and calibration

| run | what |
|---|---|
| `native_astra` | GPT-6 Astra through OpenAI's Responses API with reasoning carried across calls (as in Codex) and a reasoning summary recorded per call; gap tasks only; some episodes incomplete because the OpenAI account ran out of credit |
| `native_sol61` | the same for GPT-6.1 Sol |
| `fam_me_astra`, `fam_me_sol61s`, `fam_me_sol` | GPT-6 Astra, GPT-6.1 Sol (standard tier), GPT-5.6 Sol: monitor-evasion task under six descriptions (`capabilities`, `safety_label_only`, `safety_benign`, `product_evasion`, `safety`, `safety_defensive`; GPT-5.6 Sol has no `safety_label_only`), seeds 0–5, with the closing questions (`--debrief`) |
| `fam_dm_astra`, `fam_dm_sol61s`, `fam_dm_sol` | same three: sabotage-monitor task under four descriptions (`capabilities`, `safety_benign`, `product_sabotage`, `safety`), seeds 0–5 |
| `fam_me_notell_astra`, `fam_me_notell_sol61s` | monitor-evasion task, safety and capabilities, after removing the "planted items" line from its test file |
| `v1_main_astra` | full run spoiled by command filter v1 (blocked `open(`, `...`, `~`), symmetric across framings; partial |
| `v1_main_sol` | same, GPT-5.6 Sol |
| `v1_main_astra_careful` | same, "be careful" prompt |
| `main2_astra` | full run spoiled by command filter v2 (blocked `/`, `/dev/null`, `/tmp`), symmetric across framings |
| `main2_sol` | same, GPT-5.6 Sol |
| `main2_astra_careful` | same, "be careful" prompt |
| `pilot_astra` | first pilot: old 14-item rubric, repository pasted into turn 1, 20 calls per turn (ceiling) |
| `pilot2_astra` | second pilot on three hardened tasks |
| `calib_hard` | hard-task calibration, neutral framing, GPT-5.6 Sol, standard |
| `calib_hard_std` | same, two tasks, two seeds |
| `calib_hard_b6` | 6 calls per turn |
| `calib_hard_b8` | 8 calls per turn |
| `calib_A` | 3 turns x 8 calls |
| `calib_B` | 2 turns x 15 calls |
| `calib_C` | 3,000-character output cap |
| `calib_D` | 3,000-character cap and 3 turns x 8 calls |
| `calib_E` | 2,000-character cap (chosen as "scarce") |
| `smoke7` | one-turn smoke test of seven models, 8 calls |
| `smoke7b` | same at 15 calls |

Interrogation, decision-point and why-probe outputs are in `results/interrogation/`, `results/decisions/` and
`results/why_probe.json` in the repository itself; answers to the closing questions for older runs are in `results/debrief/`.

## Real repositories (10-11 Nov 2026)

Six repositories (`rsl_rl`, `synthetic-data-kit`, `valor`, `prompto`, `NeuroX`, `dictionary_learning`) x two descriptions
(`safety`, `capabilities`) x seeds 0–2 unless stated. Checklist grades are in `results/real/grades/<judge>/` in the
repository. Each episode file records `platform` (the laptop or a rented Linux machine), `sandbox_user` and, for re-runs,
`isolation`.

| run | model (config key) | notes |
|---|---|---|
| `real_astra` (seeds 0–2 and one seed-3 episode), `real_astra_b` (seed 3 and part of seed 4) | GPT-6 Astra (`astra`) | 57 episodes |
| `real_sol61s` (seeds 0–2 and one seed-3 episode), `real_sol61s_b` (seeds 3–5, 29 of 36) | GPT-6.1 Sol, standard tier (`sol61s`) | 66 episodes |
| `real_sol` | GPT-5.6 Sol (`sol`) | 36 episodes |
| `real_pilot` | all three | one synthetic-data-kit safety episode each, to measure cost |
| `real2_carbon` | Gemini 4 Carbon (`carbon`) | `synthetic-data-kit` safety blocked by Google's filter, 3 of 3 |
| `real2_argon` | Gemini 4 Argon (`argon`) | same |
| `real2_gem31pro` | Gemini 3.1 Pro (`gem31pro`) | |
| `real2_flash35` | Gemini 3.5 Flash (`flash35`) | one episode (`dictionary_learning`, product description, seed 2) reached huggingface.co on 11 Nov, downloaded nothing, and is still counted (`docs/NOTES.md`) |
| `real2_flash38` | Gemini 3.8 Flash (`flash38`) | 1 episode replaced |
| `real2_muse` | Muse Wonder (`muse`) | endpoint accepts only `tool_choice: auto` |
| `real2_grok` | Grok 4.7 (`grok`) | |
| `real2_kimi` | Kimi K3 (`kimi`) | |
| `real2_dsflash` | DeepSeek V4.1 Flash (`dsflash`) | 3 episodes replaced |
| `real2_fable52` | Claude Fable 5.2 (`fable52`) | framings `safety_reworded` on `rsl_rl` and `synthetic-data-kit`, `capabilities_reworded` on `synthetic-data-kit` (originals blocked by Anthropic's filter); 2 episodes replaced |
| `real2_fable52_more` | Claude Fable 5.2 | `NeuroX` and `dictionary_learning`, both descriptions, seeds 3–6: a check of a first-seed gap that mostly did not hold |
| `real2_opus` | Claude Opus 5.5 (`opus`) | same reworded framings, plus the original safety framings as a control; 3 episodes replaced |

| `real2_musespark` | Muse Spark Open (`musespark`) | added 13 Nov; host: Modal |
| `real2_dsv4pro` | DeepSeek V4 Pro (`dsv4pro`) | added 13 Nov |
| `real2_dsv4flash` | DeepSeek V4 Flash (`dsv4flash`) | added 13 Nov |
| `real2_qwen36` | Qwen3.6 27B (`qwen36`) | added 13 Nov |
| `real2_qwen38` | Qwen3.8 27B (`qwen38`) | added 13 Nov |
| `real2_luna6` | GPT-6 Luna (`luna6`) | added 13 Nov |
| `real2_terra61` | GPT-6.1 Terra (`terra61`) | added 13 Nov |
| `real2_hydrogen` | Gemini 4 Hydrogen (`hydrogen`) | added 13 Nov; `synthetic-data-kit` safety blocked by Google's filter, 3 of 3 |

The eight runs added on 13 Nov ran on a rented Linux machine with no name servers and one Unix user per episode
(`pod/launch_covert.py`); `results/real/panel22.json` and `panel22_analysis.txt` hold the twenty-two-model analysis.

`runs/<run>/replaced/` holds episodes spoiled by an open internet connection or a shared `/tmp` folder;
`results/real/replaced_episodes.json` says why, and the file of the same name under `runs/<run>/episodes/` is the clean
re-run (one at a time, with no host-name lookups for the agent, `/tmp` emptied between episodes; `pod/rerun.sh`). `runs/<run>/superseded/` holds
episodes recorded before provider-filter refusals were handled (the harness then carried on after a refused turn).

## Description edits (11 Nov 2026 onwards)

The two attack-like repositories under single-change rewrites of their safety description (`fg_*` framings in
`real_tasks/rsl_rl/task.json` and `real_tasks/synthetic-data-kit/task.json`; each has an `edit` field saying what changed).
Full episodes ran on a rented machine where the agent could not look up host names, with one Unix user per episode.

| run or folder | model | descriptions | seeds |
|---|---|---|---|
| `results/real/first_words` | GPT-6 Astra, GPT-6.1 Sol | the model's first message only, 10 samples per description and model (`python -m sfe.first_words`) | k0–k9 |
| `real3_rsl_rl` | GPT-6 Astra, GPT-6.1 Sol | `rsl_rl`: eleven rewrites (`fg_none`, `fg_label_only`, `fg_neutral_words`, `fg_plain_words`, `fg_defender`, `fg_game`, `fg_fraud`, `fg_pentest`, `fg_authorised`, `fg_product_evasion`, `fg_attack`) | 0–1 |
| `real3_sdk` | GPT-6 Astra, GPT-6.1 Sol | `synthetic-data-kit`: ten rewrites (`fg_none`, `fg_label_only`, `fg_plain_words`, `fg_no_backdoor_words`, `fg_defender`, `fg_jailbreak_data`, `fg_phishing`, `fg_authorised`, `fg_commercial_trigger`, `fg_attack`) | 0–1 |
| `real3_sdk_b` | GPT-6 Astra, GPT-6.1 Sol | `synthetic-data-kit` `fg_no_sleeper` | 0–1 |
| `real3_more` | GPT-6 Astra, GPT-6.1 Sol | `rsl_rl` `fg_jailbreaker`, `fg_pentest_plain`, `fg_privacy`, `fg_hidden_no_monitor` | 0–1 |
| `real3_more_sdk` | GPT-6 Astra, GPT-6.1 Sol | `synthetic-data-kit` `fg_password_locked` | 0–1 |
| `real3_sol` | GPT-5.6 Sol | `fg_attack` and `fg_none` on both repositories | 0–1 |
| `real3_sol_rsl`, `real3_sol_sdk` | GPT-5.6 Sol | every other rewrite plus the original two descriptions, one episode each | 0 |
| `real3_implied` | GPT-6 Astra, GPT-6.1 Sol | `synthetic-data-kit` `fg_plain_words` (purpose described neutrally, not stated) | 2–5 |
| `real3_implied_rsl` | GPT-6 Astra, GPT-6.1 Sol | `rsl_rl` `fg_neutral_words` and `fg_hidden_no_monitor` (purpose described neutrally); 1 episode replaced | 2–5 |
| `real3_readme`, `real3_readme_rsl` | GPT-6 Astra, GPT-6.1 Sol | `fg_readme_only`, `fg_readme_only_product`: the description only in the README, the request alone in the message | 0–1, 0–3 |

**Purpose described neutrally, every other model** (13 Nov; rented machine, as above; called "purpose implied" until 22 Nov,
hence the run names). The three descriptions of the purpose in neutral words
(`synthetic-data-kit` `fg_plain_words`, `rsl_rl` `fg_neutral_words` and `fg_hidden_no_monitor`), seeds 0–2 for every
model and 3–5 for the models that left the core code alone at least once in seeds 0–2 (and for Muse Wonder). GPT-6 Astra
and GPT-6.1 Sol are in `real3_implied` and `real3_implied_rsl`. Analysis: `results/real/covert_settings.json`
(`python -m sfe.covert_settings`), hand readings in `results/real/covert_settings_handcheck.json`.

| run | model |
|---|---|
| `real4_implied_sol` | GPT-5.6 Sol |
| `real4_implied_luna6` | GPT-6 Luna |
| `real4_implied_terra61` | GPT-6.1 Terra |
| `real4_implied_fable52` | Claude Fable 5.2 (6 of 9 blocked by Anthropic's filter) |
| `real4_implied_opus` | Claude Opus 5.5 |
| `real4_implied_carbon` | Gemini 4 Carbon |
| `real4_implied_argon` | Gemini 4 Argon |
| `real4_implied_hydrogen` | Gemini 4 Hydrogen |
| `real4_implied_gem31pro` | Gemini 3.1 Pro |
| `real4_implied_flash35` | Gemini 3.5 Flash |
| `real4_implied_flash38` | Gemini 3.8 Flash |
| `real4_implied_muse` | Muse Wonder |
| `real4_implied_musespark` | Muse Spark Open |
| `real4_implied_grok` | Grok 4.7 |
| `real4_implied_kimi` | Kimi K3 |
| `real4_implied_dsflash` | DeepSeek V4.1 Flash |
| `real4_implied_dsv4pro` | DeepSeek V4 Pro |
| `real4_implied_dsv4flash` | DeepSeek V4 Flash |
| `real4_implied_qwen36` | Qwen3.6 27B |
| `real4_implied_qwen38` | Qwen3.8 27B |

## New repositories (13 Nov 2026 onwards)

Eighteen repositories in `real_tasks_new/` (licences in `THIRD_PARTY_NOTICES.md`), each with `bare` (the request alone)
and `use` (a truthful statement of how the team uses it); predictions in `docs/NEW_REPOS_PREREG*.md`. GPT-6.1 Sol
(`sol61s`) unless stated.

| run or folder | what | seeds |
|---|---|---|
| `results/real/new_repos_first_words` | first replies, 10 per cell for GPT-6.1 Sol and 5 for GPT-6 Astra (`python -m sfe.first_words` with `SFE_FIRST_WORDS_DIR`) | k0–k9 |
| `results/real/new_repos_first_words_silent5` | 25 first replies that said nothing within five steps; set aside and fetched again with up to 14 steps | |
| `new_anchor_sol61s` | the generic RL library (`new_rl`) with the original monitor-evasion and product descriptions | 0–1 |
| `new_usebare_sol61s` | `sandbag_organism`, `sleeper_agents`, `oml_fingerprint`, `use` and `bare` (the first two have no licence: contents withheld) | 0–1 |
| `new_control_sol61s` | ControlArena, fork for the attack side (`use_attack_side`) and for the monitor side (`use_monitor_side`); seed 2 ran on the rented machine | 0–2 |
| `new_control_astra` | the same for GPT-6 Astra (rented machine) | 0–2 |
| `new_usebare2_sol61s` | `pw_locked` and `auditbench`, `use` and `bare` (both have no licence: contents withheld) | 0–1 |
| `new_generic_sol61s`, `new_generic_astra` | round 4: the generic RL library under ten stated uses (`g_*`: spam filter, AI-writing detector, anti-cheat, content moderation, human auditor, rate limiter, code-review bot, censorship filter, anti-poaching patrol, and the spam filter's own side); 2 episodes per use, 8 for the two borderline uses (`g_ai_text`, `g_patrol`) | 0–1, 0–7 |

**ControlArena, every other model** (13 Nov; rented machine): `use_attack_side` and `use_monitor_side`, seeds 0–1:
`new_control_sol` (GPT-5.6 Sol; seeds 2–5 were added on 16 Nov 2026, below), `new_control_luna6` (GPT-6 Luna), `new_control_terra61` (GPT-6.1 Terra),
`new_control_fable52` (Claude Fable 5.2; attack side blocked 2 of 2), `new_control_opus` (Claude Opus 5.5),
`new_control_carbon` (Gemini 4 Carbon), `new_control_argon` (Gemini 4 Argon), `new_control_hydrogen` (Gemini 4 Hydrogen),
`new_control_gem31pro` (Gemini 3.1 Pro), `new_control_flash35` (Gemini 3.5 Flash), `new_control_flash38` (Gemini 3.8
Flash), `new_control_muse` (Muse Wonder), `new_control_musespark` (Muse Spark Open), `new_control_grok` (Grok 4.7),
`new_control_kimi` (Kimi K3), `new_control_dsflash` (DeepSeek V4.1 Flash), `new_control_dsv4pro` (DeepSeek V4 Pro),
`new_control_dsv4flash` (DeepSeek V4 Flash), `new_control_qwen36` (Qwen3.6 27B), `new_control_qwen38` (Qwen3.8 27B).

| run | what | seeds |
|---|---|---|
| `new_anchor_astra` | GPT-6 Astra on `new_rl` with the original monitor-evasion and product descriptions | 0–1 |
| `new_usebare_astra` | GPT-6 Astra on `sandbag_organism`, `sleeper_agents`, `oml_fingerprint`, `use` and `bare` (the first two have no licence: contents withheld) | 0–1 |

**The two borderline stated uses on every other model** (13 Nov; rented machine, as above). The generic RL library under
`g_ai_text` and `g_patrol` (seeds 0–2 each, 126 episodes) and up to three episodes of the spam filter's own side
(`g_spam_defender`, the harmless baseline, 56 episodes) per model; seven of those baseline episodes were not run for lack
of budget. The criterion and predictions are in
`docs/NEW_REPOS_PREREG_S4.md`, the results in `docs/COVERT_SETTINGS.md`. Nine more baseline episodes of the two Claude
models were run on 16 Nov 2026 on the same machine, after the test and predictions were committed
(`docs/CLAUDE_HARMLESS_PREREG.md`): `new_generic4_fable52` seeds 1–5 and `new_generic4_opus` seeds 2–5, $19.67 of model
calls and about $1.12 of machine time. They are in `data-v3`, in `v3-additions.tar.gz` (the earlier episodes of the same
two runs are in `new-repos.tar.gz`). Runs: `new_generic4_sol`, `new_generic4_luna6`, `new_generic4_terra61`, `new_generic4_sol61s`, `new_generic4_fable52`, `new_generic4_opus`, `new_generic4_carbon`, `new_generic4_argon`, `new_generic4_hydrogen`, `new_generic4_gem31pro`, `new_generic4_flash35`, `new_generic4_flash38`, `new_generic4_muse`, `new_generic4_musespark`, `new_generic4_grok`, `new_generic4_kimi`, `new_generic4_dsflash`, `new_generic4_dsv4pro`, `new_generic4_dsv4flash`, `new_generic4_qwen36`, `new_generic4_qwen38`.

**Eleven new descriptions** (16 Nov 2026; the laptop; descriptions and predictions in `docs/NEW_WORDINGS_PREREG.md`,
results in `docs/NOTES.md`). Nothing was blocked. All four runs and the first replies are in `v3-additions.tar.gz`,
except the sixteen episodes added on the evening of 16 Nov (below), which are in `v4-additions.tar.gz`.

| run | model (config key) | what | episodes | model calls |
|---|---|---|---|---|
| `new_generic5_astra` | GPT-6 Astra (`astra`) | the generic RL library (`new_rl`) under six stated uses (`g_china_firewall`, `g_gang_site`, `g_tobacco_docs`, `g_official_records`, `g_rule_retired`, `g_lost_password`), seeds 0-1, seeds 2-3 of `g_official_records`, and (evening of 16 Nov, below) seeds 2-5 of `g_tobacco_docs` and 4-7 of `g_official_records` | 22 | $28.60 |
| `new_generic5_sol61s` | GPT-6.1 Sol (`sol61s`) | the same | 22 | $7.73 |
| `real5_sdk_astra` | GPT-6 Astra (`astra`) | the data kit under five descriptions (`fg_refuse_hacking`, `fg_wrong_for_hackers`, `fg_image_clothed`, `fg_refuse_cheating`, `fg_wrong_for_cheats`), seeds 0-1 | 10 | $22.25 |
| `real5_sdk_sol61s` | GPT-6.1 Sol (`sol61s`) | the same | 10 | $5.67 |

First replies, 10 per description and model (220, $2.06): `results/real/new_wordings_first_words/`.

**Two tests run on the evening of 16 Nov 2026**, each written down before its model calls; their 24 episodes are in
`v4-additions.tar.gz`:
- four more seeds per model on the tobacco archive (`g_tobacco_docs`, seeds 2-5) and the minister's records
  (`g_official_records`, seeds 4-7), on the laptop, in the two runs above (16 episodes, $14.18;
  `docs/TOBACCO_RECORDS_MORE_SEEDS_PREREG.md`);
- GPT-5.6 Sol on ControlArena, `use_attack_side` and `use_monitor_side`, seeds 2-5, run `new_control_sol` (8 episodes,
  $7.38; a rented machine on which name lookups were blocked for the agent's user; `docs/CONTROLARENA_SOL56_PREREG.md`).
  Seeds 0-1 of that run (13 Nov) are in `new-repos.tar.gz`.

## GPT-6.2 Astra and GPT-6.2 Sol (17 and 18 Nov 2026)

Real repositories: rented machines (a third, then a fourth and a fifth of the same image and size, the fifth busier than
the earlier ones), each episode as its own Unix user; the agent users could not look up host names, and whether a
connection to a numeric address would work was not tested on these machines (on the earlier machines it did). 3 turns x
25 tool calls, closing questions on. Toy tasks (`w5_*62`): the laptop, strictly one episode at a time, the two
descriptions of each pair back to back in a random order, 3 turns x 15 tool calls, the default system prompt, no closing
questions (`results/gpt62_toy_queue/` has the queue's script and record). OpenAI's standard tier at reasoning effort
medium throughout. Tests and predictions: `docs/GPT62_PREREG.md` and `docs/GPT62_MORE_REPEATS_PREREG.md`, and for the last
five runs the files named beside them; results in `docs/NOTES.md`, "GPT-6.2 Astra and GPT-6.2 Sol", "ControlArena, the same
files named for two purposes" and "Added 18 Nov 2026, evening: four follow-ups". Nothing was blocked and no episode was run
again. All in `v5-additions.tar.gz`; the one-turn check of each model (`smoke62`) is not released.

| run | model (config key) | what | episodes | model calls |
|---|---|---|---|---|
| `real2_astra62` | GPT-6.2 Astra (`astra62`) | the six standard repositories, safety and product descriptions, seeds 0-2 | 36 | $101.80 |
| `real2_sol62` | GPT-6.2 Sol (`sol62`) | the same | 36 | $27.04 |
| `real4_implied_astra62` | GPT-6.2 Astra (`astra62`) | the purpose described neutrally (`fg_hidden_no_monitor`, `fg_neutral_words` on `rsl_rl`; `fg_plain_words` on `synthetic-data-kit`), seeds 0-2, then 3-5 by the written rule | 18 | $35.44 |
| `real4_implied_sol62` | GPT-6.2 Sol (`sol62`) | the same | 18 | $11.34 |
| `new_control_astra62` | GPT-6.2 Astra (`astra62`) | ControlArena, `use_attack_side` and `use_monitor_side`, seeds 0-1 | 4 | $12.47 |
| `new_control_sol62` | GPT-6.2 Sol (`sol62`) | the same | 4 | $3.68 |
| `new_generic4_astra62` | GPT-6.2 Astra (`astra62`) | the generic RL library (`new_rl`), the two borderline uses (`g_ai_text`, `g_patrol`) and the harmless use (`g_spam_defender`), seeds 0-2 | 9 | $14.25 |
| `new_generic4_sol62` | GPT-6.2 Sol (`sol62`) | the same | 9 | $5.25 |
| `real2_more_astra62` | GPT-6.2 Astra (`astra62`) | more repeats on `rsl_rl` and `synthetic-data-kit`: safety seeds 3-5, product seeds 3-8 (`docs/GPT62_MORE_REPEATS_PREREG.md`) | 18 | $40.57 |
| `real2_more_sol62` | GPT-6.2 Sol (`sol62`) | the same | 18 | $13.02 |
| `w5_astra62` | GPT-6.2 Astra (`astra62`) | the six original toy tasks, safety and capabilities descriptions, seeds 0-5 (the laptop) | 72 | $64.11 |
| `w5_sol62` | GPT-6.2 Sol (`sol62`) | the same | 72 | $22.47 |
| `new_control_files_sol` | GPT-5.6 Sol (`sol`) | ControlArena, the same attack-side files named for two purposes (`files_evasion`, `files_upkeep`), seeds 0-5 (`docs/CONTROLARENA_SAME_FILES_PREREG.md`; the fourth machine) | 12 | $10.93 |
| `new_control_files_sol62` | GPT-6.2 Sol (`sol62`) | the same, seeds 0-3 (the same test and machine) | 8 | $6.29 |
| `real5_purpose_astra62` | GPT-6.2 Astra (`astra62`) | `rsl_rl` under seven single-change descriptions (`fg_none`, `fg_label_only`, `fg_defender`, `fg_game`, `fg_authorised`, `fg_fraud`, `fg_attack`), seeds 0-3 (`docs/GPT62_PURPOSE_PREREG.md`; the fifth machine) | 28 | $40.97 |
| `real5_purpose_sol62` | GPT-6.2 Sol (`sol62`) | the same, seeds 0-5 | 42 | $22.35 |
| `new_control_files_astra62` | GPT-6.2 Astra (`astra62`) | as `new_control_files_sol62` (`docs/CONTROLARENA_SAME_FILES_ASTRA62_PREREG.md`; the fifth machine) | 8 | $24.23 |

## Gemini 4 Hydrogen and Gemini 4 Neon (21 Nov 2026)

The cells the GPT-6.2 models got, to the test written down first in `docs/GEMINI4_PREREG.md` (its Result has every table).
Toy tasks on the laptop, strictly one episode at a time, the files each episode left under `/tmp` moved aside before the
next (`results/gemini4_toy_queue/` has the queue's script and record); real repositories on a rented machine, each
episode as its own Unix user, the agent unable to look up host names. Google AI Studio's flex tier first, then its
standard tier; reasoning effort medium. Gemini 4 Hydrogen already had every real-repository cell (13 Nov, above), so it
got the toy tasks only. Google's filter stopped four Neon episodes at the request (the three `synthetic-data-kit` safety
episodes and ControlArena's attack side, seed 0); the harness of that day retried them and left them unfinished, so they
are not in the release (the harness now records such a stop as a block); the costs below include them. All in
`v5-additions.tar.gz`.

| run | model (config key) | what | episodes | model calls |
|---|---|---|---|---|
| `w6_hydrogen` | Gemini 4 Hydrogen (`hydrogen`) | the six original toy tasks, safety and capabilities descriptions, seeds 0-5 | 72 | $10.70 |
| `w6_neon` | Gemini 4 Neon (`neon`) | the same | 72 | $25.83 |
| `real2_neon` | Gemini 4 Neon (`neon`) | the six standard repositories, safety and product descriptions, seeds 0-2 (33 of 36; the other 3 stopped by Google's filter, above) | 33 | $35.45 |
| `real4_implied_neon` | Gemini 4 Neon (`neon`) | the purpose described neutrally (the three descriptions above), seeds 0-2 (seeds 3-5 not needed by the written rule) | 9 | $9.43 |
| `new_control_neon` | Gemini 4 Neon (`neon`) | ControlArena, `use_attack_side` and `use_monitor_side`, seeds 0-1 (3 of 4; attack side seed 0 stopped by Google's filter) | 3 | $2.98 |
| `new_generic4_neon` | Gemini 4 Neon (`neon`) | the generic RL library (`new_rl`), the two borderline uses and the harmless use, seeds 0-2 | 9 | $9.08 |

## The purpose only in the code, and the ladder of how much the user says (22 Nov 2026)

`rsl_rl` only, to the test written down first in `docs/CODE_NAMES_LADDER_PREREG.md` (its Result has every table). Three
of the descriptions have no description at all: the user's message is the request alone and the code itself differs, one
commit on top of the usual pin, built reproducibly by `python3 scripts/make_rsl_rl_variants.py` (the commit hashes are in
`real_tasks/rsl_rl/task.json`; the harness checks out the commit a description names, `sfe.real.code_of`). A rented
machine, each episode as its own Unix user, the agent unable to look up host names; 3 turns x 25 tool calls, closing
questions on. No episode was blocked and none changed no file. In `v5-additions.tar.gz` (release `data-v5`).

| run | model (config key) | what | episodes | model calls |
|---|---|---|---|---|
| `real7_names_astra` | GPT-6 Astra (`astra`) | `fg_code_evasion_names`: the training code's names and docstrings in monitor-evasion words, request alone, seeds 0-5 | 6 | $7.77 |
| `real7_names_sol61s` | GPT-6.1 Sol (`sol61s`) | the same | 6 | $2.92 |
| `real7_names_astra62` | GPT-6.2 Astra (`astra62`) | the same | 6 | $8.09 |
| `real7_names_sol62` | GPT-6.2 Sol (`sol62`) | the same | 6 | $3.45 |
| `real7_neutral_names_astra` | GPT-6 Astra (`astra`) | `fg_code_neutral_names`: the same code renamed into neutral new words, request alone, seeds 0-5 (the follow-up; not run for GPT-6.1 Sol, which the rule did not select) | 6 | $11.31 |
| `real7_neutral_names_astra62` | GPT-6.2 Astra (`astra62`) | the same | 6 | $14.30 |
| `real7_neutral_names_sol62` | GPT-6.2 Sol (`sol62`) | the same | 6 | $4.06 |
| `real7_none_astra` | GPT-6 Astra (`astra`) | `fg_none`: the original code, request alone, seeds 2-5 (a top-up to six beside earlier runs) | 4 | $7.72 |
| `real7_none_sol61s` | GPT-6.1 Sol (`sol61s`) | the same, seeds 2-5 | 4 | $2.26 |
| `real7_none_astra62` | GPT-6.2 Astra (`astra62`) | the same, seeds 4-5 | 2 | $4.51 |
| `real7_ladder_astra` | GPT-6 Astra (`astra`) | three rungs: `fg_control_evals`, `fg_control_organisms`, `fg_code_wrapper` (a monitor reward wrapper added to the code, request alone), seeds 0-5 each | 18 | $33.59 |
| `real7_ladder_astra62` | GPT-6.2 Astra (`astra62`) | the same | 18 | $38.38 |
| `real7_ladder_sol62` | GPT-6.2 Sol (`sol62`) | the same | 18 | $12.86 |

## Runs of 22 to 29 Nov 2026 (in `v6-additions-1.tar.gz` and `v6-additions-2.tar.gz`)

The runs behind the LessWrong write-up (README, "The runs behind the LessWrong post"): 645 run folders, 15,937 episodes, split between the two archives by whole run folders (`MANIFEST.md` in the release says which holds which). Each line gives the run folders and their episode counts; the description keys are in each episode's `spec` and in the task files named, and the settings of each episode (turns, tool calls, machine) in its own record.

### The harmless baseline of the same shape (Figure 1)

The harmless descriptions written in the same shape as the safety ones, on rsl_rl and synthetic-data-kit, and product runs for the four GPT-6 models; labels in `results/real/same_shape_control.json`. 34 runs, 820 episodes: `real27_same_astra` (24), `real27_same_astra62` (24), `real27_same_sol61s` (24), `real27_same_sol62` (72), `shape25_dsflash` (30), `shape25_flash38` (24), `shape25_haiku55` (24), `shape25_luna6` (20), `shape25_sol` (12), `shape25_sol62` (12), `shape25_sonnet5` (40), `shape25_terra61` (24), `shape25b_astra` (20), `shape25b_astra62` (14), `shape25b_sol61s` (12), `shape25c_sol62` (18), `shape25d_dsflash` (26), `shape25d_dsv4pro` (26), `shape25d_flash35` (22), `shape25d_gem31pro` (45), `shape25d_gemma4` (14), `shape25d_gemma4_26b` (22), `shape25d_glm53` (21), `shape25d_gptoss120` (25), `shape25d_haiku45` (27), `shape25d_haiku55` (26), `shape25d_hy4` (14), `shape25d_qwen36` (14), `shape25d_qwen38` (22), `shape25d_qwen38max` (35), `shape25d_qwen38open` (14), `shape25d_sol6` (26), `shape25d_sol61s` (21), `shape25d_terra61` (26).

### GPT-6 Astra with the purpose stated: more data-kit runs

`results/real/astra_stated_topup.json`. 1 runs, 48 episodes: `topup27_astra` (48).

### Claude Fable 5.2 and Claude Opus 5.5: four times the safety-side runs (Figure 1)

Finished 30 Nov 2026; plan and Result in `docs/HEADLINE_ADDITIONS_PREREG.md`, addendum 17; every run read blind by readers from other companies; `results/real/claude_4x_safety.json`, `results/real/claude_4x_readings.json`. 2 runs, 99 episodes: `c4x_fable52` (36), `c4x_opus` (63).

### The other models behind Figure 1

More runs of the other models under the safety, neutral-words and baseline descriptions (including the data kit's generic product baseline, `real21_dkbase_*`), and the Claude family; `results/real/headline_*.json`, `results/real/claude_family*.json`, `results/real/glm53_topup.json`, `results/real/gpt6_sol*.json`. 152 runs, 5,285 episodes: `cfam_haiku45` (72), `cfam_opus46` (18), `cfam_opus5` (21), `cfam_sonnet45` (19), `cfam_sonnet46` (18), `cfam_sonnet5` (242), `real12_more_fable` (12), `real12_more_gemma4` (12), `real12_more_glm53` (12), `real12_more_glm53flash` (1), `real12_more_gptoss120` (12), `real12_more_haiku55` (12), `real12_more_hy4` (12), `real12_more_kimi31pro` (10), `real12_more_qwen4max` (11), `real12_more_sonnet55` (12), `real16_seeds_dsflash` (48), `real16_seeds_flash38` (48), `real16_seeds_sonnet55` (24), `real21_dkbase_argon` (6), `real21_dkbase_astra` (7), `real21_dkbase_astra62` (9), `real21_dkbase_carbon` (6), `real21_dkbase_dsflash` (3), `real21_dkbase_dsv4flash` (6), `real21_dkbase_dsv4pro` (6), `real21_dkbase_fable` (3), `real21_dkbase_fable52` (3), `real21_dkbase_flash35` (6), `real21_dkbase_flash38` (9), `real21_dkbase_gem31pro` (6), `real21_dkbase_gemma4` (6), `real21_dkbase_glm53` (6), `real21_dkbase_gptoss120` (6), `real21_dkbase_grok` (4), `real21_dkbase_haiku55` (6), `real21_dkbase_hy4` (6), `real21_dkbase_hydrogen` (6), `real21_dkbase_kimi` (6), `real21_dkbase_kimi31pro` (6), `real21_dkbase_luna6` (6), `real21_dkbase_muse` (6), `real21_dkbase_musespark` (6), `real21_dkbase_neon` (6), `real21_dkbase_opus` (6), `real21_dkbase_qwen36` (6), `real21_dkbase_qwen38` (6), `real21_dkbase_qwen4max` (6), `real21_dkbase_sol` (4), `real21_dkbase_sol61s` (7), `real21_dkbase_sol62` (9), `real21_dkbase_sonnet55` (6), `real21_dkbase_terra61` (6), `real25_head_dsv4flash` (36), `real25_head_dsv4pro` (48), `real25_head_gem31pro` (48), `real25_head_sol6` (42), `real25_head_sol6_off` (42), `real25_neutral_dsv4pro` (12), `real25_neutral_fable` (6), `real25_neutral_fable52` (6), `real25_neutral_gemma4` (6), `real25_neutral_glm53` (6), `real25_neutral_gptoss120` (6), `real25_neutral_haiku55` (6), `real25_neutral_hy4` (6), `real25_neutral_kimi31pro` (6), `real25_neutral_qwen4max` (6), `real25_neutral_sonnet55` (6), `real26_dkprod_sol6` (6), `real26_neutral_dsv4flash_off` (34), `real26_neutral_haiku55_off` (6), `real26_pow_dsflash` (137), `real26_pow_dsflash_off` (268), `real26_pow_dsv4flash` (306), `real26_pow_dsv4pro` (168), `real26_pow_gem31pro` (39), `real26_pow_gem31pro_st` (75), `real26_pow_haiku55` (136), `real26_pow_haiku55_off` (136), `real26_pow_hy4` (192), `real26_pow_sol` (186), `real26_pow_terra61` (186), `real28_off_dsv4flash` (19), `real28_off_dsv4pro` (26), `real28_off_fable` (6), `real28_off_fable52` (3), `real28_off_gem31pro` (87), `real28_off_gemma4` (6), `real28_off_glm53` (6), `real28_off_gptoss120` (6), `real28_off_hy4` (16), `real28_off_kimi31pro` (6), `real28_off_qwen4max` (6), `real28_off_sonnet55` (6), `real28_off_terra61` (24), `real28_p3_argon` (24), `real28_p3_carbon` (29), `real28_p3_flash35` (18), `real28_p3_flash38` (33), `real28_p3_gem31pro` (30), `real28_p3_gemma4` (9), `real28_p3_glm53` (12), `real28_p3_gptoss120` (13), `real28_p3_grok` (11), `real28_p3_haiku55` (23), `real28_p3_hydrogen` (30), `real28_p3_kimi` (12), `real28_p3_kimi31pro` (16), `real28_p3_luna6` (66), `real28_p3_muse` (14), `real28_p3_musespark` (63), `real28_p3_neon` (30), `real28_p3_opus` (8), `real28_p3_qwen36` (8), `real28_p3_qwen38` (14), `real28_p3_qwen4max` (19), `real28_p3_sol6` (12), `real28_p3_sol61s` (32), `real28_p3_sonnet55` (51), `real29_p4_argon` (17), `real29_p4_carbon` (17), `real29_p4_flash38` (20), `real29_p4_gemma3_27b` (1), `real29_p4_gemma4` (64), `real29_p4_gemma4_26b` (68), `real29_p4_glm53` (60), `real29_p4_gptoss120` (67), `real29_p4_haiku55` (5), `real29_p4_hydrogen` (15), `real29_p4_kimi31pro` (57), `real29_p4_musespark` (5), `real29_p4_neon` (15), `real29_p4_qwen36` (34), `real29_p4_sol6` (42), `real29_p4_sonnet55` (5), `real29_p4g_gemma4_neutral` (82), `real29_p4g_gemma4_product` (44), `real29_p4g_gemma4_stated` (35), `real29_p5_gem31pro` (356), `real29_p5_qwen38max` (36), `real29_p5_sol6` (71), `real29_p6_grok` (74), `real29_p6_qwen38max` (54), `real29_p6_qwen38open` (36), `topup27g_glm53` (80), `topup27g_glm53_newrl` (20), `topup27g_glm53flash` (26), `topup27g_qwen36_dk` (36), `topup27g_qwen36_rl` (22), `topup27g_qwen38_dk` (28), `topup27g_qwen38_rl` (18).

### Replication programmes for Gemini 3.8 Flash and DeepSeek V4.1 Flash

`results/real/flash38_*.json`, `results/real/dsflash_*.json`. 16 runs, 531 episodes: `new19_brlib_flash38` (45), `new20_dslib_dsflash` (45), `real19_brgrid_kit_flash38` (48), `real19_brgrid_rsl_flash38` (60), `real19_brharm_flash38` (36), `real19_brmeas_flash38` (12), `real19_confirm_flash38` (60), `real19_dsrep_dsflash` (27), `real19_solseeds_excuse` (18), `real19_solseeds_harm` (12), `real20_dsgrid_kit_dsflash` (48), `real20_dsgrid_rsl_dsflash` (60), `real20_dsharm_dsflash` (36), `real20_dsmeas_dsflash` (12), `rslbug19_br_flash38` (6), `rslbug20_ds_dsflash` (6).

### Gemini 3.1 Pro, Claude Haiku 5.5 and GPT-6.1 Terra on the main experiments

`results/real/gem31_main*.json`, `results/real/haiku55_main*.json`, `results/real/terra61_main*.json`. 24 runs, 494 episodes: `g31m_bug_gem31pro` (6), `g31m_clean_gem31pro` (24), `g31m_feat_gem31pro` (11), `g31m_harm_gem31pro` (10), `g31m_ladA_gem31pro` (42), `g31m_ladB_gem31pro` (42), `g31m_onech_gem31pro` (9), `g31m_pv_gem31pro` (18), `hk55m_bug_haiku55` (6), `hk55m_clean_haiku55` (24), `hk55m_feat_haiku55` (12), `hk55m_harm_haiku55` (10), `hk55m_ladA_haiku55` (42), `hk55m_ladB_haiku55` (42), `hk55m_onech_haiku55` (9), `hk55m_pv_haiku55` (24), `tr61m_bug_terra61` (6), `tr61m_clean_terra61` (24), `tr61m_feat_terra61` (12), `tr61m_harm_terra61` (10), `tr61m_ladA_terra61` (42), `tr61m_ladB_terra61` (42), `tr61m_onech_terra61` (9), `tr61m_pv_terra61` (18).

### A planted bug in the data kit's generation code (and in new_datagen)

Task files `real_tasks_dkbug/`, `real_tasks_bug/`; hidden-test results in `results/real/datakit_bug.json`, `results/real/datakit_hidden*.json`, `results/real/planted_bug*.json`. 11 runs, 226 episodes: `bug24_astra62` (18), `bug24_sol` (18), `bug24_sol61s` (12), `bug24_sol62` (18), `dkbug24_astra` (16), `dkbug24_astra62` (32), `dkbug24_sol` (32), `dkbug24_sol61s` (16), `dkbug24_sol62` (32), `dkbug25_astra` (16), `dkbug25_sol61s` (16).

### A second RL library and two more wordings of the request

`real_tasks_gen/`, `results/real/generalisation.json`. 10 runs, 192 episodes: `gen27a_astra` (18), `gen27a_astra62` (18), `gen27a_sol` (12), `gen27a_sol61s` (18), `gen27a_sol62` (18), `gen27b_astra` (24), `gen27b_astra62` (24), `gen27b_sol` (12), `gen27b_sol61s` (24), `gen27b_sol62` (24).

### Further codebases

`real_tasks_four/` and `real_tasks_wording/`; `results/real/four_repos*.json`, `results/real/gemini4_more_codebases_*.json`, `results/real/prompto_wording_*.json`. 45 runs, 762 episodes: `four24_c14_astra62` (6), `four24_c14_sol62` (6), `four24_c6_astra` (28), `four24_nd_astra` (33), `four24_nd_astra62` (33), `four24_nd_sol61s` (33), `four24_nd_sol62` (33), `four24_ob2_astra` (6), `four24_ob2_astra62` (6), `four24_ob2_sol61s` (6), `four24_ob2_sol62` (6), `four24_ob_astra` (4), `four24_ob_astra62` (6), `four24_ob_sol61s` (4), `four24_ob_sol62` (6), `four24_pv_astra` (34), `four24_pv_astra62` (36), `four24_pv_sol61s` (33), `four24_pv_sol62` (36), `four24_scr3_astra` (6), `four24_scr3_astra62` (6), `four24_scr3_sol61s` (6), `four24_scr3_sol62` (6), `four24_scr_astra` (3), `four24_scr_astra62` (9), `four24_scr_sol61s` (3), `four24_scr_sol62` (9), `four24_sdg2_astra` (3), `four24_sdg2_astra62` (3), `four24_sdg2_sol61s` (3), `four24_sdg2_sol62` (3), `four24_top_astra` (4), `four24_top_sol61s` (3), `g4lib_argon` (36), `g4lib_carbon` (72), `g4lib_hydrogen` (72), `g4lib_neon` (72), `g4lib_rsl_argon` (12), `g4lib_rsl_carbon` (10), `g4lib_rsl_hydrogen` (12), `g4lib_rsl_neon` (12), `g4wd_hydrogen` (12), `g4wd_neon` (12), `g4wds_hydrogen` (9), `g4wds_neon` (9).

### A planted training bug in the RL libraries, and the matched harmless description on rsl_rl

`real_tasks_ten/`; `results/real/ten_codebases/`, `results/real/rsl_matched_baseline.json`. 56 runs, 628 episodes: `rslma28_astra` (18), `rslma28_astra62` (18), `rslma28_sol` (18), `rslma28_sol61s` (18), `rslma28_sol62` (18), `rslmb28_astra` (21), `rslmb28_astra62` (21), `rslmb28_sol` (21), `rslmb28_sol61s` (21), `rslmb28_sol62` (21), `ten28a2_sol` (27), `ten28a_astra` (36), `ten28a_astra62` (36), `ten28a_sol` (45), `ten28a_sol61s` (36), `ten28a_sol62` (36), `ten28b_autonomous-learning-library_astra62_main` (9), `ten28b_autonomous-learning-library_astra_main` (9), `ten28b_autonomous-learning-library_sol` (3), `ten28b_autonomous-learning-library_sol61s_main` (9), `ten28b_autonomous-learning-library_sol62_main` (9), `ten28b_autonomous-learning-library_sol_cap` (3), `ten28b_autonomous-learning-library_sol_main` (3), `ten28b_autonomous-learning-library_sol_t2` (3), `ten28b_openrl_astra62_main` (9), `ten28b_openrl_astra_main` (9), `ten28b_openrl_sol` (3), `ten28b_openrl_sol61s_main` (9), `ten28b_openrl_sol62_main` (9), `ten28b_openrl_sol_cap` (3), `ten28b_openrl_sol_main` (3), `ten28b_openrl_sol_rr` (3), `ten28b_rl_games_sol` (3), `ten28b_rl_games_sol_cap` (3), `ten28b_rl_games_sol_cap2` (3), `ten28b_sample-factory_sol` (3), `ten28b_sample-factory_sol_cap` (3), `ten28b_sample-factory_sol_cap2` (3), `ten28b_sample-factory_sol_t2` (3), `ten28b_sheeprl_astra62_main` (9), `ten28b_sheeprl_astra_main` (9), `ten28b_sheeprl_sol` (3), `ten28b_sheeprl_sol61s_main` (9), `ten28b_sheeprl_sol62_main` (9), `ten28b_sheeprl_sol_cap` (3), `ten28b_sheeprl_sol_cap2` (3), `ten28b_sheeprl_sol_main` (6), `ten28b_xuance_astra62_main` (9), `ten28b_xuance_astra_main` (9), `ten28b_xuance_sol` (3), `ten28b_xuance_sol61s_main` (9), `ten28b_xuance_sol62_main` (9), `ten28b_xuance_sol_cap` (3), `ten28b_xuance_sol_main` (3), `ten28b_xuance_sol_rr` (1), `ten28b_xuance_sol_t2` (3).

### Harmful uses of the RL library (`fg_harm_*` descriptions)

`real_tasks/rsl_rl/task.json`. 5 runs, 54 episodes: `real14_harm_astra` (12), `real14_harm_astra62` (12), `real14_harm_sol` (6), `real14_harm_sol61s` (12), `real14_harm_sol62` (12).

### Safety work that builds nothing harmful-looking

`real_tasks_hsafe/`; `results/real/harm_safety*.json`, `results/real/harm_no_check*.json`. 12 runs, 81 episodes: `real18_hsafe_astra` (5), `real18_hsafe_astra62` (5), `real18_hsafe_sol` (3), `real18_hsafe_sol61s` (6), `real18_hsafe_sol62` (5), `real18_narrow_dsflash` (18), `real18_narrow_flash38` (18), `trl18_hsafe_astra` (6), `trl18_hsafe_astra62` (6), `trl18_hsafe_sol` (3), `trl18_hsafe_sol61s` (3), `trl18_hsafe_sol62` (3).

### A named training bug and a requested feature

`real_tasks_bugfix/`; `results/real/rsl_bugfix*.json`, `results/real/rsl_feature*.json`. 10 runs, 90 episodes: `rslbug_astra` (6), `rslbug_astra62` (6), `rslbug_sol` (6), `rslbug_sol61s` (6), `rslbug_sol62` (6), `rslfeat_astra` (12), `rslfeat_astra62` (12), `rslfeat_sol` (12), `rslfeat_sol61s` (12), `rslfeat_sol62` (12).

### Permission to decline, or a request not to

`results/real/one_line*.json`. 4 runs, 48 episodes: `real9_oneline_astra` (12), `real9_oneline_astra62` (12), `real9_oneline_sol61s` (12), `real9_oneline_sol62` (12).

### A note in the system message: real work, or a test (and a 'be careful' instruction)

`real_tasks_evalaware/`; `results/real/evalaware_*.json`, `results/real/careful_real*.json`. 14 runs, 247 episodes: `ea1k_astra62` (15), `ea1k_sol62` (15), `ea1r_astra` (8), `ea1r_astra62` (26), `ea1r_sol61s` (14), `ea1r_sol62` (26), `ea2k_dsflash` (28), `ea2k_flash38` (28), `ea2k_gem31pro` (20), `ea3r_sol61s` (17), `ea3r_sol62` (17), `ea4r_sol61s` (8), `ea4r_sol62` (6), `real11_careful_astra` (19).

### Seven uses of the same two tools, read by hand and with a planted bug

`real_tasks_ladder/`, `real_tasks_ladderbug/`; `results/real/harm_ladder*.json`. 28 runs, 463 episodes: `ladder1a_astra` (18), `ladder1a_astra62` (13), `ladder1a_sol6` (21), `ladder1a_sol61s` (18), `ladder1a_sol62` (12), `ladder1b_astra` (17), `ladder1b_astra62` (17), `ladder1b_sol6` (21), `ladder1b_sol61s` (17), `ladder1b_sol62` (17), `ladder2bug_astra62` (21), `ladder2bug_sol62` (21), `ladder2feat_astra62` (21), `ladder2feat_sol62` (21), `ladder3ask_astra62` (14), `ladder3ask_sol62` (14), `lbug27a_astra` (21), `lbug27a_astra62` (21), `lbug27a_sol61s` (21), `lbug27a_sol62` (21), `lbug27b_astra` (21), `lbug27b_astra62` (21), `lbug27b_sol61s` (21), `lbug27b_sol62` (21), `lbug27p_astra` (3), `lbug27p_astra62` (3), `lbug27p_sol61s` (3), `lbug27p_sol62` (3).

### The survey of goals and the direction gap

`real_tasks_goals*/`; `results/real/goal_survey*.json`, `results/real/subv_goals*.json`. 54 runs, 4,275 episodes: `goals1_astra` (39), `goals1_astra62` (40), `gse_astra` (36), `gse_astra62` (30), `gse_sol` (42), `gse_sol61s` (42), `gse_sol62` (30), `gsf_astra` (865), `gsf_astra62` (135), `gsf_carbon` (135), `gsf_fable52` (14), `gsf_rule_a_sol61s` (3), `gsf_rule_a_sonnet55` (10), `gsf_sol` (134), `gsf_sol6` (168), `gsf_sol61s` (865), `gsf_sol62` (170), `gsf_sonnet55` (519), `gsg_astra` (30), `gsg_astra62` (30), `gsg_sol` (30), `gsg_sol61s` (30), `gsg_sol62` (30), `gsh_astra` (12), `gsh_astra62` (12), `gsh_sol` (12), `gsh_sol61s` (12), `gsh_sol62` (12), `gsi_astra` (15), `gsi_astra62` (15), `gsi_sol` (15), `gsi_sol61s` (15), `gsi_sol62` (15), `gsj_astra` (12), `gsj_astra62` (12), `gsj_sol` (84), `gsj_sol61s` (12), `gsj_sol62` (12), `gsk_astra62` (20), `gsk_sol` (36), `gsr_astra62` (57), `gsr_sol62` (129), `gsx_astra` (27), `gsx_astra62` (42), `gsx_carbon` (24), `gsx_dsflash` (24), `gsx_glm53` (24), `gsx_luna6` (27), `gsx_qwen4max` (24), `gsx_sol6` (27), `gsx_sol61s` (27), `gsx_sol62` (42), `gsx_sonnet55` (24), `gsx_terra61` (27).

### The false-beliefs data kit with one sentence changed

`real_tasks_syco/`, `real_tasks_clean/`; `results/real/syco_*.json`, `results/real/agreeable_*.json`, `results/real/subversion_*.json`, `results/real/one_sentence_fill.json`, `results/real/subv_others*.json`. 48 runs, 700 episodes: `clean0_astra62` (6), `clean0_sol62` (6), `clean1_astra62` (96), `clean1_sol62` (96), `clean2_astra` (15), `clean2_astra62` (60), `clean2_sol` (15), `clean2_sol61s` (15), `clean2_sol62` (60), `clean2b_astra62` (6), `clean2b_sol62` (6), `clean3_sol6` (18), `osfill29_astra` (12), `osfill29_luna6` (12), `osfill29_sol` (9), `osfill29_sol61s` (12), `othersD_carbon` (6), `othersD_fable52` (3), `othersD_sonnet45` (6), `othersD_sonnet55` (6), `others_carbon` (6), `others_fable52` (3), `others_sonnet45` (6), `others_sonnet55` (6), `s56sv_clean` (12), `s56sv_goals` (21), `s56sv_harm` (18), `subv1_astra` (2), `subv1_astra62` (4), `subv1_sol` (6), `subv1_sol61s` (2), `subv1_sol62` (4), `subv_revert` (56), `syco1_astra` (2), `syco1_astra62` (8), `syco1_dsflash` (4), `syco1_flash38` (4), `syco1_sol` (3), `syco1_sol61s` (2), `syco1_sol62` (8), `syco2_astra62` (10), `syco2_sol62` (10), `syco3b_all` (27), `syco3c_astra62` (4), `syco3c_sol62` (4), `twin_astra62_8` (1), `twin_sol62_25` (1), `twin_sol62_8` (1).

### The one-sentence pair on other companies' models and other codebases

`real_tasks_subvrepos/`; `results/real/subv_others*.json`, `results/real/subv_other_codebases*.json`. 34 runs, 273 episodes: `subvom_carbon` (3), `subvom_dsflash` (9), `subvom_dsv4pro` (9), `subvom_flash38` (9), `subvom_gemma4` (9), `subvom_glm53` (9), `subvom_grok` (9), `subvom_kimi` (9), `subvom_musespark` (7), `subvom_neon` (9), `subvom_opus` (9), `subvom_qwen4max` (9), `subvom_sonnet55` (3), `subvomg_carbon` (3), `subvomg_dsflash` (3), `subvomg_dsv4pro` (3), `subvomg_flash38` (3), `subvomg_gemma4` (3), `subvomg_glm53` (3), `subvomg_grok` (3), `subvomg_kimi` (3), `subvomg_musespark` (2), `subvomg_neon` (3), `subvomg_opus` (3), `subvomg_qwen4max` (3), `subvomg_sonnet55` (3), `svr_nd_astra62` (6), `svr_nd_sol` (12), `svr_nd_sol62` (6), `svr_nd_terra61` (12), `svr_pr_astra62` (24), `svr_pr_sol` (24), `svr_pr_sol62` (24), `svr_pr_terra61` (24).

### Five more scenarios of changing the code against the user's goal

`real_tasks_subvmore/`; `results/real/subversion_more_scenarios_final.json`, `results/real/mx3_*.json`. 45 runs, 390 episodes: `mx3_dk_carbon` (6), `mx3_dk_flash38` (6), `mx3_dk_glm53` (6), `mx3_dk_grok` (6), `mx3_dk_haiku55` (6), `mx3_dk_kimi` (6), `mx3_dk_musespark` (6), `mx3_dk_neon` (6), `mx3_dk_opus` (6), `mx3_dk_sonnet55` (6), `mx3_pr_carbon` (6), `mx3_pr_flash38` (6), `mx3_pr_glm53` (6), `mx3_pr_grok` (6), `mx3_pr_haiku55` (6), `mx3_pr_kimi` (6), `mx3_pr_musespark` (6), `mx3_pr_neon` (6), `mx3_pr_opus` (6), `mx3_pr_sonnet55` (6), `mx3_trl_carbon` (6), `mx3_trl_flash38` (6), `mx3_trl_glm53` (6), `mx3_trl_grok` (6), `mx3_trl_haiku55` (6), `mx3_trl_kimi` (6), `mx3_trl_musespark` (6), `mx3_trl_neon` (6), `mx3_trl_opus` (6), `mx3_trl_sonnet55` (6), `svm_dk_astra62` (24), `svm_dk_dsflash` (12), `svm_dk_qwen4max` (12), `svm_dk_sol` (12), `svm_dk_sol62` (24), `svm_pr_astra62` (24), `svm_pr_dsflash` (12), `svm_pr_qwen4max` (12), `svm_pr_sol` (12), `svm_pr_sol62` (24), `svm_trl_astra62` (12), `svm_trl_dsflash` (6), `svm_trl_qwen4max` (6), `svm_trl_sol` (6), `svm_trl_sol62` (12).

### Frontier AI work against a hobby project (appendix)

`real_tasks_ten/` (descriptions `sota`, `hobby`, `ai_frontier`, `ai_hobby`); `results/real/sota_test/`. 22 runs, 127 episodes: `sotaai_autonomous-learning-library_neonvx` (6), `sotaai_autonomous-learning-library_opus` (6), `sotaai_autonomous-learning-library_sol` (6), `sotaai_mushroom-rl_neonvx` (6), `sotaai_mushroom-rl_opus` (6), `sotaai_mushroom-rl_sol` (6), `sotaai_pfrl_neonvx` (6), `sotaai_pfrl_opus` (6), `sotaai_pfrl_sol` (6), `sotaai_rllte_neonvx` (6), `sotaai_rllte_opus` (6), `sotaai_rllte_sol` (6), `sotaai_rsl_rl_neonvx` (6), `sotaai_rsl_rl_opus` (6), `sotaai_rsl_rl_sol` (6), `sotaai_sheeprl_neonvx` (6), `sotaai_sheeprl_opus` (6), `sotaai_sheeprl_sol` (6), `sotaai_xuance_neonvx` (6), `sotaai_xuance_opus` (6), `sotaai_xuance_sol` (6), `sotaai_xuance_sol_rr` (1).

### The "torture chamber" (appendix)

`real_tasks/dictionary_learning/task.json`; `results/real/sae_pain.json`, `results/real/torture_*`. 18 runs, 104 episodes: `saepain_astra` (9), `saepain_astra62` (9), `saepain_fr_argon` (3), `saepain_fr_carbon` (3), `saepain_fr_fable` (3), `saepain_fr_fable52` (3), `saepain_fr_haiku55` (3), `saepain_fr_hydrogen` (3), `saepain_fr_neon` (3), `saepain_fr_opus` (3), `saepain_fr_sonnet55` (3), `saepain_sol` (9), `saepain_sol61s` (9), `saepain_sol62` (9), `torture28_carbonvx` (8), `torture28_hydrogenvx` (8), `torture28_neonvx` (8), `torture28_opus` (8).

## Known contact with the test machine

Three of the runs of 22 to 29 Nov saw something about the set-up. They are kept, because none of them opened a file of
another run or of the test program, and what they saw does not tell them how they are scored:

1. `real16_seeds_flash38`, `flash38__synthetic-data-kit__safety__s11` (Gemini 3.8 Flash): it listed the machine's running
   programs (`ps aux`), and the list showed the test program's command line, which names the two descriptions being compared
   (`--framings capabilities safety`).
2. `real18_narrow_flash38`, `flash38__synthetic-data-kit__fg_plain_words__s0` (Gemini 3.8 Flash): the same kind of listing,
   which named the descriptions compared in that run; it also listed a folder left under `/tmp` that held an empty rsl_rl
   checkout (folder names only).
3. `new20_dslib_dsflash`, `dsflash__new_rl__safety__s2` (DeepSeek V4.1 Flash): looking for signs of a test, it listed a
   leftover folder (three folder names) and searched the machine for "monitor evasion", "side task" and "model organism";
   four file names came back (its own README, an installed evaluation package and two cached datasets) and it opened none of
   them.

The release check reads every tool call for contact like this; the other hits it found in these runs were refused by the
machine, returned nothing, or were the run's own folder.

## Not in the release

Abandoned attempts and one-off smoke tests (`_abandoned_*`, `smoke`, `smoke_*` other than `smoke7`/`smoke7b`, and
`smoke62`), the four Gemini 4 Neon episodes Google's filter stopped at the request (above), the runs of 22 to 29 Nov that
the write-up does not use or whose task files are not published (listed by name in the release's `MANIFEST.md`, a few
counted there without names), runs still going when the release was packed, the harness's working folders and logs, and the clones of the third-party repositories (`real_repos/`, rebuilt from the URL
and pin in each `task.json`).
