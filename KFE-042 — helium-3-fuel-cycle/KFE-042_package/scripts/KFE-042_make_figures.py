#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-042 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-042_fig1_closure_ladder.{png,svg}   from  KFE-042_closure.csv
  Figure 2  KFE-042_fig2_supply_demand_gap.{png,svg} from  KFE-042_supply_demand.csv
  Figure 3  KFE-042_fig3_decay_transient.{png,svg}   from  KFE-042_decay.csv

Brand palette only: Kronos navy, gold, plasma-pink accent. No gradients / glows / teal.
Only dependency: matplotlib. Labels use plain ASCII (no TeX math) by design.

Run:  python3 KFE-042_make_figures.py
"""
import csv, math, os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.normpath(os.path.join(HERE, "..", "data"))
FIG = os.path.normpath(os.path.join(HERE, "..", "figures"))

NAVY = "#12233f"
STEEL = "#1e3a6a"
GOLD = "#b8882e"
PLASMA = "#F24FAA"
PLASMA_INK = "#9b2f6e"
INK = "#1b2431"
MUTED = "#5a6472"
LINE = "#9aa6b6"

LAM = 0.0563          # tritium decay constant, per year (ln2 / 12.32 yr)
NET_DEMAND = 170.2    # one burner net makeup demand, kg-He3 per full-power year


def load(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _frame(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)


def fig1_closure_ladder():
    rows = load("KFE-042_closure.csv")
    tbr = [r["TBR"] for r in rows]
    nbb = [int(r["breeders_per_burner"]) for r in rows]
    supply = [float(r["supply_kg_yr"]) for r in rows]
    x = list(range(len(rows)))

    fig, ax = plt.subplots(figsize=(7.2, 4.0))
    bars = ax.bar(x, nbb, width=0.60, color=STEEL, zorder=3)
    for xi, n, s in zip(x, nbb, supply):
        ax.text(xi, n + 4, "%d breeders : 1 burner" % n, ha="center", va="bottom",
                fontsize=9.0, color=STEEL, fontweight="bold")
        ax.text(xi, n / 2.0, "supply\n%.2f kg/yr" % s, ha="center", va="center",
                fontsize=8.4, color="#ffffff", fontweight="bold")
    ax.set_xticks(x)
    ax.set_xticklabels(["TBR %s" % t for t in tbr], fontsize=9.2)
    ax.set_ylim(0, 232)
    ax.set_ylabel("breeder units required per burner", fontsize=9.5, color=MUTED)
    ax.set_xlabel("net tritium-breeding ratio (lever)", fontsize=9.5, color=MUTED)
    ax.set_title("The closure ladder: the loop does not close indigenously (BR-OUT-4)",
                 fontsize=10.3, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-042_fig1_closure_ladder.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-042_fig1_closure_ladder.svg"))
    plt.close(fig)


def _mid(spec):
    spec = str(spec).strip()
    if " to " in spec:
        a, b = (float(x) for x in spec.split(" to "))
        return math.sqrt(a * b)
    return float(spec)


def fig2_supply_demand_gap():
    rows = load("KFE-042_supply_demand.csv")
    srcs = [r for r in rows if r["kind"] == "source"]
    labels = ["breeder in-vessel\nco-product\n(~0.15 kg/yr)",
              "decay supply\nTBR 1.186\n(0.89 kg/yr)",
              "decay supply\nTBR 1.80\n(3.82 kg/yr)",
              "entire US national\nannual supply\n(~1.5 kg/yr)"]
    vals = [float(r["value_kg_yr"]) for r in srcs]
    x = list(range(len(vals)))

    fig, ax = plt.subplots(figsize=(7.4, 4.1))
    ax.bar(x, vals, width=0.58, color=PLASMA, zorder=3, log=True)
    for xi, v in zip(x, vals):
        ax.text(xi, v * 1.25, "%.2f" % v if v < 10 else "%.1f" % v, ha="center", va="bottom",
                fontsize=8.6, color=PLASMA_INK, fontweight="bold")
    ax.axhline(NET_DEMAND, color=STEEL, lw=2.4, ls="--", zorder=4)
    ax.text(len(vals) - 0.5, NET_DEMAND * 1.15, "one burner net demand: 170.2 kg/fpy",
            ha="right", va="bottom", fontsize=9.0, color=STEEL, fontweight="bold")
    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=7.8)
    ax.set_ylim(0.05, 500)
    ax.set_ylabel("helium-3 (kg per year, log scale)", fontsize=9.5, color=MUTED)
    ax.set_title("Every indigenous source sits two to three orders below one burner (BR-OUT-4)",
                 fontsize=9.8, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-042_fig2_supply_demand_gap.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-042_fig2_supply_demand_gap.svg"))
    plt.close(fig)


def fig3_decay_transient():
    rows = load("KFE-042_decay.csv")
    marks = [(float(r["fraction"]), float(r["time_yr"])) for r in rows]
    ts = [i * 0.5 for i in range(0, 201)]            # 0 to 100 yr
    ys = [1.0 - math.exp(-LAM * t) for t in ts]

    fig, ax = plt.subplots(figsize=(7.2, 4.0))
    ax.plot(ts, ys, "-", color=PLASMA, lw=2.6, zorder=3)
    for f, t in marks:
        ax.plot([t], [f], "o", ms=8, color=GOLD, zorder=5)
        ax.vlines(t, 0, f, color=GOLD, lw=1.0, ls=":", zorder=2)
        ax.annotate("%d%% at %.1f yr" % (round(f * 100), t), (t, f),
                    textcoords="offset points", xytext=(8, -2), fontsize=8.4, color="#8a6a1e")
    ax.set_xlim(0, 104)
    ax.set_ylim(0, 1.06)
    ax.set_xlabel("years of banking surplus tritium", fontsize=9.5, color=MUTED)
    ax.set_ylabel("decay output / equilibrium rate", fontsize=9.5, color=MUTED)
    ax.set_title("Why decay is slow: the 12.32 yr half-life sets the charging time (BR-OUT-4)",
                 fontsize=10.0, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    ax.text(0.30, 0.30,
            "a four-decade t90 is longer than the plant's own horizon;\n"
            "equilibrium also demands a standing tritium bank of\n"
            "15.8 to 67.9 kg per unit, held purely as a decay stock",
            transform=ax.transAxes, fontsize=8.0, color=MUTED)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-042_fig3_decay_transient.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-042_fig3_decay_transient.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_closure_ladder()
    fig2_supply_demand_gap()
    fig3_decay_transient()
    print("KFE-042 figures regenerated into ../figures/ (png + svg).")
