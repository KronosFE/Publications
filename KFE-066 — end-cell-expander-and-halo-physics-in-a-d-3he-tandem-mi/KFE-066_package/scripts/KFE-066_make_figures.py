#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-066 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-066_fig1_stabilizer.{png,svg}   from  KFE-066_stabilizer.csv
  Figure 2  KFE-066_fig2_mirrorratio.{png,svg}  from  KFE-066_mirrorratio.csv
  Figure 3  KFE-066_fig3_expander.{png,svg}     from  KFE-066_expander.csv

Brand palette only: Kronos navy, gold/ochre, plasma-pink accent, a green for the
retired / good value. No gradients / glows / teal. Only dependency: matplotlib.

Run:  python3 KFE-066_make_figures.py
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


def fig1_stabilizer():
    rows = load("KFE-066_stabilizer.csv")
    fs = [float(r["f_s"]) for r in rows]
    gam = [float(r["gamma_over_omega_ci"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.6, 3.9))
    ax.axvspan(0.30, 0.5, color="#eef3ec", zorder=0)
    ax.plot(fs, gam, "-o", color=STEEL, lw=2.0, ms=6, zorder=3)
    # mark the threshold point f_s 0.30 in plasma pink
    ax.plot([0.30], [0.011], marker="o", ms=9, color=PLASMA, mec=PLASMA_INK, mew=1.0, zorder=5)
    for x, y in zip(fs, gam):
        lbl = "suppressed" if y == 0.0 else "%.3f" % y
        ax.annotate(lbl, xy=(x, y), xytext=(x + 0.008, y + 0.0015),
                    fontsize=8.2, color=(GREEN if y == 0.0 else INK))
    ax.text(0.40, 0.0335, "stabilized (f_s >= 0.30)", ha="center", fontsize=8.6,
            color=GREEN, fontweight="bold")
    ax.text(0.20, 0.006, "saturated amplitude collapses 145x -> 3x",
            fontsize=8.0, color=MUTED)

    ax.set_xlim(-0.02, 0.5)
    ax.set_ylim(0, 0.042)
    ax.set_xlabel("stabilizer fraction  f_s = n_h / n", fontsize=9.5, color=MUTED)
    ax.set_ylabel("normalized growth rate  gamma / omega_ci", fontsize=9.5, color=MUTED)
    ax.set_title("The end-cell mode is quenched monotonically (AG-CX-03, WarpX 1-D hybrid)",
                 fontsize=10.2, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-066_fig1_stabilizer.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-066_fig1_stabilizer.svg"))
    plt.close(fig)


def fig2_mirrorratio():
    rows = load("KFE-066_mirrorratio.csv")
    rm = [float(r["R_mc"]) for r in rows]
    qe = [float(r["Q_E"]) for r in rows]
    knee = next(r for r in rows if r["is_knee"] == "yes")
    rk, qk = float(knee["R_mc"]), float(knee["Q_E"])

    fig, ax = plt.subplots(figsize=(7.6, 3.9))
    ax.plot(rm, qe, "-o", color=STEEL, lw=2.0, ms=6, zorder=3)
    ax.plot([rk], [qk], marker="*", ms=18, color=PLASMA, mec=PLASMA_INK, mew=1.0, zorder=5)
    ax.annotate("knee R_mc 4.61 · Q_E 1.318", xy=(rk, qk), xytext=(4.9, 1.24),
                fontsize=8.6, color=PLASMA_INK, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=PLASMA_INK, lw=1.2))
    # diamagnetic deepening arrow along the bottom
    ax.annotate("", xy=(4.61, 1.035), xytext=(3.09, 1.035),
                arrowprops=dict(arrowstyle="->", color=GOLD, lw=1.6))
    ax.text(3.1, 1.055, "diamagnetic deepening 3.09 -> 4.61 at beta_c 0.55",
            fontsize=8.0, color="#8a6a1e")
    ax.axhline(1.0, color=PLASMA_INK, lw=1.0, ls=(0, (4, 3)))
    ax.text(6.95, 1.01, "Q_E = 1 (engineering break-even)", ha="right",
            fontsize=7.8, color=PLASMA_INK)
    for x, y in zip(rm, qe):
        ax.annotate("%.2f" % y, xy=(x, y), xytext=(x, y + 0.03),
                    ha="center", fontsize=8.2, color=INK)

    ax.set_xlim(3.0, 7.0)
    ax.set_ylim(1.0, 1.62)
    ax.set_xlabel("effective mirror ratio  R_mc = R_vac / sqrt(1 - beta_c)", fontsize=9.5, color=MUTED)
    ax.set_ylabel("engineering gain  Q_E", fontsize=9.5, color=MUTED)
    ax.set_title("The gain saturates: the knee sits at R_mc 4.61 (AG-CX-06, AG-DR-03)",
                 fontsize=10.2, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-066_fig2_mirrorratio.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-066_fig2_mirrorratio.svg"))
    plt.close(fig)


def fig3_expander():
    rows = load("KFE-066_expander.csv")
    ks = [float(r["K"]) for r in rows]
    qs = [float(r["q_end_MWm2"]) for r in rows]
    floor = next(r for r in rows if r["is_floor"] == "yes")
    kf, qf = float(floor["K"]), float(floor["q_end_MWm2"])

    fig, ax = plt.subplots(figsize=(7.6, 3.6))
    # survivable region (q <= 2.5)
    ax.fill_between([800, 2500], 0, 2.5, color="#eef3ec", zorder=0)
    ax.plot(ks, qs, "-o", color=STEEL, lw=2.0, ms=5, zorder=3)
    ax.axhline(2.5, color=PLASMA_INK, lw=1.3, ls=(0, (4, 3)), zorder=2)
    ax.text(860, 2.62, "2.5 MW m-2 engineering limit", fontsize=8.4, color=PLASMA_INK)
    ax.plot([kf], [qf], marker="*", ms=18, color=PLASMA, mec=PLASMA_INK, mew=1.0, zorder=5)
    ax.annotate("design floor K ~ 1450x", xy=(kf, qf), xytext=(1550, 3.3),
                fontsize=8.6, color=PLASMA_INK, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=PLASMA_INK, lw=1.2))
    ax.text(1950, 1.1, "end wall survives (q_end <= 2.5)", fontsize=8.2,
            color=GREEN, fontweight="bold")

    ax.set_xlim(800, 2500)
    ax.set_ylim(0, 5.0)
    ax.set_xlabel("throat-area expansion  K = B_thr / B_end", fontsize=9.5, color=MUTED)
    ax.set_ylabel("end-wall flux  q_end (MW m-2)", fontsize=9.5, color=MUTED)
    ax.set_title("The expansion ratio is a floor, not a convenience (AG-CX-11)",
                 fontsize=10.2, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-066_fig3_expander.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-066_fig3_expander.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_stabilizer()
    fig2_mirrorratio()
    fig3_expander()
    print("KFE-066 figures regenerated into ../figures/ (png + svg).")
