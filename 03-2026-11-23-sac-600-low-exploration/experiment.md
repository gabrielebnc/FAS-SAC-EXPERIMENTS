# 03 · SAC-600 with low exploration

[Experiments log](../README.md) · Previous: [02](../02-2026-11-23-sac-200-alpha01-settle1200/experiment.md) · Next: [04](../04-2026-11-24-sac-200-scenario-trend/experiment.md)

| | |
|---|---|
| Date | 23–24 Nov 2026 |
| Challenge | CC1 |
| Author | us |
| Parent | 02 |
| Status | Completed; SAC-400 checkpoint kept as the reference actor for 04–06 |
| Run | `sac/experiments/sac-600-low-exploration/`, settings `sac/SAC_SETTINGS_600_low_exploration.json` |
| Evaluations | `sac/experiments/comparison-sac-600/`, `sac/experiments/comparison-sac400-original-static/` (seeds 305–307) |

## What changed

- **Exploration:** 0–10%, mapped as `0.10 × max(0, u)`, so half of the action range means 0%.
- **Rerouting:** 30–150 ticks (log scale, midpoint 60) instead of 30–600.
- **Start setting:** each episode starts at 0% exploration and 60-tick rerouting.
- **State:** the action features describe the physical settings.
- **Budget:** 600 windows, with full checkpoints at 200, 400 and 600.
- Kept from 02: initial entropy 0.1, settlement of 1,200 ticks plus a 600-tick window, and the relative-overhead reward with the throughput floor.

## Why

The fixed grid after 02 showed that 0% exploration alone matched the rule-based controller. The wide action range spent most of the training on settings that were known to be bad, so the action range was cut to the good region and the run was made three times longer.

## Results

Checkpoint screen (development seeds) and held-out check:

| Stage | Policy | Mean overhead | Median |
|---|---|---|---|
| Development | SAC-200 | 2.416 | 2.022 |
| Development | **SAC-400** | **2.391** | 2.012 |
| Development | SAC-600 | 2.421 | 2.018 |
| Held-out | Rule-based | 2.401 | 2.004 |
| Held-out | SAC-400 | 2.416 | 2.023 |
| Held-out | Fixed 0% / 60 | **2.357** | 1.973 |

Against the original static configuration on seeds 305–307, SAC-400 had about 25% lower mean overhead (2.416 vs 3.216).

- SAC-400 was the best checkpoint, but on held-out seeds it tied the rule-based controller and lost to the fixed 0%/60 setting it started from.
- It changed configuration only once per run.
- **Reward signal:** narrowing the actions cut their share of reward variance from 54% to 16%. This was the first sign that the reward could no longer see the actions once the bad settings were gone.

## What it led to

SAC-400 was then run in a harder custom scenario, `sac/experiments/scenario-sac400-vs-fixed/`, on seeds 401–403. In that scenario the cars go from 750 to 1,000 at tick 2,000 and the central corridor `2846#5/6` is blocked from tick 3,000 to 7,000.

| Policy | Mean overhead | Median |
|---|---|---|
| Fixed 0% / 60 | 3.446 | 2.336 |
| SAC-400 | 3.449 | 2.315 |

The result was mixed across seeds. A settlement audit (`sac/experiments/settlement-window-audit/`) then measured how many trips in each reward window had started under the previous setting. That led to 04: train in the disruption scenario itself.

## Plots

![Whole-run mean overhead of the 200-, 400- and 600-window checkpoints on development seeds 302–304, per seed and averaged. SAC-400 is the lowest on average.](03-sac600-checkpoints.png)

*Whole-run mean overhead of the 200-, 400- and 600-window checkpoints on development seeds 302–304, per seed and averaged. SAC-400 is the lowest on average.* Source: `sac/experiments/comparison-sac-600/checkpoint_comparison.png`.

![Held-out seeds 305–307: SAC-400, the rule-based controller and fixed 0%/60. Mean overhead per 200-tick interval and cumulative mean.](03-sac600-held-out-overhead.png)

*Held-out seeds 305–307: SAC-400, the rule-based controller and fixed 0%/60. Mean overhead per 200-tick interval and cumulative mean.* Source: `sac/experiments/comparison-sac-600/overhead_comparison.png`.

![Held-out seeds 305–307: cumulative completed trips, averaged across the seeds.](03-sac600-held-out-completed-trips.png)

*Held-out seeds 305–307: cumulative completed trips, averaged across the seeds.* Source: `sac/experiments/comparison-sac-600/completed_trips_comparison.png`.

![SAC-400 against the original static configuration on seeds 305–307: mean overhead per 200 ticks and cumulative mean.](03-sac400-vs-original-static-overhead.png)

*SAC-400 against the original static configuration on seeds 305–307: mean overhead per 200 ticks and cumulative mean.* Source: `sac/experiments/comparison-sac400-original-static/overhead_comparison.png`.

![SAC-400 against the original static configuration: mean completed trips across seeds 305–307.](03-sac400-vs-original-static-completed-trips.png)

*SAC-400 against the original static configuration: mean completed trips across seeds 305–307.* Source: `sac/experiments/comparison-sac400-original-static/completed_trips_comparison.png`.

![SAC-400 against fixed 0%/60 in the disruption scenario (seeds 401–403). The corridor blockage (ticks 3,000–7,000) is shaded.](03-sac400-disruption-overhead.png)

*SAC-400 against fixed 0%/60 in the disruption scenario (seeds 401–403). The corridor blockage (ticks 3,000–7,000) is shaded.* Source: `sac/experiments/scenario-sac400-vs-fixed/overhead_comparison.png`.

![Disruption scenario: cumulative completed trips.](03-sac400-disruption-completed-trips.png)

*Disruption scenario: cumulative completed trips.* Source: `sac/experiments/scenario-sac400-vs-fixed/completed_trips_comparison.png`.
