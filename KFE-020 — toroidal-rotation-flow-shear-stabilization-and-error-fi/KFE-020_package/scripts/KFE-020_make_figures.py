#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-020 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-020_fig1_kink_ladder.{png,svg}   from  KFE-020_margins.csv
  Figure 2  KFE-020_fig2_bootstrap.{png,svg}     from  KFE-020_bootstrap.csv
  Figure 3  KFE-020_fig3_error_field.{png,svg}   from  KFE-020_error_field.csv

Brand palette only: Kronos navy, gold, plasma-pink accent. No gradients / glows / teal.
Only dependency: matplotlib.

Run:  python3 KFE-020_make_figures.py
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


def load(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def fig1_kink_ladder():
    # Operating beta_N (standard 2.13, native 2.44, 0-D anchor 1.53) against the
    # no-wall external-kink limit (2.8, binding) and the Troyon limit (3.5).
    op = 2.13
    native = 2.44
    anchor = 1.53
    kink = 2.8
    troyon = 3.5

    fig, ax = plt.subplots(figsize=(7.4, 2.9))
    ax.barh(0, op, height=0.42, color=PLASMA, zorder=3, label="operating $\\beta_N$ 2.13")
    ax.barh(0, native - op, left=op, height=0.42, color=PLASMA, alpha=0.32, zorder=3,
            label="native-definition band (to 2.44)")
    ax.axvline(kink, color=GOLD, lw=2.2, zorder=4)
    ax.axvline(troyon, color=STEEL, lw=2.2, zorder=4)
    ax.axvline(anchor, color="#9aa6b6", lw=1.4, ls="--", zorder=2)
    ax.text(kink, 0.5, "external kink  $\\approx$ 2.8\n(binding)", color=GOLD, fontsize=8.5,
            ha="center", va="bottom", fontweight="bold")
    ax.text(troyon, 0.5, "Troyon  $\\approx$ 3.5", color=STEEL, fontsize=8.5, ha="center", va="bottom")
    ax.text(anchor, -0.52, "0-D anchor 1.53", color="#6b7686", fontsize=8, ha="center", va="top")
    ax.annotate("", xy=(kink, -0.28), xytext=(op, -0.28),
                arrowprops=dict(arrowstyle="<->", color=GOLD, lw=1.2))
    ax.text((kink + op) / 2, -0.33, "1.15-1.31x", color=GOLD, fontsize=8.5, ha="center", va="top")
    ax.annotate("", xy=(troyon, 0.30), xytext=(op, 0.30),
                arrowprops=dict(arrowstyle="<->", color=STEEL, lw=1.0))
    ax.text((troyon + op) / 2, 0.345, "1.64x to Troyon", color=STEEL, fontsize=8.5, ha="center", va="bottom")
    # RWM band shading between the no-wall kink and the Troyon limit
    ax.axvspan(kink, troyon, color=GOLD, alpha=0.08, zorder=0)

    ax.set_xlim(0, 4.0)
    ax.set_ylim(-0.8, 0.9)
    ax.set_yticks([])
    ax.set_xlabel("Normalized beta  $\\beta_N$", fontsize=9.5, color=MUTED)
    ax.set_title("The binding constraint: the n=1 external kink",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.grid(axis="x", color="#e8edf4", zorder=0)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-020_fig1_kink_ladder.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-020_fig1_kink_ladder.svg"))
    plt.close(fig)


def fig2_bootstrap():
    rows = load("KFE-020_bootstrap.csv")
    ra = [float(r["r_a"]) for r in rows]
    neo = [float(r["jpar_neo"]) for r in rows]
    sau = [float(r["jpar_sauter"]) for r in rows]
    ratio = [float(r["neo_sauter_ratio"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.2, 3.8))
    ax.plot(ra, [v * 1e3 for v in sau], "-o", color=STEEL, lw=2.4, ms=7, zorder=4,
            label="Sauter analytic closure")
    ax.plot(ra, [v * 1e3 for v in neo], "-o", color=GOLD, lw=2.6, ms=7, zorder=5,
            label="NEO drift-kinetic (first principles)")
    ax.set_xlabel("Normalized radius  r / a", fontsize=9.5, color=MUTED)
    ax.set_ylabel("Parallel bootstrap current  $\\langle j_\\parallel B\\rangle$  ($\\times10^{-3}$)",
                  fontsize=9.5, color=MUTED)
    ax.set_title("Rotation from first principles: NEO below Sauter in the banana regime",
                 fontsize=10.5, color=INK, fontweight="bold", loc="left", pad=10)
    for x, n, s, rr in zip(ra, neo, sau, ratio):
        ax.annotate(f"{rr:.3f}x", (x, n * 1e3), textcoords="offset points", xytext=(4, -14),
                    fontsize=8.5, color=PLASMA, fontweight="bold")
    # ratio on a twin axis
    ax2 = ax.twinx()
    ax2.plot(ra, ratio, "--s", color=PLASMA, lw=1.8, ms=6, zorder=6, label="NEO / Sauter ratio")
    ax2.set_ylim(0.6, 1.0)
    ax2.set_ylabel("NEO / Sauter ratio", fontsize=9.5, color=PLASMA)
    ax2.tick_params(colors=PLASMA)
    ax.text(0.5, 0.2, "$\\nu^{*}_e \\approx$ 0.012  (banana regime: Sauter over-predicts)",
            transform=ax.transAxes, fontsize=9, color=MUTED)
    for s in ("top",):
        ax.spines[s].set_visible(False)
        ax2.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    lines1, labs1 = ax.get_legend_handles_labels()
    lines2, labs2 = ax2.get_legend_handles_labels()
    ax.legend(lines1 + lines2, labs1 + labs2, loc="upper left", fontsize=8.5, frameon=False)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-020_fig2_bootstrap.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-020_fig2_bootstrap.svg"))
    plt.close(fig)


def fig3_error_field():
    rows = load("KFE-020_error_field.csv")
    mm = [float(r["assembly_mm"]) for r in rows]
    br = [float(r["b_r_intrinsic"]) for r in rows]
    bth = float(rows[0]["b_th"])
    margin = [float(r["margin"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.2, 3.8))
    ax.bar([str(m) for m in mm], [v * 1e4 for v in br], width=0.5, color=STEEL, zorder=3,
           label="intrinsic resonant field  $b_r$")
    ax.axhline(bth * 1e4, color=PLASMA, lw=2.2, zorder=4,
               label="2/1 penetration threshold  $b_{th}$ 9.8e-4")
    for i, (m, v, g) in enumerate(zip(mm, br, margin)):
        ax.annotate(f"{g:.1f}x margin", (i, v * 1e4), textcoords="offset points", xytext=(0, 6),
                    fontsize=8.5, color=INK, ha="center", fontweight="bold")
    ax.axvspan(-0.5, 1.5, color=GOLD, alpha=0.08, zorder=0)
    ax.text(0.5, bth * 1e4 * 0.5, "RMP-free operation feasible\nat $\\leq$1 mm coil assembly",
            fontsize=8.5, color=MUTED, ha="center")

    ax.set_xlabel("Coil-assembly tolerance  (mm)", fontsize=9.5, color=MUTED)
    ax.set_ylabel("Resonant 2/1 field  ($\\times10^{-4}\\, B_T$)", fontsize=9.5, color=MUTED)
    ax.set_title("Error-field tolerance: the breeder is intrinsically locked-mode safe",
                 fontsize=10.5, color=INK, fontweight="bold", loc="left", pad=10)
    ax.set_ylim(0, 11)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.legend(loc="upper left", fontsize=8.5, frameon=False)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-020_fig3_error_field.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-020_fig3_error_field.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_kink_ladder()
    fig2_bootstrap()
    fig3_error_field()
    print("KFE-020 figures regenerated into ../figures/ (png + svg).")
