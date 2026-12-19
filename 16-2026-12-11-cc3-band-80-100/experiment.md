# 16 · CC3 band SAC, interval 80–100 (`cc3-run-5`)

[Experiments log](../README.md) · Previous: [15](../15-2026-12-11-cc3-narrow-slack-budget/experiment.md) · Next: [17](../17-2026-12-12-cc3-band-sigma0/experiment.md)

| | |
|---|---|
| Date | 11 Dec 2026 |
| Challenge | CC3 |
| Author | us |
| Parent | 15 |
| Status | Completed; superseded by 17 |
| Run | `cc3-dev/sac/experiments/cc3-run-5/` |
| Model | `cc3-dev/sac/experiments/keep/cc3_one_knob_band_r8.json` |
| Evaluations | `cc3-eval-3/` (seeds 2001–2003); `cc3-eval-4/` (fresh seeds 2004–2006) |

## What changed

- **Interval range:** 80–100, so the action [−1, 0, +1] maps to 80, 89 and 100. Warm-up intervals are 80, 87, 93 and 100.
- **Rounds:** 8 rounds (48 episodes) instead of 10.
- **Kept from 15:** cutoff fixed at 1,000 and the slack route budget of 0.00548.

## Why

15 showed that the training reward cannot separate intervals, so SAC ends at whichever edge its range allows. A band where both edges are measured-safe keeps it near the best constant wherever it lands. The cost is that the band leaves little room for any state-dependent gain.

## Results

- **Training:** 8 rounds with no failures. By round 3 the policy sat at the top of the band (mean 99, 87% of decisions at 98 or higher).

Seeds 2001–2003, the seeds that also selected fixed 90/1000:

| Arm | Scenarios passed | Runs with lower median | Mean median | Margin | Mean routes |
|---|---|---|---|---|---|
| Fixed 90/1000 | 9/10 | 21/30 | 2.108 | +0.032 | 32.3k |
| SAC band (round 8) | 6/10 | 19/30 | 2.121 | +0.019 | 30.6k |
| Baseline | — | — | 2.140 | — | 37.7k |

Paired against fixed 90/1000, the band model was +0.0135 ± 0.011 per run, better in 14 of 30. That is indistinguishable. Its misses were by tiny margins (gen-4 −0.005, top-2 −0.009).

Fresh seeds 2004–2006, never used to choose anything:

| Arm | Scenarios passed | Runs with lower median | Mean median | Margin | Mean routes |
|---|---|---|---|---|---|
| Baseline | — | — | 2.123 | — | 37.6k |
| Fixed 90/1000 | 6/10 | 16/30 | 2.120 | +0.004 | 31.9k |
| SAC band (round 8) | 6/10 | 14/30 | 2.123 | +0.000 | 30.3k |

- **Selection inflation:** fixed 90/1000's lead fell from +0.032 to +0.004, because it had been picked as the best of many configurations on the first seeds.
- **Band against the fixed setting:** −0.0035 ± 0.009, so they are equal.
- **Routes:** about 19% below the baseline, which is the safe side.
- **Overhead:** close to a coin flip in each scenario, so the expected result was about 5–7 passes out of 10.

**Verdict:** the band design is the safest SAC so far, but it adds nothing over its fixed twin. The next step was to look for a fixed knob that moves the median (17).
