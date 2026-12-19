# 08 · CC2 timing pilot (80 windows, early first decision)

[Experiments log](../README.md) · Previous: [07](../07-2026-12-02-cc2-cadence-rolling/experiment.md) · Next: [09](../09-2026-12-02-cc2-reactive-540/experiment.md)

| | |
|---|---|
| Date | 2 Dec 2026 |
| Challenge | CC2 |
| Author | us |
| Parent | 06 (reward, action bounds, scales, warm-up grid, entropy) |
| Status | Completed; rejected |
| Run | `sac/experiments/cc2-followup/timing-pilot/`, settings `sac/SAC_SETTINGS_cc2_timing_80.json` |
| Evaluation | seeds 1801–1802 |

## What changed

- **First decision:** after an initial 600-tick window, around tick 800, instead of about tick 3,200.
- **Settlement:** 1,200 ticks plus a 600-tick window, down from 2,400 + 600, with a 120-tick reserve so the last action fits before tick 10,000.
- **Start setting:** 0% / 10 / cutoff 1,000.
- **Budget:** a fresh actor, 80 windows over 16 episodes from seed 1701, 192 updates.

## Why

07 showed that an actor trained on long holds could not simply be run more often. This pilot trained with decisions in all four CC2 phases (before the surge, the surge, the blockage, the reopening), to see whether that cadence could be learned.

## Results

| Policy | Published mean | Median |
|---|---|---|
| Reference SAC-200 (06) | **2.717** | 2.142 |
| Fixed 0% / 10 / 1,000 | 2.730 | 2.156 |
| Timing pilot | 2.796 | 2.174 |
| CC2Baseline (CC2Challenge) | 2.880 | 2.189 |

- The pilot lost to the reference SAC and to the fixed setting.
- **Reward signal:** the actions' effect on reward was not detectable (p = 0.69).
- It ran on the same two seeds as 09's screening, which is where its numbers come from.

## Plots

![Seeds 1801–1802: the timing pilot against the reference SAC-200, fixed 0%/10 and CC2Challenge. Mean overhead per 200-tick interval and cumulative mean.](08-timing-pilot-overhead.png)

*Seeds 1801–1802: the timing pilot against the reference SAC-200, fixed 0%/10 and CC2Challenge. Mean overhead per 200-tick interval and cumulative mean.* Source: `sac/experiments/cc2-followup/timing-pilot/overhead_comparison.png`.

![Seeds 1801–1802: cumulative completed trips.](08-timing-pilot-completed-trips.png)

*Seeds 1801–1802: cumulative completed trips.* Source: `sac/experiments/cc2-followup/timing-pilot/completed_trips_comparison.png`.
