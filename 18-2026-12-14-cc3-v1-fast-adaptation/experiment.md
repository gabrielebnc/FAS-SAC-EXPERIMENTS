# 18 · CC3 V1: fast adaptation every 100 ticks

[Experiments log](../README.md) · Previous: [17](../17-2026-12-12-cc3-band-sigma0/experiment.md) · Next: [19](../19-2026-12-14-cc3-v2-dual-action/experiment.md)

| | |
|---|---|
| Date | 14 Dec 2026 (commits `9111f7d`, `5ff549a`, `0936be2`) |
| Challenge | CC3 |
| Author | Benjamin-AA, branch `cc3-fast-adaptation` |
| Parent | 17 (branched from `cc3-dev` at `34c7103`) |
| Status | Superseded by V2. No model or evaluation was committed. The V1 strategy is kept as `UPISAS/strategies/cc3_strategy_v1.py` |
| Config | `sac/config/cc3_sac.json` at `9111f7d` |

## What changed

| Setting | 17 | V1 |
|---|---|---|
| Decision interval | 500 ticks | **100 ticks** (first decision at tick 200) |
| Observation | last 500-tick window vs the previous 3 windows | **last 200 ticks vs the preceding 600** |
| State | 5 inputs | **7:** overhead, overhead ratio, completion rate, completion-rate ratio, population, population change, interval |
| Interval range | 80–100 | **30–150** (log) |
| Cutoff | 1,000 fixed | 1,000 fixed |
| Reward | median hinge, penalty 3.0, budget 0.00548 | unchanged, applied to each 100-tick decision interval |
| Returns | γ 0.95, 3-step | **γ 0.99, 5-step** |
| Warm-up | 6 episodes, intervals 80–100 | 6 episodes, intervals 30, 60, 90, 120, 150 |
| Training scenarios | 15% `cc3-test`, random CC3-shaped | **No `cc3-test`.** Families: stable 10%, population-only 20%, blockage-only 20%, repeated blockages 20%, combined 30%; half on top-load roads |

The deployed strategy was rewritten for the faster loop, and `scenarios.py` gained the scenario families.

## Why

The commits give no rationale. The branch name suggests the aim was to react to changes faster than once every 500 ticks. The new scenario families match one of the suggestions discussed on 12 Dec: more diverse training scenarios.

## Results

No evaluation of V1 alone was committed. The one-seed comparison on `cc3-fast-adaptation` (`dual-eval-01`, seed 3007, run 14–15 Dec, see 19) includes an arm named `sac-original`. It is interval-only, keeps cutoff 1,000 and decides every 100 ticks, so it is probably V1. That identification is inferred, not documented.

| Scenario (seed 3007) | Baseline median / routes | `sac-original` median / routes |
|---|---|---|
| Population waves | 2.025 / 38.8k | 2.005 / 26.3k |
| Repeated overlapping blocks | 1.988 / 35.8k | 2.054 / 25.4k |
| Heavy load, long corridor | 2.347 / 48.1k | 2.464 / 27.8k |

- **Edge drift:** the arm held intervals of 145–148, at the top of its 30–150 range. This is the same edge drift as 13–16.
- **Overhead:** it lost the median in 2 of 3 scenarios, while using about 30–42% fewer routes.
- **Noise:** with one seed per scenario and per-run noise of about 0.05, none of these medians is conclusive.

Medians were computed from the raw trip files in `sac/dual-phase-analysis.zip` (commit `702c068`).
