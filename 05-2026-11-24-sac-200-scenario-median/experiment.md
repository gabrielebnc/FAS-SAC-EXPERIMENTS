# 05 · SAC-200 with a median-overhead reward

[Experiments log](../README.md) · Previous: [04](../04-2026-11-24-sac-200-scenario-trend/experiment.md) · Next: [06](../06-2026-11-30-sac-200-cc2-negative/experiment.md)

| | |
|---|---|
| Date | 24–25 Nov 2026 |
| Challenge | Custom disruption scenario |
| Author | us |
| Parent | 04 |
| Status | Completed; superseded by 06 |
| Run | `sac/experiments/sac-200-scenario-median/`, settings `sac/SAC_SETTINGS_scenario_median_200.json` |
| Model | `747dba76…` |
| Evaluation | `sac/experiments/comparison-scenario-median-200/`, seeds 1001–1003 |

## What changed

- **Statistic:**
  - The reward and both overhead inputs use the exact median of individual trip overheads instead of the mean, and the mean stays as a diagnostic only.
  - Normalisation is 2.3139, the median of 151,855 trips from 04.
- **Settlement:** 2,400 ticks after confirmed application, then a 600-tick window, so the first decision is near tick 3,200 and there are 2 transitions per episode.
- **Simulator:** the bundled CrowdNav gained a run identifier, a trip index and a read-only `GET /monitor/trips` endpoint, so the controller could compute exact medians. Deployment therefore needed this patched API.
- **Budget:** 200 windows over 100 episodes, seeds 801–900, 672 updates.

## Why

- **Settlement:** 04's carryover was too high (11.4%). The blocked-road traces suggested 2,400 ticks would bring it near the 8% target.
- **Median:** the long tail of capped trips made the mean noisy, and the median was expected to be a steadier signal.

## Results

Seeds 1001–1003:

| Policy | Median | Mean overhead |
|---|---|---|
| Fixed 0% / 60 | **2.312** | 3.434 |
| Mean-trained SAC-200 (04) | 2.319 | 3.460 |
| Median-trained SAC-200 | 2.355 | 3.493 |

- **Carryover** fell to 2.28% (15 of 194 windows above 8%).
- **No improvement:** the median-trained model was no better than the mean-trained one, and both lost to the fixed setting.
- **Reward signal:** timing and seed explained 77% of reward variance, and the actions 2.5%, which was not significant (p = 0.20).

## What it led to

The next step was to stop using the custom scenario. A grid on the literal CC2 scenario ([CC2 fixed-setting grid](../../cc2-grid.md), 25 Nov) found three things:

- **Fixed setting:** 0% / 10 ticks / cutoff 1,000 beat the course CC2Baseline on 5 of 5 seeds.
- **Cutoff:** `freshness_cut_off_value` was the dominant knob.
- **Switching:** an oracle switching settings by phase added only about 0.4%.

Those results set the fixed cutoff and the shorter rerouting range in 06.

## Plots

![Seeds 1001–1003: fixed 0%/60, the mean-trained SAC-200 (04) and the median-trained SAC-200. Median overhead per 200-tick interval and cumulative median; blockage shaded.](05-seeds1001-1003-overhead.png)

*Seeds 1001–1003: fixed 0%/60, the mean-trained SAC-200 (04) and the median-trained SAC-200. Median overhead per 200-tick interval and cumulative median; blockage shaded.* Source: `sac/experiments/comparison-scenario-median-200/overhead_comparison.png`.

![Seeds 1001–1003: cumulative completed trips.](05-seeds1001-1003-completed-trips.png)

*Seeds 1001–1003: cumulative completed trips.* Source: `sac/experiments/comparison-scenario-median-200/completed_trips_comparison.png`.
