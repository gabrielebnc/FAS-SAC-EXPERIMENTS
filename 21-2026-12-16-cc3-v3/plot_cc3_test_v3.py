"""Latest CC3 model (polished V3, cc3-final) vs the course baseline on cc3-test.

Data: 5 paired seeds (5001-5005).
  V3:       cc3-dev/sac/experiments/release-v3-e2e/cc3-test/release-v3/seed-*/
  baseline: cc3-dev/sac/experiments/fast-eval/cc3-test/baseline/seed-*/
"""
import json
import statistics as st
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

EXP = Path("/Users/gbianchi/uni/adapsw/cc3-dev/sac/experiments")
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent
SEEDS = range(5001, 5006)
ARMS = {
    "V3 (cc3-final)": EXP / "release-v3-e2e/cc3-test/release-v3",
    "Course baseline": EXP / "fast-eval/cc3-test/baseline",
}
COLOR = {"V3 (cc3-final)": "#257de0", "Course baseline": "#f47230"}  # palette slots 1, 2
TEXT, TEXT2, GRID, SHADE, SURFACE = "#191919", "#666666", "#e6e6e6", "#efefef", "#ffffff"
TICKS, WINDOW, STEP = 10_000, 500, 100

plt.rcParams.update({
    "font.size": 11, "axes.edgecolor": "#bdbdbd", "axes.labelcolor": TEXT2,
    "xtick.color": TEXT2, "ytick.color": TEXT2, "axes.titlecolor": TEXT,
    "axes.titlesize": 12, "axes.titleweight": "bold", "figure.facecolor": SURFACE,
    "axes.facecolor": SURFACE, "savefig.facecolor": SURFACE,
})


def load(run):
    trips = [json.loads(l) for l in open(run / "trips.jsonl")]
    routes = [json.loads(l) for l in open(run / "routes.jsonl")]
    configs = json.load(open(run / "result.json"))["configs"]
    return trips, routes, configs


def window_medians(trips):
    out = []
    for start in range(0, TICKS, WINDOW):
        vals = [t["overhead"] for t in trips if start <= t["tick"] < start + WINDOW]
        out.append(st.median(vals) if vals else None)
    return out


def running_median(trips):
    trips = sorted(trips, key=lambda t: t["tick"])
    out, vals, i = [], [], 0
    for tick in range(STEP, TICKS + 1, STEP):
        while i < len(trips) and trips[i]["tick"] <= tick:
            vals.append(trips[i]["overhead"])
            i += 1
        out.append(st.median(vals) if tick >= 1000 else None)
    return out


def cumulative_routes(routes):
    by_step = {r["step"]: r["routes"] for r in routes}
    out, last = [], 0
    for tick in range(STEP, TICKS + 1, STEP):
        last = max([v for s, v in by_step.items() if tick - STEP < s <= tick] or [last])
        out.append(last)
    return out


def interval_in_force(configs):
    changes = sorted((c["step"], c["configuration"]["re_route_every_ticks"]) for c in configs)
    out = []
    for tick in range(STEP, TICKS + 1, STEP):
        current = [v for s, v in changes if s <= tick]
        out.append(current[-1] if current else None)
    return out


def mean_series(series):
    out = []
    for values in zip(*series):
        present = [v for v in values if v is not None]
        out.append(sum(present) / len(present) if len(present) == len(values) else None)
    return out


data = {}
for arm, root in ARMS.items():
    runs = [load(root / f"seed-{s}") for s in SEEDS]
    data[arm] = dict(
        window=mean_series([window_medians(t) for t, _, _ in runs]),
        running=mean_series([running_median(t) for t, _, _ in runs]),
        routes=mean_series([cumulative_routes(r) for _, r, _ in runs]),
        interval=mean_series([interval_in_force(c) for _, _, c in runs]),
        final_median=[st.median(t["overhead"] for t in trips) for trips, _, _ in runs],
        final_routes=[r[-1]["routes"] for _, r, _ in runs],
    )

grid_ticks = list(range(STEP, TICKS + 1, STEP))
window_mid = [s + WINDOW / 2 for s in range(0, TICKS, WINDOW)]
CLOSURES = [(2500, 5500, "Road closure A"), (6000, 8000, "Road closure B")]
CAR_CHANGES = [(2000, "750 → 900 cars"), (8000, "900 → 750 cars")]


def scenario_background(ax, labels=False):
    for a, b, name in CLOSURES:
        ax.axvspan(a, b, color=SHADE, zorder=0, lw=0)
        if labels:
            ax.text((a + b) / 2, 1.02, name, transform=ax.get_xaxis_transform(),
                    ha="center", va="bottom", color=TEXT2, fontsize=10)
    for (x, name), align in zip(CAR_CHANGES, ("right", "left")):
        ax.axvline(x, color="#9c9c9c", lw=1, ls=(0, (4, 3)), zorder=1)
        if labels:
            ax.text(x + (-60 if align == "right" else 60), 1.02, name,
                    transform=ax.get_xaxis_transform(), ha=align, va="bottom",
                    color=TEXT2, fontsize=10)


def style(ax, title, ylabel):
    ax.set_title(title, loc="left", pad=22 if "per 500" in title else 8)
    ax.set_ylabel(ylabel)
    ax.grid(axis="y", color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.set_xlim(0, TICKS)


def end_label(ax, x, y, text, dy=0):
    ax.annotate(text, (x, y), xytext=(6, dy), textcoords="offset points", va="center",
                color=TEXT, fontsize=10.5)


# ---------------------------------------------------------------- timeline figure
fig, axes = plt.subplots(4, 1, figsize=(11, 13.8), sharex=True,
                         gridspec_kw=dict(height_ratios=[1.15, 1, 1, 0.8], hspace=0.32))
ax_w, ax_r, ax_routes, ax_i = axes
for ax in axes:
    scenario_background(ax, labels=ax is ax_w)

for arm in ARMS:
    c = COLOR[arm]
    ax_w.plot(window_mid, data[arm]["window"], color=c, lw=1.8, marker="o", ms=4.5,
              markeredgecolor=SURFACE, markeredgewidth=1)
    ax_r.plot(grid_ticks, data[arm]["running"], color=c, lw=1.8)
    ax_routes.plot(grid_ticks, [v / 1000 for v in data[arm]["routes"]], color=c, lw=1.8)
    ax_i.plot(grid_ticks, data[arm]["interval"], color=c, lw=1.8, drawstyle="steps-post")

style(ax_w, "Median trip overhead per 500-tick window", "Trip overhead (lower is better)")
style(ax_r, "Running median of all completed trips (the graded measure at tick 10,000)",
      "Trip overhead (lower is better)")
style(ax_routes, "Routes computed by the router (cumulative)", "Routes (thousands)")
style(ax_i, "Rerouting interval in force", "Ticks between reroutes")
ax_i.set_xlabel("Simulation tick")
ax_i.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{int(v):,}"))

# end labels: final graded values
v3, base = "V3 (cc3-final)", "Course baseline"
m_v3, m_b = st.mean(data[v3]["final_median"]), st.mean(data[base]["final_median"])
r_v3, r_b = st.mean(data[v3]["final_routes"]), st.mean(data[base]["final_routes"])
end_label(ax_r, TICKS, data[v3]["running"][-1], f"V3 {m_v3:.3f}", dy=7)
end_label(ax_r, TICKS, data[base]["running"][-1], f"Baseline {m_b:.3f}", dy=-7)
end_label(ax_routes, TICKS, r_v3 / 1000, f"V3 {r_v3/1000:.1f}k ({100*(r_v3/r_b-1):+.0f}%)")
end_label(ax_routes, TICKS, r_b / 1000, f"Baseline {r_b/1000:.1f}k")
for ax in axes:
    ax.set_xlim(0, TICKS)
fig.subplots_adjust(right=0.82, top=0.855, left=0.09, bottom=0.05)

handles = [Line2D([], [], color=COLOR[a], lw=2.2, label=a) for a in ARMS]
fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.085, 0.935), ncol=2,
           frameon=False, fontsize=11, labelcolor=TEXT)
fig.suptitle("Latest model (V3, cc3-final) vs the course baseline on cc3-test",
             x=0.09, y=0.99, ha="left", fontsize=15, fontweight="bold", color=TEXT)
fig.text(0.09, 0.968,
         "Mean of 5 paired seeds (5001–5005). Shaded: road closures; dashed: car-count changes.\n"
         "Per-window noise is large (run noise alone: SD ≈ 0.08 for a gap between 5-seed means), "
         "so most gaps in the top panel are within noise.",
         color=TEXT2, fontsize=10.5, va="top", linespacing=1.5)
fig.savefig(OUT / "21-cc3-test-v3-vs-baseline-timeline.png", dpi=110)
plt.close(fig)

# ---------------------------------------------------------------- per-seed figure
fig, (ax_m, ax_ro) = plt.subplots(1, 2, figsize=(11, 4.8), sharey=True,
                                  gridspec_kw=dict(wspace=0.08))
rows = [str(s) for s in SEEDS] + ["Mean"]
ypos = list(range(len(rows)))[::-1]
for ax, key, scale, fmt in ((ax_m, "final_median", 1, "{:.3f}"),
                            (ax_ro, "final_routes", 1000, "{:.1f}k")):
    for i, y in enumerate(ypos):
        vals = {}
        for arm in ARMS:
            series = data[arm][key]
            vals[arm] = (st.mean(series) if rows[i] == "Mean" else series[i]) / scale
        lo, hi = min(vals.values()), max(vals.values())
        ax.plot([lo, hi], [y, y], color="#c8c8c8", lw=2, zorder=1)
        for arm, v in vals.items():
            ax.scatter(v, y, s=70, color=COLOR[arm], edgecolor=SURFACE, linewidth=2, zorder=3)
    ax.grid(axis="x", color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.tick_params(axis="y", length=0)
ax_m.set_yticks(ypos, rows)
ax_m.axhline(0.5, color="#bdbdbd", lw=0.8)
ax_ro.axhline(0.5, color="#bdbdbd", lw=0.8)
ax_m.set_title("Whole-run median trip overhead (lower is better)", loc="left")
ax_ro.set_title("Routes computed per run (thousands)", loc="left")
ax_m.set_ylabel("Seed")
wins = sum(a < b for a, b in zip(data[v3]["final_median"], data[base]["final_median"]))
fig.legend(handles=[Line2D([], [], marker="o", ls="", ms=9, color=COLOR[a], label=a)
                    for a in ARMS],
           loc="upper left", bbox_to_anchor=(0.07, 0.9), ncol=2, frameon=False,
           labelcolor=TEXT)
fig.suptitle("cc3-test, per seed: V3 vs the course baseline", x=0.07, y=0.98, ha="left",
             fontsize=14, fontweight="bold", color=TEXT)
fig.text(0.07, 0.03,
         f"Median: V3 {m_v3:.4f} vs baseline {m_b:.4f} ({m_v3-m_b:+.4f}); lower on {wins} of 5 seeds. "
         f"Routes: {r_v3:,.0f} vs {r_b:,.0f} ({100*(r_v3/r_b-1):+.1f}%).",
         color=TEXT2, fontsize=10.5)
fig.subplots_adjust(top=0.78, bottom=0.17, left=0.07, right=0.98)
fig.savefig(OUT / "21-cc3-test-v3-vs-baseline-per-seed.png", dpi=110)
print("median", m_v3, m_b, "routes", r_v3, r_b, "wins", wins)
