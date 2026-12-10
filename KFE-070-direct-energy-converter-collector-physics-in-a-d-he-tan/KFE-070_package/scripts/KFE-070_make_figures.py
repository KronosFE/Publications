#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-070 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-070_fig1_ladder.{png,svg}      from  KFE-070_ladder.csv + KFE-070_scope_ladder.csv
  Figure 2  KFE-070_fig2_spectrum.{png,svg}    from  KFE-070_spectrum.csv
  Figure 3  KFE-070_fig3_grid.{png,svg}        from  KFE-070_grid_path.csv

Brand palette only: Kronos navy, gold/ochre, plasma-pink accent, a green for the
confining / favourable value. No gradients / glows / teal. Only dependency: matplotlib.

Run:  python3 KFE-070_make_figures.py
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


def fig1_ladder():
    rows = load("KFE-070_ladder.csv")
    N = [float(r["N_stages"]) for r in rows]
    eta = [float(r["eta_dec"]) for r in rows]
    anchors = [(float(r["N_stages"]), float(r["eta_dec"])) for r in rows if r["point"] == "module_anchor"]

    fig, ax = plt.subplots(figsize=(7.6, 4.3))
    # scope-ladder rungs
    rungs = load("KFE-070_scope_ladder.csv")
    labels = {"plant_anchor": ("plant anchor 0.49", PLASMA_INK),
              "model_floor": ("model floor 0.56", MUTED),
              "design_value": ("Moir-Barr design 0.70", GOLD),
              "ideal_ceiling": ("ideal proton-only ceiling 0.85", GREEN)}
    for r in rungs:
        y = float(r["eta"]); key = r["rung"]
        txt, col = labels.get(key, (key, MUTED))
        ax.axhline(y, color=col, lw=1.1, ls="--", zorder=1)
        ax.text(16.3, y, txt, fontsize=7.6, color=col, va="center")
    # graded 10-13 stage band
    ax.axvspan(10, 13, color="#f3edda", zorder=0)
    ax.text(11.5, 0.52, "graded design\n10 to 13 stages\nholds 0.70", fontsize=7.4,
            color="#8a6a1e", ha="center", va="center")
    # module ladder curve
    ax.plot(N, eta, "-", color=STEEL, lw=2.2, zorder=3)
    ax.plot(N, eta, "o", color=STEEL, ms=3.4, zorder=3)
    # frozen module anchors
    for (nx, ex) in anchors:
        ax.plot([nx], [ex], "o", ms=11, mfc="none", mec=PLASMA, mew=2, zorder=5)
    ax.annotate("0.70 at 3 stages", xy=(3, 0.70), xytext=(3.4, 0.60),
                fontsize=8.0, color=STEEL,
                arrowprops=dict(arrowstyle="->", color=STEEL, lw=1.0))
    ax.annotate("0.83 at 6 stages", xy=(6, 0.83), xytext=(6.4, 0.73),
                fontsize=8.0, color=STEEL,
                arrowprops=dict(arrowstyle="->", color=STEEL, lw=1.0))

    ax.set_xlim(0.5, 16.5)
    ax.set_ylim(0.35, 0.92)
    ax.set_xlabel("collector stage count N", fontsize=9.5, color=MUTED)
    ax.set_ylabel("collector efficiency eta_dec", fontsize=9.5, color=MUTED)
    ax.set_title("The collector efficiency ladder: a derived N-dependence (BV-10)",
                 fontsize=10.2, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-070_fig1_ladder.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-070_fig1_ladder.svg"))
    plt.close(fig)


def fig2_spectrum():
    rows = load("KFE-070_spectrum.csv")
    E = [float(r["E_keV"]) for r in rows]
    g = [float(r["g_density"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.6, 4.1))
    # escaping-ion band 253..513
    ax.axvspan(253, 513, color="#fdeef7", zorder=0)
    ax.text(383, 1.02, "central-cell escaping-ion band 253 to 513 keV",
            fontsize=7.8, color=PLASMA_INK, ha="center", va="bottom")
    ax.plot(E, g, "-", color=STEEL, lw=2.2, zorder=3)
    ax.fill_between(E, g, color="#e7ecf4", zorder=2)
    # mean marker
    ax.axvline(428, color=NAVY, lw=1.2, ls="-", zorder=4)
    ax.text(432, 0.55, "mean 428 keV\n34% fractional width", fontsize=8.0, color=NAVY, va="center")
    # graded electrode potentials (dotted) sampling the spectrum
    for v in (200, 280, 360, 428, 470, 540):
        ax.axvline(v, color=GOLD, lw=0.9, ls=":", ymax=0.62, zorder=3)
    ax.text(150, 0.33, "graded electrodes\nsort by energy", fontsize=7.4, color="#8a6a1e")

    ax.set_xlim(150, 700)
    ax.set_ylim(0, 1.12)
    ax.set_xlabel("ion energy E (keV)", fontsize=9.5, color=MUTED)
    ax.set_ylabel("end-loss spectral density g(E)", fontsize=9.5, color=MUTED)
    ax.set_title("The end-loss spectrum and electrode sorting (BV-10)",
                 fontsize=10.2, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-070_fig2_spectrum.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-070_fig2_spectrum.svg"))
    plt.close(fig)


def fig3_grid():
    # stage-count comparison (direct-DC vs AC) with the SiC DAB annotation
    fig, ax = plt.subplots(figsize=(7.6, 3.9))
    paths = ["direct-DC (DEC)", "AC (thermal plant)"]
    stages = [3, 5.5]  # 5 to 6 shown as 5.5
    colors = [GREEN, LINE]
    bars = ax.bar(paths, stages, width=0.5, color=colors, zorder=3)
    ax.text(0, 3 + 0.12, "3 stages", ha="center", fontsize=10, color=INK, fontweight="bold")
    ax.text(1, 5.5 + 0.12, "5 to 6 stages", ha="center", fontsize=10, color=INK, fontweight="bold")
    ax.text(0, 1.5, "single SiC\ndual-active-bridge\n98.85% (15.8 kHz)", ha="center",
            fontsize=8.0, color="#ffffff", fontweight="bold")
    ax.text(1, 2.6, "AC generation,\nstep-up, rectify", ha="center", fontsize=8.0, color="#12233f")
    ax.annotate("direct path: +3.0 points,\none fewer stage; 54.1% gross",
                xy=(0, 3), xytext=(0.5, 4.5), fontsize=8.0, color="#8a6a1e",
                ha="center", arrowprops=dict(arrowstyle="->", color=GOLD, lw=1.0))

    ax.set_ylim(0, 6.4)
    ax.set_ylabel("conversion stages to the bus", fontsize=9.5, color=MUTED)
    ax.set_title("The HVDC-native grid path: fewer conversions (MV-L1-A3/A6, MV-CX-04)",
                 fontsize=10.0, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-070_fig3_grid.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-070_fig3_grid.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_ladder()
    fig2_spectrum()
    fig3_grid()
    print("KFE-070 figures regenerated into ../figures/ (png + svg).")
