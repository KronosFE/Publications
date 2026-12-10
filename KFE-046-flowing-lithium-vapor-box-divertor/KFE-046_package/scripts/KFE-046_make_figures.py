#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-046 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-046_fig1_retention.{png,svg}  from  KFE-046_retention.csv
  Figure 2  KFE-046_fig2_ladder.{png,svg}     from  KFE-046_ladder.csv
  Figure 3  KFE-046_fig3_inventory.{png,svg}  from  KFE-046_inventory.csv

Brand palette only: Kronos navy, gold, plasma-pink accent, a green for the
selected / good value. No gradients / glows / teal. Only dependency: matplotlib.

Run:  python3 KFE-046_make_figures.py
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


def fig1_retention():
    rows = load("KFE-046_retention.csv")
    names = [r["candidate"] for r in rows]
    vals = [float(r["rel_tritium_loss"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.4, 3.9))
    y = list(range(len(vals)))[::-1]
    colors = [GOLD if v == 1 else STEEL for v in vals]
    # plot bars from 1 (baseline) on a log x-axis; the baseline shows as a small marker
    widths = [max(v, 1) for v in vals]
    ax.barh(y, widths, color=colors, height=0.62, zorder=3, log=True)
    for yi, v, nm in zip(y, vals, names):
        tag = "%d x" % v if v > 1 else "1 x (selected)"
        ax.text(v * 1.4 if v > 1 else 1.4, yi, "{:,}x".format(int(v)) if v > 1 else "1x (selected)",
                va="center", fontsize=8.4, color=(STEEL if v > 1 else GREEN), fontweight="bold")

    ax.set_yticks(y)
    ax.set_yticklabels(names, fontsize=9)
    ax.set_xscale("log")
    ax.set_xlim(1, 2e7)
    ax.set_xlabel("relative steady tritium loss (x pure lithium)", fontsize=9.5, color=MUTED)
    ax.set_title("Lithium is optimal for the fuel cycle by orders of magnitude (BR-L2-A25)",
                 fontsize=10.2, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    ax.text(0.40, 0.90, "FESTIM/TMAP permeation-retention at 673 K;\nthree to six orders of magnitude.",
            transform=ax.transAxes, fontsize=7.8, color=MUTED, va="top")
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-046_fig1_retention.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-046_fig1_retention.svg"))
    plt.close(fig)


def fig2_ladder():
    rows = load("KFE-046_ladder.csv")
    stages = [r["stage"] for r in rows]
    vals = [float(r["peak_heat_flux_MWm2"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.4, 4.0))
    x = list(range(len(vals)))
    colors = [GREEN if v < 1 else STEEL for v in vals]
    ax.bar(x, vals, width=0.6, color=colors, zorder=3, log=True)
    for xi, v in zip(x, vals):
        lab = ("< 10" if abs(v - 10) < 1e-9 else ("~%.2f" % v if v < 1 else "~%d" % int(v)))
        ax.text(xi, v * 1.3, lab, ha="center", va="bottom", fontsize=8.6,
                color=(GREEN if v < 1 else STEEL), fontweight="bold")

    # ~10 MW/m2 steady PFC limit
    ax.axhline(10, color=LINE, lw=1.4, ls="--", zorder=2)
    ax.text(len(vals) - 0.5, 11.5, "~10 MW/m$^2$ steady PFC limit", ha="right", fontsize=7.8, color=MUTED)
    # film handled band 2.8 to 6.7
    ax.axhspan(2.8, 6.7, color="#eaf3ec", zorder=1)
    ax.text(0.02, 3.0, "film handles 2.8 to 6.7 MW/m$^2$ (u = 2 to 10 m/s)",
            transform=ax.get_yaxis_transform(), fontsize=7.6, color=GREEN)

    ax.set_xticks(x)
    ax.set_xticklabels(["conventional\nattached", "Super-X\nattached", "+ detachment\n(f_rad ~0.94)",
                        "flowing-Li\nvapor box"], fontsize=8.2)
    ax.set_ylim(0.05, 3000)
    ax.set_ylabel("peak target heat flux (MW m$^{-2}$, log)", fontsize=9.5, color=MUTED)
    ax.set_title("The exhaust ladder to the liquid surface (HX-14, HX-15, BR-SX-09)",
                 fontsize=10.2, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-046_fig2_ladder.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-046_fig2_ladder.svg"))
    plt.close(fig)


def fig3_inventory():
    rows = load("KFE-046_inventory.csv")
    labels = [r["label"] for r in rows]
    vals = [float(r["value_grams"]) for r in rows]
    contained = [r["contained"] == "yes" for r in rows]

    fig, ax = plt.subplots(figsize=(7.2, 4.0))
    x = list(range(len(vals)))
    colors = []
    for v, c in zip(vals, contained):
        if not c:
            colors.append(PLASMA)       # tin, uncontained
        elif v < 0.1:
            colors.append(GREEN)        # in-loop, small and good
        else:
            colors.append(STEEL)        # static Li trap
    ax.bar(x, vals, width=0.58, color=colors, zorder=3, log=True)
    for xi, v, c in zip(x, vals, contained):
        if v >= 1000:
            lab = "~1.3 kg"
        elif v < 0.1 and c:
            lab = "~mg-scale"
        else:
            lab = "~%.2g g" % v
        ax.text(xi, v * 1.4, lab, ha="center", va="bottom", fontsize=8.6,
                color=(PLASMA_INK if not c else (GREEN if v < 0.1 else STEEL)), fontweight="bold")

    ax.set_xticks(x)
    ax.set_xticklabels(["static Li trap\n(37x operating)", "Li, in-loop\nextraction", "Sn surface\n(permeates)"],
                       fontsize=8.2)
    ax.set_ylim(1e-4, 1e4)
    ax.set_ylabel("tritium inventory (grams, log scale)", fontsize=9.5, color=MUTED)
    ax.set_title("The tritium inventory decision (BR-SX-09, BR-L2-A25)",
                 fontsize=10.2, color=INK, fontweight="bold", loc="left", pad=12)
    _frame(ax)
    ax.annotate("in-loop extraction", xy=(1, vals[1] * 2), xytext=(0.2, 40),
                fontsize=7.8, color=GOLD,
                arrowprops=dict(arrowstyle="->", color=GOLD, lw=1.4))
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-046_fig3_inventory.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-046_fig3_inventory.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_retention()
    fig2_ladder()
    fig3_inventory()
    print("KFE-046 figures regenerated into ../figures/ (png + svg).")
