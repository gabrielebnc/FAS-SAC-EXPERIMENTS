# 06 · SAC-200 on the literal CC2 scenario, negative median cost

[Experiments log](../README.md) · Previous: [05](../05-2026-11-24-sac-200-scenario-median/experiment.md) · Next: [07](../07-2026-12-02-cc2-cadence-rolling/experiment.md)

| | |
|---|---|
| Date | 30 Nov 2026 (training 6 h 15 min); official comparison 30 Nov – 2 Dec |
| Challenge | CC2 |
| Author | us |
| Parent | 05 |
| Status | Completed; reference "SAC-200" for 07–09 |
| Run | `sac/experiments/sac-200-cc2-negative/`, settings `sac/SAC_SETTINGS_cc2_negative_200.json` |
| Model | `6ea549bd…` |
| Evaluations | `sac/experiments/comparison-cc2-negative-200/` (seeds 1501–1503); `sac/experiments/comparison-cc2-official-2seeds/` (seeds 1601–1602) |

## What changed

- **Scenario:** the literal CC2 scenario.
  - Cars go from 750 to 900 at tick 2,000.
  - Edges `2788#0`, `-2788#0`, `gneE35` and `-gneE35` drop to 1 m/s at tick 3,000 and return to 25 m/s at 7,000.
  - Simulator seeds start at 1301.
- **Reward:** `−median / 2.3139 − max(0, 1 − completion_rate / rate_floor)`. This is a negative cost instead of the relative reduction used up to 05, and empty windows get the capped overhead of 30.
- **Actions:**
  - Exploration 0–10% (linear).
  - Rerouting 10–150 ticks (log, midpoint 60), down from 30–150.
  - Freshness cutoff fixed at 1,000 and sent with every command.
- **Warm-up:** the first 32 transitions cover the 4 × 4 grid of exploration {0, 1, 5, 10}% × rerouting {10, 30, 60, 150} twice, in shuffled passes.
- **Kept from 05:** settlement of 2,400 + 600 ticks, the 7 inputs, 200 windows and 672 updates. Initial entropy went back to 0.1.

## Why

- **Cutoff:** the CC2 grid showed that cutoff 1,000 gave most of the gain over CC2Baseline, so the agent was not asked to learn it.
- **Rerouting range:** the best fixed rerouting interval was 10, below the old range.
- **Scenario:** training on CC2 itself removed the mismatch between the custom scenario and the graded one.
- **Choices made by the user:** the median, cutoff 1,000 and rerouting bounds of 10–150.

## Results

Fresh seeds 1501–1503 (published score = CC2's mean-based score):

| Policy | Published mean | Median |
|---|---|---|
| Fixed 0% / 10 / 1,000 | 2.791 | 2.149 |
| Previous median SAC-200 (05) | **2.737** | 2.141 |
| New SAC-200 | 2.784 | 2.147 |

Against the supplied CC2Baseline, seeds 1601–1602:

| Policy | Published mean | Median | Completed trips |
|---|---|---|---|
| SAC-200 (this run) | **2.674** | 2.130 | 3,926 |
| CC2Baseline | 2.846 | 2.123 | 3,789 |
| Fixed 0% / 10 / 1,000 | 2.784 | 2.135 | 3,920 |

- **Against the course baseline:** it scored 6.1% lower on the published score than CC2Baseline, but its median was slightly higher. On the fresh seeds it was mixed against the fixed setting and the previous SAC.
- **Carryover:** departures from the previous setting were 0.2% of reward trips.
- **Reward signal:** in 90% of windows the reward fell within a band only 0.22 wide, timing explained most of that band, and the actions explained 6%.
- **Diagnosis (2 Dec, `sac/experiments/cc2-sac-diagnosis/`):**
  - Only about 12% of trips were ever measured, because of the long settlement.
  - The throughput penalty never fired.
  - A large share of window trips had started under the previous setting.

## What it led to

The diagnosis raised a question about timing. Decisions came only 2 per episode and late, from tick 3,200. That led to two tests on 2 Dec: running this frozen actor more often (07), and training with an earlier first decision (08).

## Plots

![CC2, seeds 1501–1503: fixed 0%/10, the previous median SAC (05) and the new SAC. Median overhead per 200-tick interval and cumulative median; slowdown (3,000–7,000) shaded, car increase dotted.](06-cc2-seeds1501-1503-overhead.png)

*CC2, seeds 1501–1503: fixed 0%/10, the previous median SAC (05) and the new SAC. Median overhead per 200-tick interval and cumulative median; slowdown (3,000–7,000) shaded, car increase dotted.* Source: `sac/experiments/comparison-cc2-negative-200/overhead_comparison.png`.

![CC2, seeds 1501–1503: cumulative completed trips.](06-cc2-seeds1501-1503-completed-trips.png)

*CC2, seeds 1501–1503: cumulative completed trips.* Source: `sac/experiments/comparison-cc2-negative-200/completed_trips_comparison.png`.

![Seeds 1601–1602: SAC-200 against the supplied CC2Baseline, fixed 0%/10/1,000 and a constant 4.3%/50. Median overhead per 200-tick interval and cumulative median; slowdown shaded.](06-cc2-official-seeds1601-1602-overhead.png)

*Seeds 1601–1602: SAC-200 against the supplied CC2Baseline, fixed 0%/10/1,000 and a constant 4.3%/50. Median overhead per 200-tick interval and cumulative median; slowdown shaded.* Source: `sac/experiments/comparison-cc2-official-2seeds/overhead_comparison.png`.

![Seeds 1601–1602: cumulative completed trips.](06-cc2-official-seeds1601-1602-completed-trips.png)

*Seeds 1601–1602: cumulative completed trips.* Source: `sac/experiments/comparison-cc2-official-2seeds/completed_trips_comparison.png`.
