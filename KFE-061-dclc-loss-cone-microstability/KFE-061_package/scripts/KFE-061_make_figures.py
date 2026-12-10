#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-061 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-061_fig1_boundary.{png,svg}    from  KFE-061_boundary.csv
  Figure 2  KFE-061_fig2_aic.{png,svg}         from  KFE-061_aic.csv
  Figure 3  KFE-061_fig3_stabilizer.{png,svg}  from  KFE-061_stabilizer.csv

Brand palette only: Kronos navy, gold/ochre, plasma-pink accent, a green for the
stable / good value. No gradients / glows / teal. Only dependency: matplotlib.

Run:  python3 KFE-061_make_figures.py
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


def fig1_boundary():
    rows = load("KFE-061_boundary.csv")
    xs = [float(r["Ln_over_rho_i"]) for r in rows]
    fc = [float(r["f_crit_pct"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.6, 4.3))
    # fill the stable (above the boundary, loss cone filled) and unstable (below) regions
    ax.fill_between(xs, fc, 14, color="#eef3ec", zorder=0)        # stable: enough warm fill
    ax.fill_between(xs, 0, fc, color="#fdeef7", zorder=0)         # unstable: insufficient warm fill
    ax.plot(xs, fc, "-o", color=STEEL, lw=2.0, ms=4.4, zorder=3)
    # design fill line at 6.25% and the knee marker
    ax.axhline(6.25, color=GOLD, lw=1.4, ls="--", zorder=2)
    ax.text(79.5, 6.5, "design warm fill 6.25% (=1/16)", fontsize=7.8, color=GOLD,
            ha="right", va="bottom")
    ax.plot([25.3], [6.25], marker="*", ms=18, color=PLASMA, mec=PLASMA_INK, mew=0.8, zorder=5)
    ax.annotate("on the knee\n(L_n/rho_i)_c = 25.3", xy=(25.3, 6.25), xytext=(30, 9.2),
                fontsize=8.2, color=PLASMA_INK, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=PLASMA_INK, lw=1.2))
    ax.text(62, 11.6, "STABLE: warm fill fills the loss cone", fontsize=8.2, color=GREEN, fontweight="bold")
    ax.text(30, 1.1, "DCLC-UNSTABLE: insufficient warm fill", fontsize=8.2, color=PLASMA_INK, fontweight="bold")

    ax.set_xlim(14, 82)
    ax.set_ylim(0, 13)
    ax.set_xlabel("plug-edge density-gradient scale  L_n / rho_i", fontsize=9.5, color=MUTED)
    ax.set_ylabel("critical warm-ion fraction  f_crit  (%)", fontsize=9.5, color=MUTED)
    ax.set_title("The DCLC stabilization boundary: the design fill sits on the knee (BU-L2-A5)",
                 fontsize=10.2, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-061_fig1_boundary.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-061_fig1_boundary.svg"))
    plt.close(fig)


def fig2_aic():
    rows = load("KFE-061_aic.csv")
    fw = [float(r["f_w_pct"]) for r in rows]
    dclc = [float(r["dclc_gamma_over_wci"]) for r in rows]
    aic = [float(r["aic_gamma_over_wci"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.6, 4.0))
    ax.plot(fw, dclc, "-o", color=STEEL, lw=2.0, ms=5, zorder=3, label="DCLC (loss-cone driven)")
    ax.plot(fw, aic, "-s", color=PLASMA, lw=2.0, ms=5, zorder=3, label="AIC (anisotropy driven)")
    ax.axvline(6.25, color=GOLD, lw=1.3, ls="--", zorder=2)
    ax.text(6.4, 0.40, "design fill 6.25%", fontsize=7.8, color=GOLD, va="top")
    ax.annotate("AIC flat at 0.037\n(R^2 >= 0.987)", xy=(10, 0.037), xytext=(6.0, 0.11),
                fontsize=8.0, color=PLASMA_INK, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=PLASMA_INK, lw=1.1))
    ax.annotate("DCLC quenched by\nwarm-plasma streaming", xy=(6.25, 0.034), xytext=(1.8, 0.24),
                fontsize=8.0, color=STEEL, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=STEEL, lw=1.1))

    ax.set_xlim(-0.4, 10.6)
    ax.set_ylim(0, 0.47)
    ax.set_xlabel("warm-ion fill fraction  f_w  (%)", fontsize=9.5, color=MUTED)
    ax.set_ylabel("growth rate  gamma / Omega_ci", fontsize=9.5, color=MUTED)
    ax.set_title("Warm fill quenches DCLC but not the AIC branch (BU-L2-A7 / AG-CX-07)",
                 fontsize=10.2, color=INK, fontweight="bold", loc="left", pad=10)
    ax.legend(fontsize=8.2, loc="upper right", frameon=False)
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-061_fig2_aic.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-061_fig2_aic.svg"))
    plt.close(fig)


def fig3_stabilizer():
    rows = load("KFE-061_stabilizer.csv")
    fs = [float(r["f_s"]) for r in rows]
    g = [float(r["aic_gamma_over_wci"]) for r in rows]
    amp = [float(r["amp_ratio_thermal"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.6, 3.8))
    ax.plot(fs, g, "-o", color=STEEL, lw=2.0, ms=5, zorder=3)
    for x, y in zip(fs, g):
        tag = "%.3f" % y if y > 0 else "suppressed"
        ax.annotate(tag, (x, y), textcoords="offset points", xytext=(0, 9),
                    ha="center", fontsize=8.0, color=STEEL, fontweight="bold")
    ax.set_xlim(-0.03, 0.5)
    ax.set_ylim(0, 0.045)
    ax.set_xlabel("energetic-stabilizer fraction  f_s", fontsize=9.5, color=MUTED)
    ax.set_ylabel("AIC growth  gamma / Omega_ci", fontsize=9.5, color=STEEL)
    ax.tick_params(axis="y", colors=STEEL)
    ax.set_title("An energetic kinetic stabilizer quenches the AIC residual (AG-CX-03)",
                 fontsize=10.2, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)

    ax2 = ax.twinx()
    ax2.plot(fs, amp, "--s", color=GOLD, lw=1.7, ms=4.4, zorder=2)
    ax2.set_ylabel("saturated amplitude (x thermal)", fontsize=9.5, color=GOLD)
    ax2.set_ylim(0, 160)
    ax2.tick_params(axis="y", colors=GOLD)
    for s in ("top",):
        ax2.spines[s].set_visible(False)
    ax2.text(0.44, 150, "145x", fontsize=7.8, color=GOLD, ha="right") if False else None
    ax2.annotate("145x -> 3x", xy=(0.45, 3), xytext=(0.30, 120), fontsize=8.0, color=GOLD,
                 fontweight="bold")

    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-061_fig3_stabilizer.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-061_fig3_stabilizer.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_boundary()
    fig2_aic()
    fig3_stabilizer()
    print("KFE-061 figures regenerated into ../figures/ (png + svg).")
