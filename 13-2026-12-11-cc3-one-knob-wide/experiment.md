# 13 · CC3 one-knob SAC, interval 80–200 (`cc3-run-2`)

[Experiments log](../README.md) · Previous: [12](../12-2026-12-11-cc3-two-knob/experiment.md) · Next: [14](../14-2026-12-11-cc3-narrow-80-120/experiment.md)

| | |
|---|---|
| Date | 11 Dec 2026 |
| Challenge | CC3 |
| Author | us |
| Parent | 12 |
| Status | Completed; rejected |
| Run | `cc3-dev/sac/experiments/cc3-run-2/` |
| Model | `cc3-dev/sac/experiments/keep/cc3_one_knob_r14.json` |
| Evaluation | `cc3-dev/sac/experiments/cc3-eval-2/`: 10 scenarios × seeds 2001–2003 |

## What changed

- **Action:** the rerouting interval only, 80–200 (log). The cutoff is fixed at 1,000 (`cutoff_learned: false`).
- **State:** 5 inputs, the same as 12 without the current cutoff.
- **Warm-up:** intervals 80, 105, 140 and 200 at cutoff 1,000.
- **Kept from 12:** the reward, hyperparameters, scenario mix, simulator seeds and learner seed, so the training rounds pair one-to-one with 12's.

## Why

In 12 the cutoff drifted to the top of its range on noise, although the grids showed 1,000 was best. Fixing it at 1,000 removes that drift, and also removes the two knobs reacting to each other.

## Results

The run finished 14 rounds (1,596 transitions) with no failed episodes.

| Arm (seeds 2001–2003) | Scenarios passed | Runs with lower median | Mean median | Margin over baseline | Mean routes |
|---|---|---|---|---|---|
| Fixed 90/1000 | 9/10 | 21/30 | 2.108 | +0.032 | 32.3k |
| Fixed 200/1000 | 8/10 | 19/30 | 2.123 | +0.017 | 22.3k |
| SAC one-knob | 7/10 | 18/30 | 2.133 | +0.007 | 22.8k |
| Baseline | — | — | 2.140 | — | 37.7k |

- **Behaviour:** from round 5 it chose intervals of 194–197, with 86–96% of decisions at 190 or above. Stress and calm states got the same interval, so it was effectively a constant 200/1000.
- **Training reward was misleading:** on paired rounds it beat 12 on return in 7 of 9 rounds, with 25–30% fewer routes, but it was the weakest model on held-out overhead.
- **Why it drifted:** the route hinge only penalises going over the budget, so below it a longer interval costs nothing in reward. The interval's overhead cost under stress (about +0.04–0.05 at 200) was too small for the reward to see.

**Verdict:** the worst SAC on overhead. Every SAC so far had been no better than the best constant, and could only lose by drifting away from it. That led to narrowing the range (14).
