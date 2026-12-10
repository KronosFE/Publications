#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-025 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-025_fig1_breakeven.{png,svg}        from  KFE-025_breakeven.csv
  Figure 2  KFE-025_fig2_partition.{png,svg}        from  KFE-025_partition.csv
  Figure 3  KFE-025_fig3_infield_margin.{png,svg}   from  KFE-025_infield_margin.csv

All anchors are the frozen public results of register serials BR-SX-04 (composition
screen and sublattice partition) and BOM-03 (end-of-life in-field Ic-margin trade).
Brand palette only: Kronos navy, gold, plasma-pink accent. No gradients / glows / teal.
Only dependency: matplotlib.

Run:  python3 KFE-025_make_figures.py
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
INK = "#1b2431"
MUTED = "#5a6472"
GREY = "#6b7686"


def load(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def fig1_breakeven():
    rows = load("KFE-025_breakeven.csv")
    bars = [r for r in rows if r["kind"] == "bar"]
    lim = [float(r["value"]) for r in rows if r["kind"] == "limit"][0]
    # order APC then un-doped
    order = {"APC-doped": 0, "un-doped": 1}
    bars.sort(key=lambda r: order.get(r["item"], 9))
    labels = [r["item"] for r in bars]
    vals = [float(r["value"]) for r in bars]
    colors = [GREY, STEEL]

    fig, ax = plt.subplots(figsize=(5.0, 3.9))
    b = ax.bar(labels, vals, width=0.55, color=colors, zorder=3)
    ax.axhline(lim, color=GOLD, ls="--", lw=1.5, zorder=2)
    ax.text(1.46, lim + 0.05, "frozen operational\nlimit 3.9", color=GOLD,
            va="bottom", ha="right", fontsize=8.5)
    for rect, v in zip(b, vals):
        ax.text(rect.get_x() + rect.get_width() / 2, v + 0.12, f"{v:.2f}",
                ha="center", fontsize=11, fontweight="bold", color=INK)
    # ratio bracket un-doped vs APC
    ax.annotate("", xy=(1, vals[1]), xytext=(1, vals[0]),
                arrowprops=dict(arrowstyle="<->", color=PLASMA, lw=1.4))
    ax.text(1.08, (vals[0] + vals[1]) / 2, r"$\times$1.48", fontsize=11,
            color="#9b2f6e", fontweight="bold", va="center")
    ax.set_ylabel(r"break-even fluence  $\Phi^{*}$  (${10}^{22}$ n m$^{-2}$)",
                  fontsize=9.5, color=MUTED)
    ax.set_ylim(0, 6.6)
    ax.set_title("Irradiation lifetime by REBCO grade (break-even fluence)",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.text(0.0, -0.17, "Means of the 4,000-sample composition screen; ordering un-doped > APC robust in 100% (BR-SX-04).",
            fontsize=7.6, color=MUTED, transform=ax.transAxes)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-025_fig1_breakeven.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-025_fig1_breakeven.svg"))
    plt.close(fig)


def fig2_partition():
    rows = load("KFE-025_partition.csv")
    ox = [float(r["share_pct"]) for r in rows if r["sublattice"].startswith("oxygen")][0]
    cat = [float(r["share_pct"]) for r in rows if r["sublattice"].startswith("cation")][0]

    fig, ax = plt.subplots(figsize=(6.4, 2.0))
    ax.barh(0, ox, color=STEEL, height=0.55, zorder=3)
    ax.barh(0, cat, left=ox, color=GREY, height=0.55, zorder=3)
    ax.text(ox / 2, 0, f"oxygen sublattice  {ox:.0f}%", ha="center", va="center",
            color="white", fontsize=12, fontweight="bold")
    ax.text(ox + cat / 2, 0, f"Y/Ba/Cu  {cat:.0f}%", ha="center", va="center",
            color="white", fontsize=9.5)
    ax.set_xlim(0, 100)
    ax.set_ylim(-0.5, 0.5)
    ax.set_yticks([])
    ax.set_xlabel("share of surviving lattice-displacement events (%)",
                  fontsize=9.5, color=MUTED)
    ax.set_title("Where the damage lands: the oxygen sublattice is the sink",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-025_fig2_partition.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-025_fig2_partition.svg"))
    plt.close(fig)


def fig3_infield_margin():
    import numpy as np
    rows = load("KFE-025_infield_margin.csv")

    def pts(grade):
        g = sorted([(float(r["phi"]), float(r["margin"])) for r in rows if r["grade"] == grade])
        return g
    un = pts("un-doped")
    apc = pts("APC-doped")
    floor = [float(r["margin"]) for r in rows if r["grade"] == "floor"][0]
    lim = un[-1][0]  # 3.90

    # monotone exponential decay through the two endpoints of each grade
    def curve(p):
        (x0, y0), (x1, y1) = p[0], p[-1]
        k = np.log(y0 / y1) / (x1 - x0)
        xs = np.linspace(x0, x1, 200)
        return xs, y0 * np.exp(-k * (xs - x0))

    fig, ax = plt.subplots(figsize=(5.2, 3.9))
    xa, ya = curve(apc)
    xu, yu = curve(un)
    ax.plot(xa, ya, color=GREY, lw=2.2, label="APC (BaZrO$_3$/BaHfO$_3$)")
    ax.plot(xu, yu, color=STEEL, lw=2.2, label="un-doped YBCO")
    ax.axhline(floor, color=PLASMA, ls="--", lw=1.4, zorder=2)
    ax.text(0.06, floor + 0.03, f"{floor:.2f} in-field margin floor",
            color="#9b2f6e", fontsize=8.5, va="bottom")
    ax.scatter([lim, lim], [apc[-1][1], un[-1][1]], color=[GREY, STEEL], zorder=5, s=30)
    ax.annotate(f"{apc[-1][1]:.2f}", (lim, apc[-1][1]), textcoords="offset points",
                xytext=(-8, 4), ha="right", fontsize=9, color=GREY)
    ax.annotate(f"{un[-1][1]:.2f}  (< floor)", (lim, un[-1][1]), textcoords="offset points",
                xytext=(-8, -12), ha="right", fontsize=9, color=STEEL)
    ax.axvline(lim, color=GOLD, ls=":", lw=1.1)
    ax.text(lim - 0.05, 2.12, "frozen\n3.9", color=GOLD, fontsize=7.8, va="top", ha="right")
    ax.set_xlabel(r"fast-neutron fluence  $\Phi$  (${10}^{22}$ n m$^{-2}$)",
                  fontsize=9.5, color=MUTED)
    ax.set_ylabel(r"in-field $I_c$ margin at 16.84 T / 20 K", fontsize=9.5, color=MUTED)
    ax.set_title("The competing metric: end-of-life in-field margin",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    ax.set_xlim(0, lim)
    ax.set_ylim(1.0, 2.2)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.legend(loc="lower left", fontsize=8.5, frameon=False)
    ax.text(0.0, -0.17, "EOL anchors 1.23 (un-doped) and 1.80 (APC) at the 3.9e22 limit; pristine start illustrative (BOM-03).",
            fontsize=7.6, color=MUTED, transform=ax.transAxes)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-025_fig3_infield_margin.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-025_fig3_infield_margin.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_breakeven()
    fig2_partition()
    fig3_infield_margin()
    print("KFE-025 figures regenerated into ../figures/ (png + svg).")
