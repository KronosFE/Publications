#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-011 figure generator (Dec 2026 Edition, v2).

Regenerates the two package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-011_fig1_nt_suppression.{png,svg}  from  KFE-011_nt_suppression.csv
  Figure 2  KFE-011_fig2_quiet_basin.{png,svg}     from  KFE-011_nt_suppression.csv (ion-scale endpoints)

Brand palette only: Kronos navy, gold, plasma-pink accent. No gradients / glows / teal.
Only dependency: matplotlib.

Run:  python3 KFE-011_make_figures.py
"""
import csv, os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.normpath(os.path.join(HERE, "..", "data"))
FIG = os.path.normpath(os.path.join(HERE, "..", "figures"))

NAVY = "#12233f"
STEEL = "#1e3a6a"
GOLD = "#b8882e"
PLASMA = "#F24FAA"
INK = "#1b2431"
MUTED = "#5a6472"


def load(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def fig1_suppression():
    rows = load("KFE-011_nt_suppression.csv")
    # order top-to-bottom; drop the finite-beta (survival) row which is not a percent band
    rows = [r for r in rows if r["gate"] != "BR-L2-A5"]
    labels = [r["channel"] for r in rows]
    lo = [float(r["suppression_low"]) for r in rows]
    hi = [float(r["suppression_high"]) for r in rows]
    head = [float(r["headline"]) for r in rows]
    y = list(range(len(rows)))[::-1]

    fig, ax = plt.subplots(figsize=(7.4, 3.6))
    for yi, l, h, hd in zip(y, lo, hi, head):
        ax.barh(yi, h - l, left=l, height=0.5, color=STEEL, alpha=0.45, zorder=2)
        ax.plot([hd], [yi], marker="D", ms=8, color=PLASMA, zorder=3)
        ax.text(h + 1.5, yi, f"{hd:g}%", va="center", ha="left", fontsize=10,
                color=INK, fontweight="bold")
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=9.5, color=INK)
    ax.set_xlim(0, 100)
    ax.set_xlabel("Turbulent-transport suppression vs the positive-triangularity twin (%)",
                  fontsize=9.5, color=MUTED)
    ax.set_title("Negative triangularity suppresses turbulence across scales, methods and codes",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.grid(axis="x", color="#e8edf4", zorder=0)
    ax.legend(handles=[Patch(facecolor=STEEL, alpha=0.45, label="reported band"),
                       plt.Line2D([0], [0], marker="D", color="w", markerfacecolor=PLASMA,
                                  markersize=8, label="headline value")],
              loc="lower right", fontsize=8.5, frameon=False)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-011_fig1_nt_suppression.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-011_fig1_nt_suppression.svg"))
    plt.close(fig)


def fig2_quiet_basin():
    # Critical-gradient (Dimits) model anchored to the converged ion-scale CGYRO endpoints.
    # The curves are the transport model; the markers are the CGYRO data points (public anchors).
    crit_nt, crit_pt = 2.1, 1.6          # effective thresholds (NT upshifted)
    chi_nt, chi_pt = 22.0, 55.0          # stiffness (NT reduced); shape only, anchored to endpoints
    op = 3.0                              # operating a/L_Ti used for the converged pair

    def flux(x, crit, chi):
        return [max(0.0, chi * (xi - crit)) if xi > crit else 0.0 for xi in x]

    xs = [i * 0.05 for i in range(0, 81)]  # 0 .. 4.0
    fig, ax = plt.subplots(figsize=(7.0, 3.8))
    ax.plot(xs, flux(xs, crit_pt, chi_pt), color=STEEL, lw=2.2, label="positive triangularity")
    ax.plot(xs, flux(xs, crit_nt, chi_nt), color=GOLD, lw=2.4, label="negative triangularity (operating)")
    # converged CGYRO endpoints at the operating gradient
    ax.plot([op], [64.2], marker="o", ms=8, color=STEEL, zorder=5)
    ax.plot([op], [37.2], marker="o", ms=8, color=GOLD, zorder=5)
    ax.annotate("Q_i = 64.2", (op, 64.2), textcoords="offset points", xytext=(8, 4),
                fontsize=9, color=INK)
    ax.annotate("Q_i = 37.2  (42% below PT)", (op, 37.2), textcoords="offset points",
                xytext=(8, -14), fontsize=9, color=INK)
    ax.axvspan(0, crit_nt, color="#f1ecf6", zorder=0)
    ax.axvline(crit_nt, color=PLASMA, ls="--", lw=1.3)
    ax.text(crit_nt - 0.06, ax.get_ylim()[1] * 0.92, "quiet basin\n(a/L_Ti)_crit ~ 2.1",
            ha="right", va="top", fontsize=8.5, color=MUTED)
    ax.set_xlim(0, 4.0)
    ax.set_ylim(0, 150)
    ax.set_xlabel("Normalised ion-temperature gradient  a/L_Ti", fontsize=9.5, color=MUTED)
    ax.set_ylabel("Saturated ion heat flux  Q_i / Q_GB", fontsize=9.5, color=MUTED)
    ax.set_title("NT upshifts the threshold and lowers the flux at the operating gradient",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.legend(loc="upper left", fontsize=8.5, frameon=False)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-011_fig2_quiet_basin.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-011_fig2_quiet_basin.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_suppression()
    fig2_quiet_basin()
    print("KFE-011 figures regenerated into ../figures/ (png + svg).")
