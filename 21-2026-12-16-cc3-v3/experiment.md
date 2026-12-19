# 21 · CC3 V3 (CC3 submission, `cc3-final`)

[Experiments log](../README.md) · Previous: [20](../20-2026-12-15-cc3-adaptive-2d/experiment.md) · Next: [22](../22-2026-12-16-cc3-offline-relabel/experiment.md)

| | |
|---|---|
| Date | 16 Dec 2026 (commit `48950b5` at 03:41; our evaluation and release later the same day) |
| Challenge | CC3 |
| Author | Benjamin-AA for the model; us for the evaluation, polish and release |
| Parent | 19 |
| Status | **Submitted.** The polished version is on `cc3-experimental`, tag `cc3-final` (`1e0246c`), release "FAS - CrowdNav - Code Challenge 3" |
| Configs | `sac/config/cc3_sac_v3.json` (penalty 0.7) and `cc3_sac_v3_linear01.json` (penalty 0.1). The committed model matches `linear01` |
| Model | `2bee89a3…` (`models/cc3_sac.json`) |
| Evaluation | `cc3-dev/sac/experiments/fast-eval/` (report `REPORT.md`): 6 scenarios × seeds 5001–5005, paired with the baseline; `release-v3-e2e/` for the release check |

## What changed

| Setting | V2 (19) | V3 |
|---|---|---|
| Interval range | 30–150 | **60–130** |
| Cutoff range | 200–1,000 | 200–1,000 |
| Reward | `10·(1 − 0.7·median/2.1 − 0.3·routes/budget)` | **`10·(1 − median/2.1 − 0.1·max(0, routes/budget − 1))`** |
| Route budget | 0.00548 | **0.0039** routes per car-tick (about 10% below the baseline's rate) |
| Warm-up grid | 5 × 3 | **5 × 5**: intervals {60, 75, 90, 110, 130} × cutoffs {200, 400, 600, 800, 1,000} |

Unchanged from V2: 100-tick decisions from tick 200, 200-tick observation against a 600-tick reference, the 8 inputs, σ 0, start 90 / 600, γ 0.99 with 5-step returns, and the scenario families. Training used about 4,100 decision windows (roughly 40 episodes), none of them `cc3-test`.

## Why

The commits give no rationale. The changes appear to address what V2 showed:
- V2 sat at the top of its interval range.
- It lost the `cc3-test` median while saving far more routes than grading rewards.

A narrower interval range and a hinge-only route term move the objective back to the median, with routes as a constraint. The tag `cc3-v3-validated` claimed validation on the official CC3 scenario, but the branch holds no results for this model.

## Results

Our evaluation, 16 Dec. All 120 runs completed, with 0 unconfirmed commands in 2,940 decisions. "Fixed 91/700" is V3's median decision held constant.

| Scenario | V3 | Our model (17) | Fixed 91/700 |
|---|---|---|---|
| `cc3-test` | +0.011 FAIL | +0.007 FAIL | +0.005 FAIL |
| extreme | +0.002 FAIL | −0.029 pass | +0.011 FAIL |
| gen-2 | −0.038 pass | −0.049 pass | −0.071 pass |
| gen-4 | −0.040 pass | −0.033 pass | −0.036 pass |
| top-3 | −0.042 pass | −0.059 pass | −0.003 pass |
| top-5 | −0.007 pass | +0.006 FAIL | −0.003 pass |
| **Passed** | **4/6** | **4/6** | **4/6** |
| Median vs baseline (30 runs) | −0.019 ± 0.010 | −0.026 ± 0.009 | −0.016 ± 0.010 |
| Routes vs baseline | −20% | −19% | −18% |

Each cell is the median change against the baseline per scenario, where negative is better.

- **Against its own fixed setting:** −0.003 ± 0.007, so the adaptation adds nothing.
- **Against 17:** +0.007 ± 0.008, a statistical tie.
- **The "validated" claim:** it was not reproduced. On 5 fresh seeds V3 fails `cc3-test` by +0.011 ± 0.012.
- **Behaviour:**
  - In the five CC3-like scenarios it sits at about 91 / 700 and barely changes between phases.
  - Only under 1,400 cars (extreme) does it lengthen the interval, to about 121. That saved routes (−28%) but did not help the median.
  - The cutoff jitters by about 120 per decision, mostly following the previous interval and the 200-tick throughput ratio.
- **Why it cannot learn more:**
  - At 100 ticks, twin noise (0.25) is about equal to the spread between configs from interval 25 to 200 (0.27). Re-measured on 17 Dec with the configuration fixed at startup (cc3-test, 6 configurations × 10 identical runs): 0.227 vs 0.233, the configuration explaining 5% of the variance (`cc3-dev/sac/experiments/noise-test/REPORT.md`).
  - The median trip lasts about 379 ticks and only 9% finish within 100 ticks of departure, so each window's median mostly reflects earlier decisions.
- **Cutoff:** a later fixed-setting test found that cutoff 1,000 beats 700 at interval 90 (−0.016 ± 0.010 over 30 paired runs), which probably explains part of V3's small deficit.

## Outcome

- **Choice:** the user chose to submit V3, although it was tied with 17.
- **Polish for the release on `cc3-experimental`:**
  - The strategy's settings and code were trimmed.
  - If the model fails to load, the strategy now holds the start setting (90 / 600 / σ 0) instead of raising.
- **Regression checks:**
  - 0 knob mismatches on 50,000 states.
  - 2,357 identical commands across 20 replayed runs with injected failures.
  - 12 identical exemplar cases.
- **End to end:** `python run_challenge.py` was run from a clean course checkout with only `requests` and `jsonschema` installed.
  - All 30 of 30 runs finished, with 98 decisions each.
  - The median was −0.022 ± 0.012 against the baseline, with 4/6 passed and routes −20%.
  - Against the original V3 it was −0.003 ± 0.010, the same within noise.

## Plots

![New (17 Dec). Polished V3 (cc3-final) against the course baseline on cc3-test, mean of 5 paired seeds (5001–5005): median overhead per 500-tick window, running median of all trips (the graded measure), cumulative routes, and the rerouting interval in force. Road closures shaded, car-count changes dashed.](21-cc3-test-v3-vs-baseline-timeline.png)

*New (17 Dec). Polished V3 (cc3-final) against the course baseline on cc3-test, mean of 5 paired seeds (5001–5005): median overhead per 500-tick window, running median of all trips (the graded measure), cumulative routes, and the rerouting interval in force. Road closures shaded, car-count changes dashed.* Made on 17 Dec with [`plot_cc3_test_v3.py`](plot_cc3_test_v3.py) from `release-v3-e2e/cc3-test/release-v3/` and `fast-eval/cc3-test/baseline/` (seeds 5001–5005).

![New (17 Dec). Same runs, per seed: whole-run median and routes. V3's median is 2.0764 against 2.0740 (+0.0024, lower on 2 of 5 seeds), with 18.4% fewer routes, fewer on every seed. On these 5 seeds that is a `cc3-test` fail on the median. This is the polished release run (`release-v3-e2e`); the +0.011 in log 21's results table is the original V3 (`fast-eval/sac-fast`). Both fail `cc3-test` on the median.](21-cc3-test-v3-vs-baseline-per-seed.png)

*New (17 Dec). Same runs, per seed: whole-run median and routes. V3's median is 2.0764 against 2.0740 (+0.0024, lower on 2 of 5 seeds), with 18.4% fewer routes, fewer on every seed. On these 5 seeds that is a `cc3-test` fail on the median. This is the polished release run (`release-v3-e2e`); the +0.011 in log 21's results table is the original V3 (`fast-eval/sac-fast`). Both fail `cc3-test` on the median.* Made on 17 Dec with [`plot_cc3_test_v3.py`](plot_cc3_test_v3.py) from `release-v3-e2e/cc3-test/release-v3/` and `fast-eval/cc3-test/baseline/` (seeds 5001–5005).
