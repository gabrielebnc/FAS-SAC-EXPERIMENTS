# 22 · Offline relabel of the adaptive SAC's data

[Experiments log](../README.md) · Previous: [21](../21-2026-12-16-cc3-v3/experiment.md)

| | |
|---|---|
| Date | 16 Dec 2026 (morning) |
| Challenge | CC3 |
| Author | us |
| Parent | 20 (same 2,700 stored decisions) |
| Status | Completed; no online fine-tune was run |
| Order | Numbered after 21 because V3 was committed at 03:41 that night. The relabel finished in the morning, before we evaluated V3 and before the user chose V3 as the submission |
| Data | the replay data of `cc3-dev/sac/experiments/adaptive-run-1/` and `adaptive-run-1b/` |

## What changed

- **Reward:** recomputed for all 2,700 stored decisions without any simulation.
  - Same departure-based median term as 20.
  - The route price was removed, so saving routes earns nothing.
  - A penalty applies only above a margin of the baseline's route rate: 0.9 (variants a–c) or 0.85 (variant d).
- **Training:** a fresh SAC trained offline on the relabelled data, four times.

## Why

20 lost to the shipped model because it traded median for route savings that grading does not reward. If the route price explained the whole loss, the actor retrained without it should move back toward intervals of 80–100. This test took minutes, against 3–4 hours for an online fine-tune.

## Results

| Variant | Interval (5th / median / 95th pct) | Cutoff (5th / median / 95th pct) |
|---|---|---|
| a: margin 0.9, seed 0 | 89 / 149 / 263 | 836 / 1,847 / 2,927 |
| b: margin 0.9, seed 1 | 93 / 131 / 221 | 1,311 / 2,313 / 2,906 |
| c: margin 0.9, 2× training | 84 / 153 / 275 | 804 / 1,749 / 2,924 |
| d: margin 0.85, seed 2 | 95 / 152 / 225 | 648 / 1,568 / 2,172 |

- **The interval did not come back to 80–100.** Even with nothing paying for saved routes, all four settled at about 130–155.
- **The cutoff depended on the training seed** (medians 1,568–2,313), so there is no stable preference.
- **Why:**
  - The median differences that decide grading (about 0.01–0.02 between intervals 90 and 150) were only visible in the large fixed-setting grids, with about 35 whole runs per config.
  - Per 1,000-tick window, that is a reward difference of about 0.15 against noise of about 2.2.
  - Resolving it would need well over a thousand decisions per action region, many times the 2,700 spread across the whole action space. An online fine-tune would add only about 500.

**Verdict:**
- **Reward:** the route price was not the whole problem. No per-window reward can give a clear median signal, because the simulator's run-to-run chaos is larger than the knobs' effect.
- **Recommendation:** keep the narrow, grid-chosen range of 17 and let SAC work inside it.

## What followed (supporting, 16 Dec)

The last tests that day were on fixed settings, not on SAC. They checked whether any other operating point could do better.

| Test (cutoff 1,000, σ 0 unless noted) | Result vs baseline (6 scenarios × 5 seeds) |
|---|---|
| Interval 60 / 70 / 80 / 90 | Median −0.020 / −0.032 / −0.030 / **−0.032**; routes +6% / −4% / −11% / **−17%**; passed 0 / 5 / 5 / **6** of 6 |
| Measured weight ×2 / ×4 (`average_edge_duration_factor`) | +0.048 ± 0.009 / +0.112 ± 0.012 worse than ×1, both during and outside blockages |
| Static weight ×2 / ×4 (`max_speed_and_length_factor`) | +0.009 ± 0.009 (tie) / +0.139 ± 0.010 worse than ×1 |

- **Rerouting:** more frequent rerouting does not lower the median.
- **Weights:** the default 1:1 balance between measured and static costs is the best.
- **Blockages:** our settings beat the baseline mainly on trips that depart during a blockage, by about −0.05.
- **Best operating point:** every test pointed to interval 90, cutoff 1,000, σ 0 and default weights, which is where 17 already operates.

Reports: `cc3-dev/sac/experiments/interval-grid/REPORT.md`, `dynamic-weight/REPORT.md` and `static-weight/REPORT.md`.
