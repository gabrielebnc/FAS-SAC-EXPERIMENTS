# 07 · Frozen SAC-200 deployed every 500 ticks

[Experiments log](../README.md) · Previous: [06](../06-2026-11-30-sac-200-cc2-negative/experiment.md) · Next: [08](../08-2026-12-02-cc2-timing-pilot/experiment.md)

| | |
|---|---|
| Date | 2 Dec 2026 |
| Challenge | CC2 |
| Author | us |
| Parent | 06 (same weights) |
| Status | Completed; rejected |
| Run | `sac/experiments/cc2-followup/cadence/` (plan in `sac/experiments/cc2-followup/README.md`) |
| Evaluation | seeds 1601–1602, paired with 06's official comparison |

## What changed

Deployment only, with no retraining:
- **Decision timing:** after its usual first decision at about tick 3,200, the same frozen actor decides every 500 ticks.
- **State window:** a rolling window of about 600 ticks.
- **Commands:** each routing command is confirmed before the next action.
- **Trend input:** it compares consecutive rolling windows, which can overlap.

## Why

06 made only two decisions per run and missed most of the scenario's phases. The question was whether simply acting more often, with the actor already trained, would help.

## Results

| Policy | Published mean | Median | Completed trips |
|---|---|---|---|
| SAC-200, standard timing (06) | **2.674** | 2.130 | 3,926 |
| SAC-200 every 500 ticks | 2.796 | 2.123 | 3,749 |
| Constant 4.3% / 50 after tick 3,200 | 2.750 | 2.128 | 3,788 |
| Fixed 0% / 10 / 1,000 | 2.784 | 2.135 | 3,920 |
| CC2Baseline | 2.846 | 2.123 | 3,789 |

The faster cadence was worse than the standard one (2.796 vs 2.674). An actor trained on long holds does not transfer to frequent decisions. That pointed to training at the deployment cadence (08, then 09).

## Plots

![Seeds 1601–1602: SAC-200 at its standard timing, the same actor every 500 ticks, a constant 4.3%/50, fixed 0%/10 and CC2Baseline. Mean overhead per 200-tick interval and cumulative mean.](07-cadence-overhead.png)

*Seeds 1601–1602: SAC-200 at its standard timing, the same actor every 500 ticks, a constant 4.3%/50, fixed 0%/10 and CC2Baseline. Mean overhead per 200-tick interval and cumulative mean.* Source: `sac/experiments/cc2-followup/cadence/overhead_comparison.png`.

![Seeds 1601–1602: cumulative completed trips.](07-cadence-completed-trips.png)

*Seeds 1601–1602: cumulative completed trips.* Source: `sac/experiments/cc2-followup/cadence/completed_trips_comparison.png`.
