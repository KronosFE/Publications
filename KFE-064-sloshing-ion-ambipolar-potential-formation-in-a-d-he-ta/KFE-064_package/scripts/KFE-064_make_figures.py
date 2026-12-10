#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-064 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-064_fig1_potential.{png,svg}    from  KFE-064_potential_profile.csv
  Figure 2  KFE-064_fig2_pareto.{png,svg}       from  KFE-064_pareto.csv
  Figure 3  KFE-064_fig3_stabilizer.{png,svg}   from  KFE-064_stabilizer.csv

Brand palette only: Kronos navy, gold/ochre, plasma-pink accent, a green for the
confining / suppressed value. No gradients / glows / teal. Only dependency: matplotlib.

Run:  python3 KFE-064_make_figures.py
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


def fig1_potential():
    rows = load("KFE-064_potential_profile.csv")
    z = [float(r["z_over_Lm"]) for r in rows]
    perp = [float(r["ephi_over_Ti_perp"]) for r in rows]
    slosh = [float(r["ephi_over_Ti_slosh"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.6, 4.1))
    ax.axhline(2.76, color=PLASMA, lw=1.2, ls="--", zorder=1)
    ax.text(-0.58, 2.80, "peak e phi/T_i = 2.76", fontsize=7.8, color=PLASMA_INK, va="bottom")
    ax.plot(z, perp, "--", color=LINE, lw=1.8, zorder=2, label="perpendicular load (non-confining spike)")
    ax.plot(z, slosh, "-", color=STEEL, lw=2.2, zorder=3, label="50 deg sloshing load (confining)")
    ax.plot([-0.24, 0.24], [2.76, 2.76], "o", color=STEEL, ms=5, zorder=4)
    ax.annotate("", xy=(0.0, 2.76), xytext=(0.0, 2.38),
                arrowprops=dict(arrowstyle="<->", color=GOLD, lw=1.4))
    ax.text(0.02, 2.57, "Delta phi = +0.38 T_i", fontsize=8.2, color=GREEN, fontweight="bold")
    ax.text(-0.24, 2.84, "-0.24", fontsize=8, color=STEEL, ha="center")
    ax.text(0.24, 2.84, "+0.24", fontsize=8, color=STEEL, ha="center")

    ax.set_xlim(-0.62, 0.62)
    ax.set_ylim(0, 3.1)
    ax.set_xlabel("normalised axial position z / L_m", fontsize=9.5, color=MUTED)
    ax.set_ylabel("normalised potential e phi / T_i", fontsize=9.5, color=MUTED)
    ax.set_title("Sloshing injection forms a confining off-midplane well (AG-CX-01)",
                 fontsize=10.2, color=INK, fontweight="bold", loc="left", pad=10)
    ax.legend(fontsize=7.8, loc="lower center", frameon=False)
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-064_fig1_potential.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-064_fig1_potential.svg"))
    plt.close(fig)


def fig2_pareto():
    rows = load("KFE-064_pareto.csv")
    R = [float(r["R"]) for r in rows]
    phi = [float(r["phi_i_keV"]) for r in rows]
    qe = [float(r["Q_E"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.6, 4.3))
    ax.plot(R, phi, "-o", color=STEEL, lw=2.0, ms=4.5, zorder=3)
    ax.set_xlabel("plug density ratio R = n_plug / n_c", fontsize=9.5, color=MUTED)
    ax.set_ylabel("plug potential phi_i (keV)", fontsize=9.5, color=STEEL)
    ax.set_ylim(230, 268)
    ax.tick_params(axis="y", colors=STEEL)
    ax.text(12.3, 251, "phi_i saturates ~249 keV", fontsize=8.2, color=STEEL)

    ax2 = ax.twinx()
    ax2.plot(R, qe, "-s", color=GOLD, lw=2.0, ms=4.5, zorder=3)
    ax2.set_yscale("log")
    ax2.set_ylabel("engineering gain Q_E (log)", fontsize=9.5, color=GOLD)
    ax2.tick_params(axis="y", colors=GOLD)
    ax2.set_ylim(0.6, 40)
    ax2.text(19.4, 9.5, "Q_E cliff: 23.5 at R=24", fontsize=8.2, color="#8a6a1e")

    # canonical knee marker at R=16
    ax.axvline(16, color=PLASMA, lw=1.2, ls="--", zorder=1)
    ax.plot([16], [248.7], "o", ms=12, mfc="none", mec=PLASMA, mew=2, zorder=5)
    ax.text(16, 266, "R = 16 (canonical)\nthe robust knee", fontsize=8.0, color=PLASMA_INK,
            ha="center", va="top", fontweight="bold")

    ax.set_xlim(10, 25)
    ax.set_title("The density-ratio-potential Pareto: a saturating potential, a gain cliff (AG-CX-02)",
                 fontsize=10.0, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    ax2.spines["top"].set_visible(False)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-064_fig2_pareto.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-064_fig2_pareto.svg"))
    plt.close(fig)


def fig3_stabilizer():
    rows = load("KFE-064_stabilizer.csv")
    fs = [float(r["f_s"]) for r in rows]
    g = [float(r["gamma_over_wci"]) for r in rows]
    amp = [float(r["amplitude_x_noise"]) for r in rows]
    labels = ["%.2f" % x for x in fs]

    fig, ax = plt.subplots(figsize=(7.6, 3.8))
    xcat = list(range(len(fs)))
    colors = [NAVY, STEEL, "#8ba6c8", "#bcd8c2"]
    bars = ax.bar(xcat, g, width=0.56, color=colors, zorder=3)
    # fully-suppressed band over the last point
    ax.axvspan(2.5, 3.5, color="#eef3ec", zorder=0)
    ax.text(3.0, 0.039, "fully\nsuppressed", fontsize=8, color=GREEN, ha="center", va="top", fontweight="bold")
    for xi, (gi, ai) in enumerate(zip(g, amp)):
        tag = ("%.3f" % gi) if gi > 0 else "suppressed"
        ax.text(xi, gi + 0.0012, tag, ha="center", fontsize=9, color=INK, fontweight="bold")
        ax.text(xi, max(gi / 2, 0.002), "%gx" % ai, ha="center", fontsize=7.6,
                color="#ffffff" if gi > 0.015 else "#12233f")

    ax.set_xticks(xcat)
    ax.set_xticklabels(labels)
    ax.set_ylim(0, 0.044)
    ax.set_xlabel("energetic isotropic stabilizer fraction f_s", fontsize=9.5, color=MUTED)
    ax.set_ylabel("growth rate gamma / omega_ci", fontsize=9.5, color=MUTED)
    ax.set_title("A modest kinetic stabilizer quenches the end-cell DCLC mode (AG-CX-03)",
                 fontsize=10.2, color=INK, fontweight="bold", loc="left", pad=10)
    ax.text(0.99, 0.95, "bar label = gamma/omega_ci; inset = saturated amplitude / noise floor",
            transform=ax.transAxes, fontsize=7.2, color=MUTED, ha="right", va="top")
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-064_fig3_stabilizer.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-064_fig3_stabilizer.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_potential()
    fig2_pareto()
    fig3_stabilizer()
    print("KFE-064 figures regenerated into ../figures/ (png + svg).")
