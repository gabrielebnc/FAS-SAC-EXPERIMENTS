# 11 · SAC-360 deployed with travel-time weight 0.5 and cutoff 2,000 (SAC-500t-360-2000_5)

[Experiments log](../README.md) · Previous: [10](../10-2026-12-02-cc2-reactive-continuation/experiment.md) · Next: [12](../12-2026-12-11-cc3-two-knob/experiment.md)

| | |
|---|---|
| Date | 2–3 Dec 2026 |
| Challenge | CC2 |
| Author | us |
| Parent | 09 (same actor, `419cd54b…`) |
| Status | Completed; deployed (`555b9a9`) and then reverted to the default (`5ac2594`). No reason for the revert is recorded |
| Runs | `sac/experiments/cc2-freshness-weight-grid/`; `cc2-sac360-weight05-cutoff2000/` (8101–8103); `cc2-sac360-confirmation-20-weight05-cutoff2000/` (8201–8220); `.local-assessment/cc2-2000-5-vs-baseline-25-*` |

## What changed

The actor's weights and decisions are unchanged. It runs with two different fixed knobs:
- `average_edge_duration_factor` (the measured travel-time weight in the edge cost) is 0.5 instead of 1.
- `freshness_cut_off_value` is 2,000 instead of 1,000.

## Why

A grid over cutoff {1,000, 2,000} × weight {0.5, 1, 2} ran with the fixed 0% / 10 policy on seeds 1801–1802. The grid did not involve SAC.

| Cutoff / weight | Published mean | Change vs 1,000 / 1 |
|---|---|---|
| 2,000 / 0.5 | 2.542 | **−6.9%** |
| 1,000 / 0.5 | 2.627 | −3.8% |
| 2,000 / 1 | 2.651 | −2.8% |
| 2,000 / 2 | 2.681 | −1.7% |
| 1,000 / 1 | 2.730 | 0 |
| 1,000 / 2 | 2.778 | +1.8% |

## Results

- **Seeds 8101–8103 vs CC2Challenge:** −2.7%, −7.7% and −6.6% on the published score (5.7% on average).
- **20 matched seeds (8201–8220) vs CC2Challenge:** won 20 of 20, with a 6.43% paired reduction.
- **Same 20 seeds vs default SAC-360:** won 13 of 20, −2.1% (95% CI 0.5–3.9%), sign test p = 0.26.
- **25-seed local check vs the baseline:** won 24 of 25, −6.6% mean overhead (95% CI 5.1–8.1%). The median improved only 0.8%, which was not significant (p = 0.15).

**Takeaway:** the improvement comes from the two fixed knobs, found by a grid on a fixed policy, and not from learning. CC2 scored the mean, so most of the gain was in long trips.

## Plots

![Weight grid on the fixed 0%/10 policy, seeds 1801–1802: mean overhead change against cutoff 1,000 / weight 1, by scenario phase. Cutoff 2,000 / weight 0.5 is best overall (−6.9%).](11-weight-grid-by-phase.png)

*Weight grid on the fixed 0%/10 policy, seeds 1801–1802: mean overhead change against cutoff 1,000 / weight 1, by scenario phase. Cutoff 2,000 / weight 0.5 is best overall (−6.9%).* Source: `sac/experiments/cc2-freshness-weight-grid/grid-overhead-by-phase.png`.

![SAC-360 with weight 0.5 / cutoff 2,000 against CC2Baseline on seeds 8101–8103: published mean overhead and completed trips.](11-2000-5-seeds8101-8103.png)

*SAC-360 with weight 0.5 / cutoff 2,000 against CC2Baseline on seeds 8101–8103: published mean overhead and completed trips.* Source: `sac/experiments/cc2-sac360-weight05-cutoff2000/comparison.png`.

![20-seed confirmation (8201–8220) of the 2000_5 variant against CC2Challenge: mean overhead reduction per seed (20 of 20 better).](11-2000-5-confirmation-20-paired.png)

*20-seed confirmation (8201–8220) of the 2000_5 variant against CC2Challenge: mean overhead reduction per seed (20 of 20 better).* Source: `sac/experiments/cc2-sac360-confirmation-20-weight05-cutoff2000/paired_overhead.png`.

![2000_5 against CC2Challenge over the run, averaged over the 20 seeds.](11-2000-5-confirmation-20-overhead.png)

*2000_5 against CC2Challenge over the run, averaged over the 20 seeds.* Source: `sac/experiments/cc2-sac360-confirmation-20-weight05-cutoff2000/overhead_comparison.png`.

![2000_5 against CC2Challenge: mean cumulative completed trips.](11-2000-5-confirmation-20-completed-trips.png)

*2000_5 against CC2Challenge: mean cumulative completed trips.* Source: `sac/experiments/cc2-sac360-confirmation-20-weight05-cutoff2000/completed_trips.png`.

![2000_5 against the default SAC-360 on the same 20 seeds: mean overhead reduction per seed (13 of 20 better).](11-2000-5-vs-default-paired.png)

*2000_5 against the default SAC-360 on the same 20 seeds: mean overhead reduction per seed (13 of 20 better).* Source: `sac/experiments/cc2-sac360-confirmation-20-weight05-cutoff2000/vs-default/paired_overhead.png`.

![2000_5 against the default SAC-360 over the run.](11-2000-5-vs-default-overhead.png)

*2000_5 against the default SAC-360 over the run.* Source: `sac/experiments/cc2-sac360-confirmation-20-weight05-cutoff2000/vs-default/overhead_comparison.png`.

![2000_5 against the default SAC-360: cumulative completed trips.](11-2000-5-vs-default-completed-trips.png)

*2000_5 against the default SAC-360: cumulative completed trips.* Source: `sac/experiments/cc2-sac360-confirmation-20-weight05-cutoff2000/vs-default/completed_trips.png`.

![Local check on 25 seeds (9401–9425): mean overhead reduction of 2000_5 against CC2Challenge per seed (24 of 25 better).](11-local-25-paired-mean.png)

*Local check on 25 seeds (9401–9425): mean overhead reduction of 2000_5 against CC2Challenge per seed (24 of 25 better).* Source: `.local-assessment/cc2-2000-5-vs-baseline-25-EZwfOK/paired_overhead.png`.

![Same 25 seeds: median overhead reduction per seed (16 of 25 better, 0.8% lower on average, not significant).](11-local-25-paired-median.png)

*Same 25 seeds: median overhead reduction per seed (16 of 25 better, 0.8% lower on average, not significant).* Source: `.local-assessment/cc2-2000-5-vs-baseline-25-EZwfOK/paired_median_overhead.png`.

![Same 25 seeds: overhead over the run, averaged.](11-local-25-overhead.png)

*Same 25 seeds: overhead over the run, averaged.* Source: `.local-assessment/cc2-2000-5-vs-baseline-25-EZwfOK/overhead_comparison.png`.

![Same 25 seeds: mean cumulative completed trips.](11-local-25-completed-trips.png)

*Same 25 seeds: mean cumulative completed trips.* Source: `.local-assessment/cc2-2000-5-vs-baseline-25-EZwfOK/completed_trips.png`.
