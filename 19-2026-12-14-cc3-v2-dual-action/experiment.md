# 19 · CC3 V2: two actions and a weighted overhead/route reward

[Experiments log](../README.md) · Previous: [18](../18-2026-12-14-cc3-v1-fast-adaptation/experiment.md) · Next: [20](../20-2026-12-15-cc3-adaptive-2d/experiment.md)

| | |
|---|---|
| Date | 14–15 Dec 2026 (commits `d5087d6`, `702c068`, `cc2b227`, `0c60404`) |
| Challenge | CC3 |
| Author | Benjamin-AA, branch `cc3-fast-adaptation` |
| Parent | 18 |
| Status | Superseded by V3 (21) |
| Config | `sac/config/cc3_sac_v2.json` |
| Model | `c44a9b0e…`, committed in `cc2b227` as `models/cc3_sac.json` |
| Evaluations | `dual-eval-01` (in `sac/dual-phase-analysis.zip`, commit `702c068`); `release-smoke-01` (in `sac/release-smoke-analysis.zip`, commit `0c60404`) |

## What changed

- **Actions (2):** interval 30–150 and freshness cutoff 200–1,000, both on log scales, starting at 90 / 600.
- **State (8 inputs):**
  - Overhead and its ratio to the reference window.
  - Throughput normalised by population (`completion_rate × 750 / cars`) and its ratio.
  - Population and its change.
  - Current interval and current cutoff.
- **Reward:** a continuous weighted cost replaced the hinge: `10 · (1 − 0.7 · median/2.1 − 0.3 · routes/budget)`, with budget 0.00548. Every route is priced, not only routes above the budget.
- **Warm-up:**
  - 12 scripted episodes over intervals {30, 60, 90, 120, 150} × cutoffs {200, 600, 1,000}.
  - Each scripted action is held for 5 decisions (500 ticks).
  - Simulator seeds start at 6000.
- **Deployment:** the strategy now raises an error, and stops the run, if the model fails to load. The earlier version held the start setting instead.

## Why

The commits give no rationale. The 0.7/0.3 weighted cost and the cheaper cutoff knob match suggestions discussed on 12 Dec. At that time we argued against the weighted cost, for two reasons:
- It does not match a pass/fail-on-both grading rule.
- Routes fall as 1/interval while the median barely moves, so it would push the interval to the top of the range.

## Results

The one-seed comparison on `cc3-fast-adaptation` (`dual-eval-01`, seed 3007, run around midnight on 14–15 Dec). The arm names are as committed. `sac-balanced` and `sac-original` were interval-only at cutoff 1,000, and `sac-dual` moved both knobs. `dual-eval-01` ran about 21 hours before `c44a…` was committed, so `sac-dual` is not confirmed to be that model. Only the release smoke test below is tied to `c44a…`.

| Scenario | Baseline | `sac-original` | `sac-balanced` | `sac-dual` |
|---|---|---|---|---|
| Population waves | 2.025 / 38.8k | 2.005 / 26.3k | 2.018 / 25.9k | **1.995** / 26.4k |
| Repeated overlapping blocks | 1.988 / 35.8k | 2.054 / 25.4k | 1.937 / 25.6k | **1.927** / 25.8k |
| Heavy load, long corridor | **2.347** / 48.1k | 2.464 / 27.8k | 2.495 / 28.0k | 2.390 / 27.9k |

Cells are median / routes.

- **Knob behaviour:** all three arms ran their interval at about 144–148, the top of the range. `sac-dual` moved its cutoff between about 495 and 900 every decision.
- **Noise:** one seed per cell, so the differences are within run-to-run noise (about 0.05).

Release smoke test of the committed model on `cc3-test`, seeds 4107–4109:

| | Baseline | V2 model `c44a…` |
|---|---|---|
| Mean median | **2.083** | 2.089 (lower on 1 of 3 seeds) |
| Mean routes | 36.7k | 25.0k (−32%) |

- **Median:** it lost on the assignment's own test scenario while saving far more routes than grading rewards. This is the trade-off the weighted cost predicts.
- **What came next:** V3 (21) narrowed the interval range and went back to a hinge penalty.
