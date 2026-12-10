#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-071 figure generator (Dec 2026 Edition, v2).

Regenerates the four package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-071_fig1_spectrum.{png,svg}       from  KFE-071_spectrum.csv
  Figure 2  KFE-071_fig2_electrostatic.{png,svg}  from  KFE-071_electrostatic.csv
  Figure 3  KFE-071_fig3_twdec.{png,svg}          from  KFE-071_twdec.csv
  Figure 4  KFE-071_fig4_powerbalance.{png,svg}   from  KFE-071_powerbalance.csv

Brand palette only: Kronos navy, gold/ochre, plasma-pink accent, a green for the
selected / met value. No gradients / glows / teal. Only dependency: matplotlib.

Run:  python3 KFE-071_make_figures.py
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
RED = "#b23a48"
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


def fig1_spectrum():
    rows = load("KFE-071_spectrum.csv")
    E = [float(r["E_keV"]) for r in rows]
    f = [float(r["f_flux_weighted"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.6, 4.1))
    ax.fill_between([e for e in E if 262 <= e <= 845],
                    [fv for e, fv in zip(E, f) if 262 <= e <= 845],
                    color="#eef3ec", zorder=1)
    ax.plot(E, f, "-", color=STEEL, lw=2.2, zorder=3)
    ax.axvline(428.5, color=GOLD, lw=1.4, ls="--", zorder=2)
    ax.text(432, 0.92, "mean 428.5 keV", fontsize=8.2, color="#8a6a1e")
    ax.axvline(248.7, color=PLASMA, lw=1.2, ls=":", zorder=2)
    ax.text(250, 0.50, "barrier\nphi_i 248.7 keV", fontsize=7.6, color=PLASMA_INK, va="center")
    for xv, lab in ((262, "E_1 262"), (845, "E_99 845")):
        ax.axvline(xv, color=LINE, lw=1.0, ls="--", zorder=1)
        ax.text(xv + 4, 0.06, lab, fontsize=7.4, color=MUTED, rotation=90, va="bottom")
    ax.text(352, 0.98, "peak ~340 keV", fontsize=7.6, color=STEEL, ha="left")

    ax.set_xlim(240, 920)
    ax.set_ylim(0, 1.08)
    ax.set_xlabel("end-loss ion energy E (keV)", fontsize=9.5, color=MUTED)
    ax.set_ylabel("flux-weighted distribution f(E) (normalised)", fontsize=9.5, color=MUTED)
    ax.set_title("The common end-loss spectrum: a broad beam, 30% raw spread (BV-10)",
                 fontsize=10.2, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-071_fig1_spectrum.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-071_fig1_spectrum.svg"))
    plt.close(fig)


def fig2_electrostatic():
    rows = load("KFE-071_electrostatic.csv")
    M = [int(r["M_stages"]) for r in rows]
    opt = [float(r["eta_optimal"]) for r in rows]
    uni = [float(r["eta_uniform"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.6, 4.2))
    ax.axhline(0.93, color=MUTED, lw=1.2, ls=":", zorder=1)
    ax.text(11.4, 0.935, "grid-transparency ceiling eta_grid 0.93", fontsize=7.8,
            color=MUTED, ha="right", va="bottom")
    ax.axhline(0.70, color=RED, lw=1.3, ls="--", zorder=1)
    ax.text(0.9, 0.715, "canonical 0.70", fontsize=8.0, color=RED, va="bottom")
    ax.plot(M, opt, "-o", color=GREEN, lw=2.2, ms=4.5, zorder=3,
            label="energy-optimal (quantile) spacing")
    ax.plot(M, uni, "-s", color=GOLD, lw=1.8, ms=4.0, zorder=3,
            label="uniform-voltage spacing")
    # anchor markers
    ax.plot([3], [0.727], "o", ms=12, mfc="none", mec=PLASMA, mew=2, zorder=5)
    ax.text(3, 0.675, "0.727\nat 3 stages", fontsize=8.0, color=PLASMA_INK, ha="center", va="top")
    ax.plot([6], [0.834], "o", ms=10, mfc="none", mec=STEEL, mew=1.8, zorder=5)
    ax.text(6.2, 0.846, "0.834 at 6", fontsize=8.0, color=STEEL, ha="left")

    ax.set_xlim(0.5, 12.5)
    ax.set_ylim(0.25, 0.98)
    ax.set_xlabel("number of retarding stages M", fontsize=9.5, color=MUTED)
    ax.set_ylabel("module conversion efficiency eta_DEC", fontsize=9.5, color=MUTED)
    ax.set_title("Periodic electrostatic collector: 0.70 met at three stages, headroom above (BV-10)",
                 fontsize=10.0, color=INK, fontweight="bold", loc="left", pad=10)
    ax.legend(fontsize=7.8, loc="lower right", frameon=False)
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-071_fig2_electrostatic.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-071_fig2_electrostatic.svg"))
    plt.close(fig)


def fig3_twdec():
    rows = load("KFE-071_twdec.csv")
    s = [float(r["sigma_E"]) for r in rows]
    eta = [float(r["eta_TW"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.6, 4.0))
    ax.axvspan(0.0, 0.10, color="#eef3ec", zorder=0)
    ax.text(0.05, 0.30, "pre-bunched\n(< 10%)", fontsize=7.8, color=GREEN, ha="center", fontweight="bold")
    ax.axhline(0.70, color=RED, lw=1.3, ls="--", zorder=1)
    ax.text(0.58, 0.712, "electrostatic baseline 0.70", fontsize=8.0, color=RED, ha="right", va="bottom")
    ax.plot(s, eta, "-", color=STEEL, lw=2.3, zorder=3)
    ax.plot([0.0], [0.80], "o", color=STEEL, ms=5, zorder=4)
    ax.text(0.015, 0.80, "eta_max 0.80", fontsize=8.0, color=STEEL, va="center")
    ax.plot([0.30], [0.565], "o", ms=12, mfc="none", mec=PLASMA, mew=2, zorder=5)
    ax.annotate("0.57 at the raw 0.30 spread\n(below the baseline)",
                xy=(0.30, 0.565), xytext=(0.35, 0.60), fontsize=8.0, color=PLASMA_INK,
                arrowprops=dict(arrowstyle="->", color=PLASMA_INK, lw=1.2))

    ax.set_xlim(0, 0.6)
    ax.set_ylim(0.2, 0.86)
    ax.set_xlabel("fractional beam energy spread sigma_E", fontsize=9.5, color=MUTED)
    ax.set_ylabel("extraction efficiency eta_TW", fontsize=9.5, color=MUTED)
    ax.set_title("Traveling-wave DEC: efficiency collapses on the raw spread (AG-CX-12)",
                 fontsize=10.2, color=INK, fontweight="bold", loc="left", pad=10)
    ax.text(0.99, 0.05, "eta_TW = 0.80 exp[ -sigma_E^2 / (8 x 0.18^2) ]",
            transform=ax.transAxes, fontsize=7.6, color=MUTED, ha="right", va="bottom")
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-071_fig3_twdec.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-071_fig3_twdec.svg"))
    plt.close(fig)


def fig4_powerbalance():
    rows = load("KFE-071_powerbalance.csv")
    comp = {r["kind"]: float(r["power_MWe"]) for r in rows}

    fig, ax = plt.subplots(figsize=(7.6, 4.0))
    # stacked gross bar: DEC-direct + thermal = gross
    ax.bar([0], [comp["direct"]], width=0.5, color=STEEL, zorder=3, label="DEC-direct 1903.8 MWe (54.1%)")
    ax.bar([0], [comp["thermal"]], width=0.5, bottom=[comp["direct"]], color=GOLD, zorder=3,
           label="thermal recovery 1618.2 MWe")
    ax.bar([1], [comp["recirc"]], width=0.5, color="#9aa6b6", zorder=3, label="recirculating input 2672.0 MWe")
    ax.text(0, comp["gross"] + 70, "gross 3522.0 MWe", fontsize=8.6, color=INK, ha="center", fontweight="bold")
    ax.text(1, comp["recirc"] + 70, "input 2672.0 MWe", fontsize=8.6, color=INK, ha="center")
    ax.text(0, comp["direct"] / 2, "1903.8", fontsize=8.0, color="#ffffff", ha="center", va="center")
    ax.text(0, comp["direct"] + comp["thermal"] / 2, "1618.2", fontsize=8.0, color="#1a1205", ha="center", va="center")
    # net annotation
    ax.annotate("", xy=(1.42, comp["gross"]), xytext=(1.42, comp["recirc"]),
                arrowprops=dict(arrowstyle="<->", color=GREEN, lw=1.6))
    ax.text(1.46, (comp["gross"] + comp["recirc"]) / 2, "net\n850 MWe", fontsize=8.6,
            color=GREEN, va="center", fontweight="bold")
    ax.axhline(comp["gross"], color=STEEL, lw=0.8, ls=":", zorder=1)

    ax.set_xticks([0, 1])
    ax.set_xticklabels(["gross electrical output", "recirculating input"])
    ax.set_ylim(0, 4100)
    ax.set_ylabel("power (MWe)", fontsize=9.5, color=MUTED)
    ax.set_title("Burner DEC power balance: Q_E 1.318, exhaust-to-electric 0.640 (BU-L1-A10)",
                 fontsize=10.0, color=INK, fontweight="bold", loc="left", pad=10)
    ax.legend(fontsize=7.6, loc="center", bbox_to_anchor=(0.52, 0.46), frameon=False)
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-071_fig4_powerbalance.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-071_fig4_powerbalance.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_spectrum()
    fig2_electrostatic()
    fig3_twdec()
    fig4_powerbalance()
    print("KFE-071 figures regenerated into ../figures/ (png + svg).")
