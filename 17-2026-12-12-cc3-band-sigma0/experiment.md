# 17 · CC3 band SAC with `route_random_sigma` = 0 (`cc3-run-6`, pushed on `cc3-dev`)

[Experiments log](../README.md) · Previous: [16](../16-2026-12-11-cc3-band-80-100/experiment.md) · Next: [18](../18-2026-12-14-cc3-v1-fast-adaptation/experiment.md)

| | |
|---|---|
| Date | 12 Dec 2026 |
| Challenge | CC3 |
| Author | us |
| Parent | 16 |
| Status | Completed. Committed and pushed on `cc3-dev` (`34c7103` training module, `67a09ee` release), and briefly the head of `cc3-experimental`. Replaced by V3 (21) as the submission on 16 Dec |
| Run | `cc3-dev/sac/experiments/cc3-run-6/` (config `cc3_one_knob_band_sigma0`, later `sac/config/cc3_sac.json`) |
| Model | `b8c8b4703c87…` (`models/cc3_sac.json` on `cc3-dev`) |
| Evaluations | `cc3-eval-5/` (seeds 2007–2011); `cc3-eval-6/` (`cc3-test`, seeds 2007–2016); later `fast-eval/` (seeds 5001–5005) |

## What changed

- **Sigma:** `route_random_sigma` fixed at 0 instead of the default 0.2, and sent with every command by the training controller and by `CC3Strategy`.
- **Kept from 16:** interval band 80–100, cutoff 1,000, 500-tick decisions, 5 inputs, the reward with the slack budget, 8 rounds × 6 episodes.

The final policy, as deployed:
- **Start:** at the first monitored step it sets 90 / 1,000 / σ 0.
- **Decisions:** from tick 500 it decides every 500 ticks, about 19 per run.
- **Inputs:** last window's mean overhead, its change against the previous 3 windows, driving cars, change in cars, and the current interval.

## Why

16 left only fixed knobs as a source of margin. A screen of the remaining routing knobs at 90/1000 found one candidate. The screen used seeds 2004–2006, 30 paired runs per arm (`cc3-eval-4/`):

| Arm (at 90/1000) | Scenarios passed | Median vs baseline | Median vs fixed 90/1000 |
|---|---|---|---|
| Fixed 90/1000 | 6/10 | −0.004 ± 0.010 | — |
| `route_random_sigma` = 0 | 6/10 | −0.014 ± 0.007 | **−0.011 ± 0.009** |
| Speed factor 2 + influence 40 | 8/10 | −0.006 ± 0.009 | −0.002 ± 0.007 |
| `edge_average_influence` = 40 | 6/10 | +0.003 | +0.006 |
| `max_speed_and_length_factor` = 2 | 5/10 | +0.003 | +0.006 |

Sigma 0 was the only arm that lowered the 10th–50th percentiles, where the median is decided. On 5 fresh seeds (2007–2011, `cc3-eval-5/`, 50 runs per arm):

| Arm | Scenarios passed | Runs with lower median | Median vs baseline |
|---|---|---|---|
| Fixed 90/1000 | 8/10 | 33/50 | −0.021 ± 0.006 |
| Fixed 90/1000, σ 0 | 9/10 | 36/50 | −0.022 ± 0.006 |

The median gain over σ 0.2 shrank to −0.002 ± 0.006. Sigma 0 was kept anyway: it was consistently 0.003–0.006 better on the 10th–40th percentiles on both seed sets, at no route cost or risk.

## Results

**Training:** 8 rounds, 48 episodes, none failed. The policy chose intervals 87–100 (mean 93).

Seeds 2007–2011, 5 runs per scenario as in grading:

| | Baseline | SAC (this model) |
|---|---|---|
| Median overhead | 2.140 | 2.120 (lower in 36 of 50 runs) |
| Routes | 37.3k | 31.1k (11–22% lower in every scenario) |
| Scenarios passed | — | 9/10 (gen-2 missed by +0.017) |

`cc3-test`, 10 seeds (2007–2016):

| | Baseline | SAC | Fixed 90/1000, σ 0 |
|---|---|---|---|
| Median | 2.098 | **2.071** (−0.027 ± 0.017) | 2.082 (−0.016 ± 0.009) |
| Runs won on median | — | 8/10 | 8/10 |
| Routes vs baseline | — | 0.84× | 0.86× |

- **Where the margin comes from:** splitting runs into 1,000-tick slices showed that almost all of it is earned while the baseline is still searching. That covers ticks 0–3,000, plus a second search after the car drop. Between ticks 3,000 and 7,000 the two are level.
- **End-to-end check of the polished release (16 Dec, `release-e2e/`):** `python run_challenge.py` was run from a clean course checkout. All 30 of 30 runs finished, with a median of −0.034 ± 0.010 against the baseline and 5/6 scenarios passed. Decisions matched the training code on 20,000 states, and 452 replayed commands were identical.
- **Later re-evaluation (16 Dec, `fast-eval/`):** on 6 scenarios × seeds 5001–5005 it passed 4/6. Over both batches the median was −0.026 ± 0.009 (36 runs) and routes about 19% lower.
- **Pooled record:** 106 paired runs, −0.024 ± 0.005, lower median in 74/106 and fewer routes in 106/106.
- **Against its fixed twin:** level within noise everywhere. Fixed 90/1000/σ 0 vs this model was +0.006 ± 0.009.

**Verdict:** the best-evidenced model we trained. It works as a well-chosen constant with SAC moving the interval inside a safe band, and its edge over the baseline comes from not wasting time exploring.
