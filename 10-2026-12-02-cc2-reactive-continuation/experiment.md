# 10 · Twelve-hour continuation of the reactive SAC

[Experiments log](../README.md) · Previous: [09](../09-2026-12-02-cc2-reactive-540/experiment.md) · Next: [11](../11-2026-12-03-cc2-sac360-2000-5/experiment.md)

| | |
|---|---|
| Date | 2–3 Dec 2026 |
| Challenge | CC2 |
| Author | us |
| Parent | 09 (restored SAC-540 with replay, critics, entropy, optimisers and RNG state) |
| Status | Completed; no challenger selected |
| Run | `sac/experiments/cc2-reactive-continuation/` (`run/screening.json`, `run/selection.json`) |
| Evaluation | screening seeds 1801–1802 against SAC-360 |

## What changed

- **Data:** training continued from 540 to 3,870 windows (seeds from 1931), with stages at 900, 1,440, 2,160, 2,880, 3,456 and 3,960. The last stage stopped at 3,870 when the time budget ran out.
- **Everything else unchanged:** reward, state, action bounds, timing and optimiser settings came from 09.
- **Selection rule:** a stage could replace SAC-360 only if it improved the mean paired overhead on the screening seeds, and then won at least 2 of 3 fresh seeds (8101–8103).

## Why

To test whether the 540-window run was simply too short, and whether a longer run would find a better policy than the SAC-360 checkpoint.

## Results

Mean paired change in published overhead against SAC-360 on seeds 1801–1802 (positive is worse):

| Windows | 900 | 1,440 | 2,160 | 2,880 | 3,456 | 3,870 |
|---|---|---|---|---|---|---|
| vs SAC-360 | +7.3% | +4.0% | +2.1% | +5.4% | +0.5% | +2.8% |

- No milestone beat SAC-360, so no confirmation ran and SAC-360 was kept.
- **Reward signal:** the actions explained 1.2% of reward variance (p = 0.35).
- **The actor stopped exploring:** its action spread fell to sd 0.16, against about 0.5 earlier. The extra windows kept confirming the same constant.

## Plots

![Change in mean overhead against SAC-360 for each continuation milestone (900–3,870 windows) on seeds 1801–1802. The paired average never drops below zero.](10-continuation-screen.png)

*Change in mean overhead against SAC-360 for each continuation milestone (900–3,870 windows) on seeds 1801–1802. The paired average never drops below zero.* Source: `sac/experiments/cc2-reactive-continuation/run/continuation-screen.png`.
