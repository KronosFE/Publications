#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-060 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-060_fig1_recoverable.{png,svg}  from  KFE-060_recoverable.csv
  Figure 2  KFE-060_fig2_rf_ledger.{png,svg}    from  KFE-060_rf_ledger.csv
  Figure 3  KFE-060_fig3_mms.{png,svg}          from  KFE-060_mms.csv

Brand palette only: Kronos navy, gold/ochre, plasma-pink accent, a green for the
recovered / good value. No gradients / glows / teal. Only dependency: matplotlib.

Run:  python3 KFE-060_make_figures.py
"""
import csv, os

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


def load(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _frame(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)


def fig1_recoverable():
    rows = load("KFE-060_recoverable.csv")
    names = [r["label"] for r in rows]
    vals = [float(r["fraction_percent"]) for r in rows]
    colmap = {"baseline": GOLD, "reference": STEEL, "channeled": GREEN}
    colors = [colmap.get(r["kind"], STEEL) for r in rows]

    fig, ax = plt.subplots(figsize=(7.6, 3.2))
    y = list(range(len(vals)))[::-1]
    ax.barh(y, vals, color=colors, height=0.56, zorder=3)
    for yi, v in zip(y, vals):
        ax.text(v + 1.2, yi, "%.3g%%" % v, va="center", fontsize=9.2, color=INK, fontweight="bold")
    ax.set_yticks(y)
    ax.set_yticklabels(names, fontsize=8.6)
    ax.set_xlim(0, 100)
    ax.set_xlabel("recoverable charged fraction F_rec (percent)", fontsize=9.5, color=MUTED)
    ax.set_title("The bounded lever: 8 percent to about 80 percent (BU-L2-A8)",
                 fontsize=9.8, color=INK, fontweight="bold", loc="left", pad=10)
    ax.annotate("", xy=(80, y[2] + 0.42), xytext=(8, y[0] - 0.42),
                arrowprops=dict(arrowstyle="->", color=PLASMA_INK, lw=1.4,
                                connectionstyle="arc3,rad=-0.25"))
    ax.text(44, y[1] + 0.02, "factor-of-ten lever", fontsize=7.8, color=PLASMA_INK,
            ha="center", style="italic")
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-060_fig1_recoverable.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-060_fig1_recoverable.svg"))
    plt.close(fig)


def fig2_rf_ledger():
    rows = load("KFE-060_rf_ledger.csv")
    names = [r["label"] for r in rows]
    vals = [float(r["value_MW"]) for r in rows]
    lows = [float(r["range_low_MW"]) for r in rows]
    highs = [float(r["range_high_MW"]) for r in rows]
    colmap = {"precluded": PLASMA, "cost": STEEL, "recovery": GREEN}
    colors = [colmap.get(r["kind"], STEEL) for r in rows]

    fig, ax = plt.subplots(figsize=(7.6, 3.5))
    y = list(range(len(vals)))[::-1]
    ax.barh(y, vals, color=colors, height=0.56, zorder=3, left=0.0)
    ax.set_xscale("log")
    for yi, r, v, lo, hi in zip(y, rows, vals, lows, highs):
        if hi > lo:
            ax.plot([lo, hi], [yi, yi], color=INK, lw=1.3, zorder=5)
            ax.plot([lo, hi], [yi, yi], "|", color=INK, ms=7, zorder=5)
            lbl = "%g to %g MW" % (lo, hi)
        else:
            lbl = "%g MW" % v
        ax.text(hi * 1.15, yi, lbl, va="center", fontsize=8.6, color=INK, fontweight="bold")
    ax.set_yticks(y)
    ax.set_yticklabels(names, fontsize=8.4)
    ax.set_xlim(8, 9000)
    ax.set_xlabel("RF / channeling power (MW, log scale)", fontsize=9.5, color=MUTED)
    ax.set_title("The RF power ledger: closes only under plug localisation (BU-L2-A8)",
                 fontsize=9.8, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-060_fig2_rf_ledger.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-060_fig2_rf_ledger.svg"))
    plt.close(fig)


def fig3_mms():
    rows = load("KFE-060_mms.csv")
    cells = [float(r["cells"]) for r in rows]
    errs = [float(r["L2_error"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.0, 4.0))
    ax.loglog(cells, errs, "-o", color=STEEL, lw=1.8, ms=5.0, zorder=4, label="measured L2 error")
    # second-order reference through the first point
    ref = [errs[0] * (cells[0] / c) ** 2 for c in cells]
    ax.loglog(cells, ref, "--", color=GOLD, lw=1.4, zorder=3, label="second-order reference (slope -2)")
    ax.plot([cells[-1]], [errs[-1]], marker="*", ms=16, color=GREEN, mec="#1c4a2b",
            mew=0.8, zorder=5)
    ax.annotate("observed order 1.98", xy=(cells[-1], errs[-1]),
                xytext=(cells[-1] * 0.16, errs[-1] * 2.4), fontsize=8.6, color=GREEN,
                fontweight="bold")
    ax.set_xlabel("number of velocity cells N", fontsize=9.5, color=MUTED)
    ax.set_ylabel("L2 error vs manufactured solution", fontsize=9.5, color=MUTED)
    ax.set_title("Verified second-order solver (observed order 1.98, KX-L1-A6)",
                 fontsize=9.8, color=INK, fontweight="bold", loc="left", pad=10)
    ax.legend(fontsize=8.0, frameon=False, loc="lower left")
    ax.grid(True, which="both", color="#e3e8f0", lw=0.7, zorder=0)
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-060_fig3_mms.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-060_fig3_mms.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_recoverable()
    fig2_rf_ledger()
    fig3_mms()
    print("KFE-060 figures regenerated into ../figures/ (png + svg).")
