# 02 · SAC-200 with lower entropy and a shorter wait

[Experiments log](../README.md) · Previous: [01](../01-2026-11-22-sac-200-native/experiment.md) · Next: [03](../03-2026-11-23-sac-600-low-exploration/experiment.md)

| | |
|---|---|
| Date | 23 Nov 2026 |
| Challenge | CC1 |
| Author | us |
| Parent | 01 |
| Status | Completed; superseded by 03 |
| Run | `sac/experiments/sac-200-alpha01-settle1200/`, settings `sac/SAC_SETTINGS_alpha01_settle1200.json` |
| Evaluation | `sac/experiments/comparison-sac-200-seeds302-304/`, seeds 302–304 |

## What changed

| Setting | 01 | 02 |
|---|---|---|
| Initial entropy coefficient | 1.0 | 0.1 |
| Settlement after an action | 1,800 ticks | 1,200 ticks |
| First decision | tick 2,600 | tick 2,000 |
| Interval between decisions | ~2,400 ticks | ~1,800 ticks |

Everything else (state, reward, action ranges, 200 transitions, seed 110 onward) stayed the same.

## Why

- In 01 the entropy coefficient stayed near 1.0, so the actor kept acting almost randomly.
- A shorter wait gives more transitions per episode for the same simulation time.

The settings file name does not match the folder name exactly, so some secondary settings may differ from this description.

## Results

Seeds 302–304, 3 runs per policy:

| Policy | Mean overhead | Median | Completed trips |
|---|---|---|---|
| Static (original configuration) | 3.252 | 2.520 | 2,580 |
| Rule-based controller | 2.440 | 2.030 | 3,367 |
| SAC from 01 | 2.978 | 2.345 | 2,815 |
| SAC from 02 | 2.765 | 2.206 | 2,968 |

- Training finished in 2 h 2 min. The entropy coefficient ended at 0.095, against 0.95 in 01.
- 02 beat 01 (−7%) but still lost to the rule-based controller.
- **Reward signal:** actions explained 54% of reward variance.

## What it led to

A follow-up grid of fixed settings on the same seeds (`sac/experiments/fixed-grid-seeds302-304/`) showed that the rule-based controller's edge came almost entirely from 0% exploration:

| Fixed exploration / rerouting | Mean overhead |
|---|---|
| 0% / 60 | 2.388 |
| 0% / 150 | 2.420 |
| 15% / 60 | 2.703 |
| 15% / 150 | 2.673 |

That is why 03 narrowed exploration to 0–10% and started from 0%/60.

## Plots

![Seeds 302–304: static, rule-based, SAC from 01 and SAC from 02. Mean overhead per 200 ticks and cumulative mean, averaged over the seeds.](02-seeds302-304-overhead.png)

*Seeds 302–304: static, rule-based, SAC from 01 and SAC from 02. Mean overhead per 200 ticks and cumulative mean, averaged over the seeds.* Source: `sac/experiments/comparison-sac-200-seeds302-304/overhead_comparison.png`.

![Seeds 302–304: completed smart-car trips, averaged over the seeds.](02-seeds302-304-completed-trips.png)

*Seeds 302–304: completed smart-car trips, averaged over the seeds.* Source: `sac/experiments/comparison-sac-200-seeds302-304/completed_trips_comparison.png`.
