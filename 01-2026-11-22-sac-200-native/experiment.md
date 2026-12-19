# 01 · SAC-200 native (first SAC)

[Experiments log](../README.md) · Next: [02](../02-2026-11-23-sac-200-alpha01-settle1200/experiment.md)

| | |
|---|---|
| Date | 22–23 Nov 2026 |
| Challenge | CC1 (750 cars, no disruptions) |
| Author | us |
| Parent | none; earlier work used a rule-based controller |
| Status | Completed; superseded by 02 |
| Run | `sac/experiments/sac-200-native/` (settings in its `SAC_SETTINGS.json`). A first launch with the same settings, `sac-200-initial-start/`, was stopped after one minute and restarted |
| Evaluation | `sac/experiments/comparison-sac-200-seed301/`, seed 301 |

## What changed

First Stable-Baselines3 SAC pipeline for CrowdNav.

- **State (6 inputs):** recent mean overhead, smart-car completion rate, active cars, car trend, current exploration, current rerouting interval.
- **Actions (2):** route exploration 0–50% and rerouting interval 30–600 ticks (log scale).
- **Reward:** relative reduction in mean completed-trip overhead, minus a penalty when throughput falls below a calibrated floor.
- **Timing:** each action settles for 1,800 ticks, then a 600-tick window is measured, so the first decision is at about tick 2,600 and later ones every ~2,400 ticks.
- **Learner:** actor 2×32, twin critics 2×64, entropy auto starting at 1.0, γ 0.95, 1 gradient update per transition, 200 transitions (168 updates), 100,000-tick episodes from seed 110.
- **Calibration (supporting run, seed 101):** one fixed-configuration run set `rate_floor` 0.2723 (10th percentile of window completion rates), `rate_scale` 0.3096 and a mean-based `overhead_scale` 3.079. The rate constants stayed in every reward up to CC2.

## Why

To find out whether an RL policy could learn useful routing settings at all, and to build the training, export and deployment chain (frozen actor evaluated in plain Python) that every later iteration reused.

## Results

Seed 301, one 10,000-tick run per policy:

| Policy | Mean overhead | Median | Completed trips |
|---|---|---|---|
| Static (original configuration) | 3.234 | 2.509 | 2,641 |
| Rule-based controller | 2.394 | 2.028 | 3,438 |
| SAC-200 | 2.891 | 2.380 | 2,899 |

- SAC beat doing nothing by 10.6% but lost clearly to the rule-based controller.
- It changed configuration only twice in the run.
- **Reward signal (measured on 14 Dec):** actions explained 57% of reward variance, because the range included clearly bad settings such as 50% exploration. The agent learned mainly to avoid them.
- The learned entropy coefficient was still 0.95 at the end, so the actor stayed close to random. That motivated 02.

## Plots

![Seed 301: static, rule-based and SAC-200. Mean overhead per 200-tick interval (top) and cumulative mean (bottom).](01-seed301-overhead.png)

*Seed 301: static, rule-based and SAC-200. Mean overhead per 200-tick interval (top) and cumulative mean (bottom).* Source: `sac/experiments/comparison-sac-200-seed301/overhead_comparison.png`.

![Seed 301: cumulative completed trips for the same three policies.](01-seed301-completed-trips.png)

*Seed 301: cumulative completed trips for the same three policies.* Source: `sac/experiments/comparison-sac-200-seed301/completed_trips_comparison.png`.
