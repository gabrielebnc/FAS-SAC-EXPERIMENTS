# 09 · Reactive SAC deciding every 500 ticks → SAC-500t-360 (CC2 submission)

[Experiments log](../README.md) · Previous: [08](../08-2026-12-02-cc2-timing-pilot/experiment.md) · Next: [10](../10-2026-12-02-cc2-reactive-continuation/experiment.md)

| | |
|---|---|
| Date | 2 Dec 2026 (training 113 min); confirmations 3 Dec |
| Challenge | CC2 |
| Author | us |
| Parent | 06 (scales, action bounds, warm-up grid), fresh weights |
| Status | Completed; **SAC-500t-360 was the CC2 submission** (`cc2-final`) |
| Run | `sac/experiments/cc2-reactive-540/`, settings `sac/SAC_SETTINGS_cc2_reactive_540.json` |
| Model | SAC-500t-360, `419cd54b…` |
| Evaluations | `cc2-reactive-540/comparison/` (seeds 1801–1802); `cc2-grid-vs-sac360/` (8101–8103); `cc2-sac360-confirmation-20/` (8201–8220) |
| Full design | [Reactive SAC pilot](../../crowdnav/cc2-reactive-sac.md) · [Training record](../../crowdnav/cc2-reactive-sac-run.md) |

## What changed

- **Decisions:** every 500 ticks, at ticks 1,000, 1,500 … 9,500 (18 per episode), both in training and in deployment. There is no settlement wait.
- **Reward:** `−mean_overhead / 2.3139 − max(0, 1 − completion_rate / 0.2723)` per decision interval. It uses the mean again, because CC2 scores the mean.
- **Delayed effects:** 3-step returns with γ 0.95 (weights 1, 0.95 and 0.9025), so each decision is credited with about 1,500 ticks of outcomes.
- **State (11 inputs):**
  - 7 situational inputs: median overhead, completion rate, population, population trend, current exploration, current rerouting, and change in median overhead.
  - 4 inputs for the two previous decisions.
- **Actions:** exploration 0–10%, rerouting 10–150, cutoff 1,000 (as in 06).
- **Budget:** 30 episodes, seeds 1901–1930, 540 transitions, 2,032 updates, with exports at 180, 360 and 540 windows.

## Why

07 and 08 showed that an actor must be trained at the cadence it is deployed at. Deciding every 500 ticks gives many more transitions per episode than the 2,400-tick hold. The n-step return was meant to credit the delayed effects that a settlement wait had handled before.

## Results

Checkpoint screen, seeds 1801–1802:

| Policy | Published mean | Median |
|---|---|---|
| reactive-180 | 2.726 | 2.155 |
| **reactive-360** | **2.664** | 2.118 |
| reactive-540 | 2.852 | 2.128 |
| Reference SAC-200 (06) | 2.717 | 2.142 |
| Fixed 0% / 10 / 1,000 | 2.730 | 2.156 |
| CC2Challenge | 2.880 | 2.189 |

Fresh seeds 8101–8103:

| Policy | Published mean | Median |
|---|---|---|
| **SAC-360** | **2.709** | 2.129 |
| Fixed 0% / 10 / 1,000 | 2.719 | 2.116 |
| Fixed 0% / 10 with cutoff 2,000 and weight 0.5 (winner of the weight grid in 11) | 2.738 | 2.203 |
| CC2Challenge | 2.907 | 2.178 |

Confirmation on 20 matched seeds (8201–8220) against CC2Challenge:
- SAC-360 won 19 of 20.
- Its paired reduction was 4.35% (95% bootstrap CI 3.33–5.37%), sign test p = 0.00004.
- It completed 125 more trips per run.

Local check of the packaged submission on 30 more seeds (9301–9330, 3 Dec, `.local-assessment/cc2-baseline-30-uAepJJ/`) against CC2Challenge:
- Mean overhead was lower on 27 of 30 seeds, by 3.8% on average (95% bootstrap CI 2.5–5.1%), with 164 more trips per run.
- Median overhead was lower on only 22 of 30 seeds, by 1.5% on average.

## What the retrospective found (14 Dec)

- **The actor ignores traffic.** It settles at about 8.9% exploration / 38 ticks within 4–5 decisions from any start, under normal and severe congestion alike. The early 130 → 89 → 97 → 29 swing seen in every run was the actor settling, not a reaction to the extra cars.
- **The reward did not see the actions.** Time plus seed explained 67% of reward variance, and the actions only 0.9% (p = 0.43, no better than shuffled actions).
- **The checkpoints are three constants.** The 180, 360 and 540 exports settle at different fixed settings, so picking SAC-360 on 2 seeds amounted to picking the luckiest constant.
- **The win came from the cutoff.** Against fixed 0%/10/1,000, SAC-360 was level (−3.4%, +1.5% and +1.0% on 8101–8103). Most of the gap to CC2Challenge is cutoff 1,000 against the challenge's cutoff 90.

## Plots

![Reactive checkpoints 180, 360 and 540 against fixed 0%/10 on seeds 1801 and 1802: mean overhead difference (%) and additional completed trips. Checkpoint 360 is clearly best (−2.3% on average, both seeds gaining trips); 540 is worse than the fixed setting on both seeds.](09-reactive-checkpoints-vs-fixed.png)

*Reactive checkpoints 180, 360 and 540 against fixed 0%/10 on seeds 1801 and 1802: mean overhead difference (%) and additional completed trips. Checkpoint 360 is clearly best (−2.3% on average, both seeds gaining trips); 540 is worse than the fixed setting on both seeds.* Source: `sac/experiments/cc2-reactive-540/comparison/validation_curve.png`.

![Checkpoint screen on seeds 1801–1802: reactive 180/360/540, reference SAC-200, fixed 0%/10 and CC2Challenge. Mean overhead per 200-tick interval and cumulative mean.](09-reactive-screen-overhead.png)

*Checkpoint screen on seeds 1801–1802: reactive 180/360/540, reference SAC-200, fixed 0%/10 and CC2Challenge. Mean overhead per 200-tick interval and cumulative mean.* Source: `sac/experiments/cc2-reactive-540/comparison/overhead_comparison.png`.

![Checkpoint screen: cumulative completed trips.](09-reactive-screen-completed-trips.png)

*Checkpoint screen: cumulative completed trips.* Source: `sac/experiments/cc2-reactive-540/comparison/completed_trips_comparison.png`.

![Seeds 8101–8103: SAC-360, fixed 0%/10 with cutoff 2,000 / weight 0.5, fixed 0%/10 with cutoff 1,000 / weight 1, and CC2Baseline. Published mean overhead and completed trips per seed.](09-sac360-vs-fixed-per-seed.png)

*Seeds 8101–8103: SAC-360, fixed 0%/10 with cutoff 2,000 / weight 0.5, fixed 0%/10 with cutoff 1,000 / weight 1, and CC2Baseline. Published mean overhead and completed trips per seed.* Source: `sac/experiments/cc2-grid-vs-sac360/per_seed_comparison.png`.

![Seeds 8101–8103: the same comparison over the run.](09-sac360-vs-fixed-overhead.png)

*Seeds 8101–8103: the same comparison over the run.* Source: `sac/experiments/cc2-grid-vs-sac360/overhead_comparison.png`.

![Seeds 8101–8103: cumulative completed trips.](09-sac360-vs-fixed-completed-trips.png)

*Seeds 8101–8103: cumulative completed trips.* Source: `sac/experiments/cc2-grid-vs-sac360/completed_trips_comparison.png`.

![20-seed confirmation (8201–8220): mean overhead reduction of SAC-500t-360 against CC2Challenge per seed. One loss (8208).](09-confirmation-20-paired.png)

*20-seed confirmation (8201–8220): mean overhead reduction of SAC-500t-360 against CC2Challenge per seed. One loss (8208).* Source: `sac/experiments/cc2-sac360-confirmation-20/paired_overhead.png`.

![20-seed confirmation: mean overhead per 200-tick interval and cumulative published mean, averaged over the seeds; slowdown shaded.](09-confirmation-20-overhead.png)

*20-seed confirmation: mean overhead per 200-tick interval and cumulative published mean, averaged over the seeds; slowdown shaded.* Source: `sac/experiments/cc2-sac360-confirmation-20/overhead_comparison.png`.

![20-seed confirmation: mean cumulative completed trips.](09-confirmation-20-completed-trips.png)

*20-seed confirmation: mean cumulative completed trips.* Source: `sac/experiments/cc2-sac360-confirmation-20/completed_trips.png`.

![Local check on 30 more seeds (9301–9330): mean overhead reduction against CC2Challenge per seed (27 of 30 better, 3.8% lower on average).](09-local-30-paired-mean.png)

*Local check on 30 more seeds (9301–9330): mean overhead reduction against CC2Challenge per seed (27 of 30 better, 3.8% lower on average).* Source: `.local-assessment/cc2-baseline-30-uAepJJ/paired_overhead.png`.

![Same 30 seeds: median overhead reduction per seed (22 of 30 better, 1.5% lower on average).](09-local-30-paired-median.png)

*Same 30 seeds: median overhead reduction per seed (22 of 30 better, 1.5% lower on average).* Source: `.local-assessment/cc2-baseline-30-uAepJJ/paired_median_overhead.png`.

![Same 30 seeds: overhead over the run, averaged.](09-local-30-overhead.png)

*Same 30 seeds: overhead over the run, averaged.* Source: `.local-assessment/cc2-baseline-30-uAepJJ/overhead_comparison.png`.

![Same 30 seeds: mean cumulative completed trips.](09-local-30-completed-trips.png)

*Same 30 seeds: mean cumulative completed trips.* Source: `.local-assessment/cc2-baseline-30-uAepJJ/completed_trips.png`.
