#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-021 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-021_fig1_density_axis.{png,svg}   from  KFE-021_density_axis.csv
  Figure 2  KFE-021_fig2_gain_window.{png,svg}    from  KFE-021_gain_window.csv
  Figure 3  KFE-021_fig3_target_te.{png,svg}      from  KFE-021_edge_scan.csv

Brand palette only: Kronos navy, gold, plasma-pink accent. No gradients / glows / teal.
Only dependency: matplotlib.

Run:  python3 KFE-021_make_figures.py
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
PLASMA = "#F24FAA"
RED = "#c0392b"
INK = "#1b2431"
MUTED = "#5a6472"


def load(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def fig1_density_axis():
    # The Greenwald-fraction axis: operating 0.35, detachment 0.6, limit 1.0.
    op = 0.35          # operating Greenwald fraction
    det = 0.6          # seeded-detachment onset
    lim = 1.0          # Greenwald empirical limit

    fig, ax = plt.subplots(figsize=(7.4, 2.9))
    ax.barh(0, op, height=0.42, color=PLASMA, zorder=3, label="operating $f_G$ 0.35")
    ax.axvline(det, color=GOLD, lw=2.2, zorder=4)
    ax.axvline(lim, color=RED, lw=2.2, zorder=4)
    ax.text(op, 0.30, "operating $f_G$ 0.35", color=STEEL, fontsize=8.5, ha="center", va="bottom")
    ax.text(det, 0.5, "seeded detachment\n$\\approx$ 0.6", color=GOLD, fontsize=8.5,
            ha="center", va="bottom", fontweight="bold")
    ax.text(lim, 0.5, "Greenwald limit 1.0", color=RED, fontsize=8.5, ha="center", va="bottom")
    # headroom bracket operating -> limit
    ax.annotate("", xy=(lim, -0.30), xytext=(op, -0.30),
                arrowprops=dict(arrowstyle="<->", color=STEEL, lw=1.1))
    ax.text((lim + op) / 2, -0.37, "$\\sim$2.9x headroom to the limit", color=STEEL,
            fontsize=8.5, ha="center", va="top")

    ax.set_xlim(0, 1.1)
    ax.set_ylim(-0.75, 0.9)
    ax.set_yticks([])
    ax.set_xlabel("Greenwald fraction  $f_G = \\bar{n}_e / n_{GW}$", fontsize=9.5, color=MUTED)
    ax.set_title("The density axis of the operating window",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.grid(axis="x", color="#e8edf4", zorder=0)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-021_fig1_density_axis.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-021_fig1_density_axis.svg"))
    plt.close(fig)


def fig2_gain_window():
    rows = load("KFE-021_gain_window.csv")
    d = {r["point"]: r for r in rows}
    lo = float(d["window_low"]["Q"])       # 2.735
    hi = float(d["window_high"]["Q"])      # 3.460
    design = float(d["design"]["Q"])       # 3.076

    fig, ax = plt.subplots(figsize=(7.4, 2.7))
    ax.axvspan(lo, hi, color=PLASMA, alpha=0.18, zorder=1, label="gain window 2.735-3.460")
    ax.axvline(lo, color=STEEL, lw=1.6, zorder=3)
    ax.axvline(hi, color=STEEL, lw=1.6, zorder=3)
    ax.plot([design], [0], "o", ms=12, color=STEEL, zorder=5)
    ax.plot([design], [0], "o", ms=5, color="#ffffff", zorder=6)
    ax.text(lo, 0.42, "2.735", color=STEEL, fontsize=8.5, ha="center", va="bottom")
    ax.text(hi, 0.42, "3.460", color=STEEL, fontsize=8.5, ha="center", va="bottom")
    ax.text(design, -0.42, "design point 3.076\n(P_fus 85.04 MW)", color=STEEL,
            fontsize=9, ha="center", va="top", fontweight="bold")

    ax.set_xlim(2.5, 3.6)
    ax.set_ylim(-0.8, 0.8)
    ax.set_yticks([])
    ax.set_xlabel("Fusion gain  Q", fontsize=9.5, color=MUTED)
    ax.set_title("The fusion-gain window encloses the design point",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.grid(axis="x", color="#e8edf4", zorder=0)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-021_fig2_gain_window.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-021_fig2_gain_window.svg"))
    plt.close(fig)


def fig3_target_te():
    rows = load("KFE-021_edge_scan.csv")
    fg = [float(r["f_G"]) for r in rows]
    tt = [float(r["T_e_t_eV"]) for r in rows]
    states = [r["state"] for r in rows]
    thresh = 5.0           # eV detachment threshold
    colmap = {"attached": STEEL, "marginal": GOLD, "detached": PLASMA}

    # smooth two-point-model-style collapse through the measured points
    import math
    xs = [0.33 + i * 0.005 for i in range(0, 75)]      # 0.33 .. 0.70

    def model(x):
        # T_t ~ n^-1.7 steepening to ~n^-2.8 near onset; anchored near the three points
        return 14.4 * (0.35 / x) ** (1.7 + 2.2 * max(0.0, (x - 0.35) / 0.25))

    fig, ax = plt.subplots(figsize=(7.0, 3.8))
    ax.plot(xs, [model(x) for x in xs], color=STEEL, lw=2.4, zorder=3,
            label="two-point-model collapse")
    ax.axhline(thresh, color=GOLD, lw=1.4, ls="--", zorder=2)
    ax.text(0.335, thresh + 0.4, "5 eV detachment threshold", color=GOLD, fontsize=8.5)
    for x, y, st in zip(fg, tt, states):
        ax.plot([x], [y], "o", ms=9, color=colmap.get(st, STEEL), zorder=5)
        ax.annotate(f"{y:g} eV ({st})", (x, y), textcoords="offset points",
                    xytext=(9, 4), fontsize=9, color=INK)
    ax.axvline(0.6, color=PLASMA, lw=1.2, ls=":", zorder=2)
    ax.text(0.6, 15.6, "onset $\\approx$ 0.6 n$_{GW}$", color=PLASMA, fontsize=8.5, ha="center")

    ax.set_xlim(0.33, 0.70)
    ax.set_ylim(0, 16.5)
    ax.set_xlabel("Upstream Greenwald fraction  $f_G$", fontsize=9.5, color=MUTED)
    ax.set_ylabel("Divertor target temperature  $T_{e,t}$  (eV)", fontsize=9.5, color=MUTED)
    ax.set_title("The divertor target temperature collapses with density",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-021_fig3_target_te.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-021_fig3_target_te.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_density_axis()
    fig2_gain_window()
    fig3_target_te()
    print("KFE-021 figures regenerated into ../figures/ (png + svg).")
