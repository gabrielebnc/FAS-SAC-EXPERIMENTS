# 12 · CC3 two-knob SAC (`cc3-run-1`)

[Experiments log](../README.md) · Previous: [11](../11-2026-12-03-cc2-sac360-2000-5/experiment.md) · Next: [13](../13-2026-12-11-cc3-one-knob-wide/experiment.md)

| | |
|---|---|
| Date | 11 Dec 2026 (setup and grids 10–11 Dec) |
| Challenge | CC3 |
| Author | us |
| Parent | 09 (SAC recipe, n-step returns, 500-tick decisions) |
| Status | Completed; models kept, not shipped |
| Run | `cc3-dev/sac/experiments/cc3-run-1/` |
| Models | `cc3-dev/sac/experiments/keep/cc3_two_knob_r13.json` (final), `cc3_two_knob_r06.json` |
| Evaluation | `cc3-dev/sac/experiments/cc3-eval-1/`: 10 held-out scenarios × seeds 2001–2003 |

## What changed

**New CC3 infrastructure (uncommitted at the time, later on `cc3-dev`):**
- **Route counter:** the simulation worker counts every `CustomRouter.route` call.
- **Baseline:** the course `cc3_baseline.py` runs unmodified as an arm.
- **Harness:** a paired evaluation harness (`evaluate.py`).
- **Scenarios:** a scenario generator. `gen-1…5` block random main roads, and `top-1…5` block roads from the 10 most heavily used pairs, with up to 1,100 cars.
- **Training:** collects 6 episodes in parallel on separate Docker stacks per round.

**Policy:**
- **Actions (2):** rerouting interval 80–200 and freshness cutoff 600–2,500, both on log scales. Every episode starts at 90 / 1,000. Exploration is 0, and the other knobs stay at their defaults. All nine knobs are sent with every command, and `total_car_counter` passes through unchanged.
- **State (6 inputs, all from the standard monitor):** window mean overhead, its ratio to the previous 3 windows, cars / 750, change in cars, current interval, current cutoff. The 4 lagged-action inputs of 09 were dropped.
- **Reward per 500-tick window:** `10 · (1 − median/2.1 − 3 · max(0, routes/budget − 1))`, where the budget is 0.00438 routes per car-tick, the baseline's mean rate. The median of the trips completed in the window replaces CC2's mean, and the throughput penalty is gone.
- **Learner:** γ 0.95, 3-step returns, batch 32, 4 updates per transition, entropy auto from 0.1. There were 14 rounds × 6 episodes, and round 1 used scripted actions over an interval × cutoff grid.
- **Scenarios:** random draws, 15% `cc3-test` and half on top-load roads. Generator seeds were disjoint from the 10 held-out scenarios.

## Why

- **CC3 scoring:** CC3 scores the median overhead and the route count, and both must beat the baseline. The CC2 policy rerouted every 10 ticks, about six times the baseline's routes.
- **Interval:** the rerouting interval is the only knob that moves both measures (see the grids below).
- **State:** in 09's actor, 7 of 11 inputs were its own recent actions, and its response to them was 5–50 times its response to traffic.
- **SAC required:** the user required the submission to use SAC, and chose the interval and cutoff as its two outputs.

Supporting grids, 10–11 Dec (data in `cc3-dev/sac/experiments/cc3-data/`):

| Grid | What it showed |
|---|---|
| Interval × cutoff on `cc3-test`, 5 seeds | Baseline 2.107 / 37.3k routes. Fixed 120/1000 gave 2.073 / 27.4k, 200/1000 gave 2.078 / 22.6k, and 60/1000 gave 2.050 / 40.3k (+8% routes). Cutoff 1,000 was best at every interval |
| Free knobs at 120/1000 (exploration, sigma, speed factor, edge-duration factor, influence) | All within ±0.04 of the reference, about the noise. Exploration slightly hurt |
| 10 generated scenarios × 6 arms × 3 seeds (180 runs) | Passes on 3-seed means: 90/1000 9/10, 200/1000 8/10, 120/1000 7/10, 150/2000 5/10, 60/1000 0/10 (routes). The best interval varied by scenario (60, 90, 120 or 200), but the margins were near the noise |
| Cutoff grid at interval 90 | Cutoff 300 cost about +0.04 against 1,000 (about +0.09 in blocked or ≥850-car windows). 2,500 was +0.017 |

## Results

The run stopped after round 13 of 14 when Docker closed (1,482 transitions). Round 13 is the final model.

Held-out evaluation, 10 scenarios × seeds 2001–2003. Fixed 90/1000 was chosen on these same seeds, so its row is optimistic.

| Arm | Scenarios passed | Runs with lower median | Mean median | Mean routes |
|---|---|---|---|---|
| Baseline | — | — | 2.140 | 37.7k |
| Fixed 90/1000 | 9/10 | 21/30 | 2.108 | 32.3k |
| SAC round 6 | 8/10 | 19/30 | 2.120 | 33.3k |
| SAC round 13 | 8/10 | 16/29 | 2.127 | 32.7k |

- **Behaviour:** it converged by round 6 to a near-constant interval of about 88 and a cutoff of about 2,380, at the top of its range.
  - The correlation between its knobs and the traffic inputs was 0.10 or less.
  - The correlation with its own current setting was −0.82.
- **Cutoff:** the high cutoff had no support in the grid (2,500 was +0.017 worse than 1,000).
- **Training rounds:** the returns swung with which scenarios were drawn (±0.5 per decision), not with the policy.
- **Routes:** 12–13% below the baseline in every scenario.
- **Stall:** one run timed out ("no simulation progress for 180 seconds").

**Verdict:** a constant policy, no better than fixed 90/1000. The cutoff drifting to the edge on noise motivated 13.
