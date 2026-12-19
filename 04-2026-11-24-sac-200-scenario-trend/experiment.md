# 04 · SAC-200 trained in the disruption scenario, with a trend input

[Experiments log](../README.md) · Previous: [03](../03-2026-11-23-sac-600-low-exploration/experiment.md) · Next: [05](../05-2026-11-24-sac-200-scenario-median/experiment.md)

| | |
|---|---|
| Date | 24 Nov 2026 |
| Challenge | Custom disruption scenario (precursor to CC2) |
| Author | us |
| Parent | 03 (reward and action ranges), fresh weights |
| Status | Completed; superseded by 05 |
| Run | `sac/experiments/sac-200-scenario-trend/`, settings `sac/SAC_SETTINGS_scenario_200.json` |
| Model | `d89305ce…` |
| Evaluation | `sac/experiments/comparison-scenario-200/`, seeds 601–603 |

## What changed

- **Training scenario:** every episode is a fresh 10,000-tick run of the disruption scenario. Cars go from 750 to 1,000 at tick 2,000, and the central corridor is blocked from tick 3,000 to 7,000. Earlier runs trained on CC1 traffic.
- **State:** a 7th input, the relative change in overhead between consecutive measurement windows, set to 0 at the start of each episode.
- **Timing:** settlement shortened to 1,050 ticks, still followed by a 600-tick window.
- **Learner:**
  - Initial entropy 0.01.
  - 4 gradient updates per transition after 32 warm-up transitions (672 updates in total).
  - Critics that treat every non-positive exploration output as 0%.
- **Actions:** exploration 0–10%, rerouting 30–150 (as in 03).
- **Audits:** every episode writes a reward-window audit and departure-carryover counts.
- **Budget:** 200 windows over 50 episodes, seeds 501–550.

## Why

- SAC-400 had never seen a disruption, and in the disruption scenario it only tied the fixed setting (see 03).
- The trend input was meant to let the policy notice a surge or blockage.
- Shorter episodes with events let each episode cover several phases.

## Results

Seeds 601–603:

| Policy | Mean overhead | Median | Completed trips |
|---|---|---|---|
| Fixed 0% / 60 | 3.393 | 2.312 | 2,907 |
| SAC-400 (03) | 3.441 | 2.331 | 2,782 |
| SAC-200, scenario + trend | 3.452 | 2.324 | 2,962 |

- **No improvement:** it did not beat the fixed setting or SAC-400.
- **Carryover:** 11.4% of the trips in a reward window had started under the previous setting, and 140 of 198 windows exceeded the 8% target. The 1,050-tick settlement was too short under congestion.
- **Reward signal:** episode timing plus seed explained 83% of reward variance, and the actions only 3%. Scenario events now dominated the reward.
- **Normalisation:** the 151,855 completed trips from this run later set the median-based `overhead_scale` of 2.3139 (`sac/experiments/median-normalization-calibration.json`). That scale stayed in use through CC2.

## Plots

![Seeds 601–603: fixed 0%/60, SAC-400 (03) and the scenario-trained SAC-200. Mean overhead per 200-tick interval and cumulative mean; blockage shaded.](04-seeds601-603-overhead.png)

*Seeds 601–603: fixed 0%/60, SAC-400 (03) and the scenario-trained SAC-200. Mean overhead per 200-tick interval and cumulative mean; blockage shaded.* Source: `sac/experiments/comparison-scenario-200/overhead_comparison.png`.

![Seeds 601–603: cumulative completed trips.](04-seeds601-603-completed-trips.png)

*Seeds 601–603: cumulative completed trips.* Source: `sac/experiments/comparison-scenario-200/completed_trips_comparison.png`.
