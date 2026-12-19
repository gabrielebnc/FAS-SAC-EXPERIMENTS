# 14 · CC3 narrow interval range 80–120 (`cc3-run-3`, aborted)

[Experiments log](../README.md) · Previous: [13](../13-2026-12-11-cc3-one-knob-wide/experiment.md) · Next: [15](../15-2026-12-11-cc3-narrow-slack-budget/experiment.md)

| | |
|---|---|
| Date | 11 Dec 2026 |
| Challenge | CC3 |
| Author | us |
| Parent | 13 |
| Status | Aborted after round 3 of 10 |
| Run | `cc3-dev/sac/experiments/aborted/cc3-run-3-narrow-old-reward/` |

## What changed

- **Interval range:** 80–120 instead of 80–200, so the action [−1, 0, +1] maps to 80, 98 and 120.
- **Warm-up:** intervals 80, 90, 105 and 120.
- **Everything else:** as in 13, including cutoff 1,000 and the route budget of 0.00438.

## Why

13 collapsed onto the top of its range (200), the setting the grid showed costs overhead under stress. Any policy inside 80–120 stays near the fixed 90/1000 arm, and interval 80 still uses about 0.92× the baseline's routes.

## Results

| Round | Return | Median | Routes | Interval choice |
|---|---|---|---|---|
| 1 (scripted) | −6.99 | 2.132 | 31.5k | — |
| 2 | −6.91 | 2.127 | 28.7k | mean 116 |
| 3 | −4.96 | — | — | 69% of decisions at 118 or higher |

By round 3 the policy was again heading for the top edge. The suspected cause was the route hinge: with the budget at exactly the baseline's rate, short intervals sit close to the penalty. The run was stopped to test that hypothesis in 15. No held-out evaluation ran.
