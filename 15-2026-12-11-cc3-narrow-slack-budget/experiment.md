# 15 · CC3 range 80–120 with 25% route-budget slack (`cc3-run-4`, aborted)

[Experiments log](../README.md) · Previous: [14](../14-2026-12-11-cc3-narrow-80-120/experiment.md) · Next: [16](../16-2026-12-11-cc3-band-80-100/experiment.md)

| | |
|---|---|
| Date | 11 Dec 2026 |
| Challenge | CC3 |
| Author | us |
| Parent | 14 |
| Status | Aborted after round 4 of 10 |
| Run | `cc3-dev/sac/experiments/aborted/cc3-run-4-narrow-slack-80-120/` |

## What changed

- **Route budget:** 0.00438 → 0.00548 routes per car-tick, about 25% above the baseline's rate. Inside 80–120 the hinge then never fires (route excess 0.0000).
- **Everything else:** as in 14.

## Why

To test whether the route hinge was what pushed SAC to the longest interval. If the drift continued without the penalty, the hinge was not the cause.

## Results

| Round | Return | Median | Routes | Interval choice |
|---|---|---|---|---|
| 1 (scripted) | −6.08 | 2.142 | 31.5k | — |
| 2 | −3.68 | 2.108 | 29.2k | mean 112; 57% at 115 or higher |
| 3 | −3.00 | 2.114 | 26.8k | mean 118; 95% at 115 or higher |
| 4 | +1.00 | 2.063 | 28.3k | — |

- **The drift was stronger without the hinge:** 95% at the edge by round 3, against 69% in 14. The hinge was not the cause.
- **Matched test:** runs 12–15 used the same scenarios and simulator seeds by episode index, so windows at the same scenario and decision time could be compared across runs that chose different intervals. Going from interval 90 to 200 changed the normalised median by only −0.003. The training reward cannot tell the intervals apart, so wherever SAC settles in a flat reward (its tanh policy saturates at an edge) is noise.
- **Held-out data disagreed:** there, interval 90 had the best pass rate, and the extra cost from 90 to 120 was invisible to the reward.

The run was stopped at round 4. The next run capped the range where any edge is safe (16).
