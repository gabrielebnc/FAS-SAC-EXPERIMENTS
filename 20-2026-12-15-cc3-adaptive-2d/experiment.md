# 20 · Adaptive 2-D SAC with departure-based reward (`adaptive-run-1/1b`)

[Experiments log](../README.md) · Previous: [19](../19-2026-12-14-cc3-v2-dual-action/experiment.md) · Next: [21](../21-2026-12-16-cc3-v3/experiment.md)

| | |
|---|---|
| Date | 15–16 Dec 2026 (training about 4.5 h; evaluation finished early 16 Dec) |
| Challenge | CC3 |
| Author | us (worktree `cc3-adaptive`, nothing committed) |
| Parent | 17 (code base); fresh weights and a redesigned reward |
| Status | Completed; rejected |
| Runs | `cc3-dev/sac/experiments/adaptive-run-1/` (rounds 1–30), `adaptive-run-1b/` (resumed from round 30 to 50) |
| Evaluation | `cc3-dev/sac/experiments/adaptive-eval/`: 4 scenarios × seeds 4001–4004 |

## What changed

| Setting | 17 | 20 |
|---|---|---|
| Decision interval | 500 ticks | **1,000 ticks** (9 per episode) |
| Actions | interval 80–100 | **interval 30–300 and cutoff 300–3,000** (log), σ 0 |
| State | 5 inputs | 6: window mean overhead, its jump vs the previous window, driving cars, change in cars, current interval, current cutoff |
| Reward attribution | trips *completed* in the window | trips that **departed** in the 1,000 ticks after the decision, computed after the episode |
| Reward | `10 · (1 − median/2.1 − 3·excess)` | median term `(2.1 − median)/0.1`, plus a **route price** `−0.3 × route ratio` and `−3` per unit above ratio 1 |
| Returns | γ 0.95, 3-step | γ 0.9, 2-step; batch 64 |
| Exploration | 6 scripted warm-up episodes | **60 episodes of uniform random actions** over the whole range, then the stochastic actor |
| Scenarios | 15% `cc3-test`, CC3-shaped | 20% `cc3-test`, 55% CC3-shaped (half on top-load roads), **25% extreme** (3–5 car changes between 350 and 1,500; 2–4 overlapping closures) |
| Budget | 48 episodes | 300 episodes (50 rounds × 6), 2,700 decisions |

## Why

On 15 Dec the user asked for two things. First, a reward that clearly rewards good performance and penalises bad. Second, a SAC trained on randomised and extreme scenarios that "actually learns" instead of applying one setting everywhere.

The evidence behind the redesign:
- **The old reward had no usable signal.** The action explained about 2% of reward variance, and the route hinge fired in 0 of 912 windows.
- **The phase and determinism grid** (15 Dec, `cc3-dev/sac/experiments/phase-grid/`) compared the baseline with 14 fixed configs (interval 25/45/90/200 × cutoff 300/1,000/3,000 and twins) on 3 scenarios × 2 seeds. It found three things:
  - CrowdNav does not reproduce a run on a fixed seed. Identical twins diverge from the first trip, so a reward paired against a cached reference run cannot remove noise.
  - Per window, the spread across 14 very different configs is barely larger than the twin noise:

    | Window | Twin noise | Spread across configs |
    |---|---|---|
    | 500 ticks | 0.164 | 0.171 |
    | 1,000 ticks | 0.112 | 0.130 |
    | 2,500 ticks | 0.086 | 0.090 |

    Re-measured on 17 Dec under a cleaner design (cc3-test only, configuration fixed at startup, 10 identical runs per configuration): twin SD 0.120 / 0.093 / 0.062 against 0.128 / 0.103 / 0.078 across configurations at 500 / 1,000 / 2,500 ticks. See `cc3-dev/sac/experiments/noise-test/REPORT.md`; that test replaces these numbers in the final report.

  - A weak but real config × phase effect appeared at the 2,000-tick scale when trips were grouped by *departure* (permutation p = 0.001). With completion grouping, which is what the old reward used, it was invisible.
- **Design choices that followed:** departure attribution, longer decisions, a wider action range, and a continuous route price to give the critic at least one strong signal.

## Results

- **Random warm-up (60 episodes):** the actions' average effects were detectable, strongly for routes and moderately for the cutoff. Letting the best action depend on the state predicted *worse* on held-out episodes than a single average action.
- **Behaviour:** the actor did adapt.
  - At round 30 its interval had a median of 122 (82–216 across the 5th–95th percentiles) and its cutoff was mostly about 2,840.
  - It lengthened both when overhead jumped (correlations +0.32 and +0.36) and shortened the interval with more cars (−0.19).
  - The final actor ranged over intervals 87–234 and cutoffs 495–2,849.

Paired evaluation on fresh seeds (median / routes, averaged per scenario over 4 seeds). "Fixed 130/2500" is the adaptive actor's average setting held constant.

| Scenario | Baseline | Shipped (17) | Fixed 130/2500 | Adaptive |
|---|---|---|---|---|
| `cc3-test` | 2.125 / 38.4k | **2.072** / 32.0k | 2.109 / 27.1k | 2.100 / 27.7k |
| gen-2 | 2.142 / 39.2k | **2.102** / 32.2k | 2.136 / 27.5k | 2.124 / 28.1k |
| top-3 | 2.053 / 36.0k | 2.059 / 31.0k | **2.047** / 26.6k | 2.060 / 26.8k |
| extreme | **2.656** / 49.4k | 2.668 / 38.2k | 2.693 / 31.7k | 2.722 / 33.6k |

- **Against its own average setting:** +0.005 ± 0.012. Varying the actions bought nothing.
- **Against the shipped model (17):** worse by +0.026 ± 0.019, and behind in every scenario except top-3.
- **Why it lost:** the route price paid for every saved route, but grading gives no credit beyond "fewer than the baseline". The actor used 70–75% of the baseline's routes, against about 83% for 17, and gave up median to do so.
- **Sample size:** 16 runs per arm give a standard error of about 0.015, so per-scenario passes are not reliable here.

**Verdict:** the first SAC that clearly adapts to the situation, but the adaptation does not help. 22 tested whether the route price was the whole problem.
