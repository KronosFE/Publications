#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-057 figure generator (Dec 2026 Edition, v2).

Regenerates the four package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-057_fig1_liquids.{png,svg}      from  KFE-057_liquids.csv
  Figure 2  KFE-057_fig2_permeation.{png,svg}   from  KFE-057_permeation.csv
  Figure 3  KFE-057_fig3_barriers.{png,svg}     from  KFE-057_barriers.csv
  Figure 4  KFE-057_fig4_divertor.{png,svg}     from  KFE-057_divertor.csv

Brand palette only: Kronos navy, gold, plasma-pink accent, a green for the
selected / clearing value. No gradients / glows / teal. Only dependency:
matplotlib.

Run:  python3 KFE-057_make_figures.py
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


def fig1_liquids():
    rows = load("KFE-057_liquids.csv")
    labels = [r["liquid"] for r in rows]
    adv = [float(r["retention_orders_vs_Sn"]) for r in rows]
    # colour: tin rejected (plasma-ink), PbLi coolant (gold), lithium selected (green)
    colors = {"tin (Sn)": PLASMA_INK, "lead-lithium (PbLi)": GOLD, "lithium (Li)": GREEN}
    bar_colors = [colors.get(l, STEEL) for l in labels]

    fig, ax = plt.subplots(figsize=(7.6, 4.0))
    x = list(range(len(adv)))
    ax.bar(x, adv, width=0.58, color=bar_colors, zorder=3)
    for xi, v in zip(x, adv):
        ax.text(xi, v + 0.12, ("%.1f" % v if v > 0 else "baseline"),
                ha="center", va="bottom", fontsize=9.2, color=INK, fontweight="bold")
    ax.text(2, 6.7 - 0.6, "selected", ha="center", va="top", fontsize=8.4, color="#eafff0", fontweight="bold")
    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=8.6)
    ax.set_ylim(0, 7.8)
    ax.set_ylabel("tritium-retention advantage over tin\n(decades of driving-pressure reduction)", fontsize=9.2, color=MUTED)
    ax.set_title("The plasma-facing liquid: lithium over tin (BR-SX-03)",
                 fontsize=10.6, color=INK, fontweight="bold", loc="left", pad=10)
    ax.text(0.015, 0.95, "lithium leads by about 6.7 orders and is the selected facing liquid;\nlead-lithium is retained as a coolant/breeder medium, not the facing liquid.",
            transform=ax.transAxes, fontsize=7.8, color=MUTED, va="top")
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-057_fig1_liquids.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-057_fig1_liquids.svg"))
    plt.close(fig)


def fig2_permeation():
    rows = load("KFE-057_permeation.csv")
    labels = [r["case"].replace(" (", "\n(") for r in rows]
    flux = [float(r["permeation_flux_T_m2_s"]) / 1e14 for r in rows]  # in 1e14 units
    inv = [r["inventory_label"] for r in rows]

    fig, ax = plt.subplots(figsize=(7.8, 4.1))
    x = list(range(len(flux)))
    colors = [GREEN] + [STEEL] * (len(flux) - 1)
    ax.bar(x, flux, width=0.56, color=colors, zorder=3)
    # diffusion-limited line phi*R_p/L_W = 6.00e14
    ax.axhline(6.00, color=GOLD, lw=1.3, ls="--", zorder=2)
    ax.text(1.5, 6.95, "all three isothermal cases: diffusion-limited 6.00e14  ($\\varphi R_p/L_W$)",
            ha="center", va="center", fontsize=8.0, color=GOLD, fontweight="bold")
    for xi, v, iv in zip(x, flux, inv):
        ax.text(xi, v + 0.12, "%.2fe14" % v, ha="center", va="bottom", fontsize=8.6,
                color=(GREEN if xi == 0 else STEEL), fontweight="bold")
        if iv:
            ax.text(xi, 0.28, iv, ha="center", va="bottom", fontsize=7.4, color="#eef1f6", rotation=0)
    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=7.6)
    ax.set_ylim(0, 7.5)
    ax.set_ylabel("steady permeation flux (10$^{14}$ T m$^{-2}$ s$^{-1}$)", fontsize=9.2, color=MUTED)
    ax.set_title("First-wall permeation is diffusion-limited and small (BR-L2-A25)",
                 fontsize=10.2, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-057_fig2_permeation.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-057_fig2_permeation.svg"))
    plt.close(fig)


def fig3_barriers():
    rows = load("KFE-057_barriers.csv")
    labels = [r["barrier"] for r in rows]
    prf = [float(r["PRF"]) for r in rows]
    committed = [r["committed"] == "yes" for r in rows]
    colors = [STEEL if c else LINE for c in committed]

    fig, ax = plt.subplots(figsize=(7.6, 4.1))
    x = list(range(len(prf)))
    ax.bar(x, prf, width=0.56, color=colors, zorder=3)
    ax.set_yscale("log")
    # standalone fuel-cycle requirement PRF ~ 2000
    ax.axhline(2000, color=PLASMA, lw=1.5, ls="--", zorder=2)
    ax.text(len(prf) - 0.5, 2300, "standalone fuel-cycle requirement  PRF ~ 2000 (BR-SX-17)",
            ha="right", va="bottom", fontsize=7.8, color=PLASMA_INK)
    for xi, v, c in zip(x, prf, committed):
        ax.text(xi, v * 1.12, ("~%d" % v if c else "below\n(illustrative)"), ha="center", va="bottom",
                fontsize=8.2, color=(STEEL if c else MUTED), fontweight=("bold" if c else "normal"))
    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=9.0)
    ax.set_ylim(8, 4000)
    ax.set_ylabel("permeation-reduction factor (PRF, log)", fontsize=9.2, color=MUTED)
    ax.set_title("The barrier ladder: oxides multiply the tungsten-limited resistance (BR-SX-03)",
                 fontsize=10.0, color=INK, fontweight="bold", loc="left", pad=10)
    ax.text(0.015, 0.14, "Al2O3 and Er2O3 are the measured barrier oxides; TiC and TiN rank below (illustrative placement).\nNo single oxide reaches PRF ~ 2000 alone, but stacked on the tungsten-limited baseline the combination clears it.",
            transform=ax.transAxes, fontsize=7.4, color=MUTED, va="bottom")
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-057_fig3_barriers.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-057_fig3_barriers.svg"))
    plt.close(fig)


def fig4_divertor():
    rows = load("KFE-057_divertor.csv")
    v = [float(r["film_velocity_m_s"]) for r in rows]
    q = [float(r["handled_heat_flux_MW_m2"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.6, 4.0))
    ax.plot(v, q, color=STEEL, marker="o", lw=2.4, zorder=3, label="flowing-lithium film divertor")
    for vi, qi in zip(v, q):
        ax.text(vi, qi + 0.18, "%.1f MW/m$^2$" % qi, ha="center", va="bottom", fontsize=8.6,
                color=STEEL, fontweight="bold")
    # vapour-shield self-limit annotation
    ax.axhline(8.0, color=PLASMA, lw=1.4, ls="--", zorder=2)
    ax.text(2.1, 8.08, "lithium vapour-shield self-limit ~869 C at 8 MW/m$^2$ (BR-CX-25)",
            ha="left", va="bottom", fontsize=7.8, color=PLASMA_INK)
    ax.set_xlim(1, 11)
    ax.set_ylim(0, 9.2)
    ax.set_xlabel("film velocity (m s$^{-1}$)", fontsize=9.4, color=MUTED)
    ax.set_ylabel("evaporation-limited handled heat flux (MW m$^{-2}$)", fontsize=9.2, color=MUTED)
    ax.set_title("The exhaust co-benefit: the same lithium carries the strike point (HX-16)",
                 fontsize=10.2, color=INK, fontweight="bold", loc="left", pad=10)
    ax.text(0.985, 0.06, "2.8, 4.9 and 6.7 MW/m$^2$ at 2, 5 and 10 m/s; suits the detached-operation regime the breeder runs.",
            transform=ax.transAxes, ha="right", fontsize=7.6, color=MUTED, va="bottom")
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-057_fig4_divertor.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-057_fig4_divertor.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_liquids()
    fig2_permeation()
    fig3_barriers()
    fig4_divertor()
    print("KFE-057 figures regenerated into ../figures/ (png + svg).")
