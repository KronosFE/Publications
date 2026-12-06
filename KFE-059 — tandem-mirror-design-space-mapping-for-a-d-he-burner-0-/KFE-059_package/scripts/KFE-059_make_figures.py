#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-059 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-059_fig1_netgain.{png,svg}  from  KFE-059_database.csv
  Figure 2  KFE-059_fig2_sobol.{png,svg}    from  KFE-059_sensitivity.csv
  Figure 3  KFE-059_fig3_dec.{png,svg}      from  KFE-059_dec_ladder.csv

Brand palette only: Kronos navy, gold/ochre, plasma-pink accent, a green for the
selected / good value. No gradients / glows / teal. Only dependency: matplotlib.

Run:  python3 KFE-059_make_figures.py
"""
import csv, os
from collections import defaultdict

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.normpath(os.path.join(HERE, "..", "data"))
FIG = os.path.normpath(os.path.join(HERE, "..", "figures"))

NAVY = "#12233f"
STEEL = "#1e3a6a"
GOLD = "#b8882e"
GREEN = "#2f7a44"
PLASMA = "#F24FAA"
PLASMA_INK = "#9b2f6e"
INK = "#1b2431"
MUTED = "#5a6472"
LINE = "#9aa6b6"

DENS_COLORS = ["#c2cfe0", "#8aa0c0", "#50708f", "#2f5176", "#12233f"]


def load(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _frame(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)


def fig1_netgain():
    rows = load("KFE-059_database.csv")
    series = defaultdict(list)
    design = None
    for r in rows:
        ne = float(r["n_e_1e20_m3"])
        series[ne].append((float(r["T_i_keV"]), float(r["Q_E"])))
        if r["design_point"] == "yes":
            design = (float(r["T_i_keV"]), float(r["Q_E"]))

    fig, ax = plt.subplots(figsize=(7.6, 4.3))
    # Q_E = 1 threshold band (below is net loss)
    ax.axhspan(0.95, 1.0, color="#fdeef7", zorder=0)
    ax.axhline(1.0, color=LINE, lw=1.2, ls="--", zorder=1)
    ax.text(80.2, 1.006, "Q_E = 1 net-gain threshold", fontsize=7.8, color=PLASMA_INK, va="bottom")
    for (ne, pts), col in zip(sorted(series.items()), DENS_COLORS):
        pts.sort()
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        ax.plot(xs, ys, "-o", color=col, lw=1.8, ms=4.2, zorder=3,
                label="n_e %.1f" % ne)
    if design:
        ax.plot([design[0]], [design[1]], marker="*", ms=17, color=GREEN,
                mec="#1c4a2b", mew=0.8, zorder=5)
        ax.annotate("design point Q_E 1.318", xy=design, xytext=(90.6, 1.265),
                    fontsize=8.0, color=GREEN, fontweight="bold")

    ax.set_xlim(79, 101)
    ax.set_ylim(0.95, 1.45)
    ax.set_xlabel("central-cell ion temperature T_i (keV)", fontsize=9.5, color=MUTED)
    ax.set_ylabel("engineering gain Q_E", fontsize=9.5, color=MUTED)
    ax.set_title("The net-gain database: all 25 of 25 samples clear Q_E > 1 (BU-L2-A2)",
                 fontsize=10.2, color=INK, fontweight="bold", loc="left", pad=10)
    leg = ax.legend(title="n_e (1e20 /m3)", fontsize=7.8, title_fontsize=8.0,
                    loc="lower left", frameon=False, ncol=5, columnspacing=1.0,
                    handletextpad=0.4)
    leg._legend_box.align = "left"
    _frame(ax)
    ax.text(0.99, 0.04, "ridge near T_i 85 keV; Q_E 1.107 to 1.414",
            transform=ax.transAxes, fontsize=7.4, color=MUTED, ha="right")
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-059_fig1_netgain.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-059_fig1_netgain.svg"))
    plt.close(fig)


def fig2_sobol():
    rows = load("KFE-059_sensitivity.csv")
    labels = ["%s\n(%s)" % (r["driver"], r["index_type"]) for r in rows]
    vals = [float(r["value"]) for r in rows]
    colors = [NAVY, STEEL]

    fig, ax = plt.subplots(figsize=(7.6, 3.1))
    y = list(range(len(vals)))[::-1]
    ax.barh(y, vals, color=colors, height=0.52, zorder=3)
    for yi, v in zip(y, vals):
        ax.text(v + 0.012, yi, "%.2f" % v, va="center", fontsize=9.2, color=INK, fontweight="bold")
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=8.4)
    ax.set_xlim(0, 1.0)
    ax.set_xlabel("Sobol sensitivity index", fontsize=9.5, color=MUTED)
    ax.set_title("What drives the gate: the plug density ratio leads (Saltelli-Sobol, HX-05)",
                 fontsize=10.2, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-059_fig2_sobol.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-059_fig2_sobol.svg"))
    plt.close(fig)


def fig3_dec():
    rows = load("KFE-059_dec_ladder.csv")
    names = [r["label"] for r in rows]
    vals = [float(r["eta_DEC"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.6, 3.5))
    y = list(range(len(vals)))[::-1]
    colors = []
    for r, v in zip(rows, vals):
        if r["kind"] == "design":
            colors.append(GREEN)
        elif r["kind"] == "anchor":
            colors.append(GOLD)
        else:
            colors.append(STEEL)
    ax.barh(y, vals, color=colors, height=0.56, zorder=3)
    for yi, v in zip(y, vals):
        ax.text(v + 0.008, yi, "%.2f" % v, va="center", fontsize=8.8, color=INK, fontweight="bold")
    # net-gain break-even eta >= 0.52
    ax.axvline(0.52, color=PLASMA, lw=1.6, ls="--", zorder=4)
    ax.text(0.525, max(y) + 0.1, "net-gain break-even 0.52", fontsize=7.8, color=PLASMA_INK, va="center")

    ax.set_yticks(y)
    ax.set_yticklabels(names, fontsize=8.4)
    ax.set_xlim(0.0, 0.95)
    ax.set_xlabel("direct-energy-conversion efficiency eta_DEC", fontsize=9.5, color=MUTED)
    ax.set_title("The DEC efficiency ladder and the net-gain crossover (BU-L1-A10, BU-SX-01)",
                 fontsize=10.2, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-059_fig3_dec.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-059_fig3_dec.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_netgain()
    fig2_sobol()
    fig3_dec()
    print("KFE-059 figures regenerated into ../figures/ (png + svg).")
