#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-110 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-110_fig1_budget.{png,svg}         from  KFE-110_current_budget.csv + KFE-110_power_ledger.csv
  Figure 2  KFE-110_fig2_cd_efficiency.{png,svg}  from  KFE-110_cd_efficiency.csv
  Figure 3  KFE-110_fig3_radiation.{png,svg}      from  KFE-110_radiation.csv

Brand palette only: Kronos navy, steel, gold/ochre, a green for the retained /
in-budget value, plasma-pink accent. No gradients / glows / teal. Only
dependency: matplotlib.

Run:  python3 KFE-110_make_figures.py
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


def _save(fig, stem):
    fig.savefig(os.path.join(FIG, stem + ".png"), dpi=200, bbox_inches="tight")
    fig.savefig(os.path.join(FIG, stem + ".svg"), bbox_inches="tight")
    plt.close(fig)


def fig1_budget():
    cur = {r["component"]: float(r["value_MA"]) for r in load("KFE-110_current_budget.csv")}
    pw = load("KFE-110_power_ledger.csv")

    fig, (axc, axp) = plt.subplots(1, 2, figsize=(7.6, 4.3),
                                   gridspec_kw={"width_ratios": [1, 1.5]})

    # --- left: stacked current budget ---
    boot = cur["bootstrap seed"]
    driv = cur["externally driven"]
    axc.bar([0], [boot], width=0.5, color=GREEN, zorder=3, label="bootstrap seed")
    axc.bar([0], [driv], bottom=[boot], width=0.5, color=STEEL, zorder=3,
            label="externally driven")
    axc.text(0, boot / 2, "1.50 MA", ha="center", va="center", color="#fff",
             fontsize=8.5, fontweight="bold")
    axc.text(0, boot + driv / 2, "8.16 MA", ha="center", va="center", color="#fff",
             fontsize=9, fontweight="bold")
    axc.text(0, boot + driv + 0.22, "I_p 9.66 MA", ha="center", va="bottom",
             color=INK, fontsize=9, fontweight="bold")
    axc.set_xticks([0]); axc.set_xticklabels(["current\nbudget"], fontsize=8.4)
    axc.set_ylabel("plasma current, MA", color=INK)
    axc.set_ylim(0, 11)
    axc.set_title("Non-inductive current budget", color=INK, fontsize=10.5, loc="left")
    axc.legend(frameon=False, fontsize=7.8, loc="upper left")
    _frame(axc)

    # --- right: power ledger ---
    labels = [r["quantity"] for r in pw]
    vals = [float(r["value_MW"]) for r in pw]
    cmap = {"fusion": GOLD, "heating": GREEN, "drive": STEEL}
    colors = [cmap.get(r["kind"], STEEL) for r in pw]
    x = range(len(vals))
    axp.bar(x, vals, width=0.64, color=colors, zorder=3)
    for i, v in enumerate(vals):
        axp.text(i, v + 2.5, f"{v:g} MW", ha="center", va="bottom", fontsize=8.2,
                 color=INK, fontweight="bold")
    short = ["fusion\n85.04", "gain heating\n27.6", "drive P_CD\n118.5"]
    axp.set_xticks(list(x)); axp.set_xticklabels(short, fontsize=8.1)
    axp.set_ylabel("power, MW", color=INK)
    axp.set_ylim(0, 150)
    axp.set_title("Power ledger: drive dominates (subcritical by design)",
                  color=INK, fontsize=10.5, loc="left")
    axp.text(0.98, 0.93, "no economic quantity shown", transform=axp.transAxes,
             ha="right", va="top", fontsize=7.6, color=MUTED, style="italic")
    _frame(axp)

    fig.tight_layout()
    _save(fig, "KFE-110_fig1_budget")


def fig2_cd_efficiency():
    rows = load("KFE-110_cd_efficiency.csv")
    g = [float(r["gamma_CD"]) for r in rows]
    p = [float(r["P_CD_MW"]) for r in rows]

    # analytic inverse curve P_CD = C / gamma, C = n_e20 * R_0 * I_CD = 4.00 * 1.20 * 8.16
    C = 4.00 * 1.20 * 8.16
    gg = [0.18 + 0.004 * i for i in range(int((0.42 - 0.18) / 0.004) + 1)]
    pp = [C / x for x in gg]

    fig, ax = plt.subplots(figsize=(7.2, 4.3))
    ax.axvspan(0.20, 0.40, color="#eef3ec", zorder=0)
    ax.text(0.205, 190, "physical band 0.20 to 0.40", fontsize=8, color=GREEN, va="top")
    ax.plot(gg, pp, "-", color=STEEL, lw=2.3, zorder=3)
    ax.plot([0.331], [118.5], "o", color=PLASMA_INK, ms=9, zorder=4)
    ax.annotate("design duty\ngamma_CD 0.331\nP_CD 118.5 MW", (0.331, 118.5),
                xytext=(0.355, 165), fontsize=8.4, color=PLASMA_INK,
                arrowprops=dict(arrowstyle="->", color=PLASMA_INK, lw=1.0))
    ax.axhline(27.6, color=GOLD, lw=1.3, ls="--", zorder=2)
    ax.text(0.405, 31, "gain-basis heating 27.6 MW", fontsize=8, color="#8a6a1e",
            ha="right", va="bottom")
    ax.set_xlabel("normalized current-drive efficiency  gamma_CD", color=INK)
    ax.set_ylabel("injected drive power  P_CD, MW", color=INK)
    ax.set_title("Drive efficiency is the lever: P_CD scales inversely with gamma_CD",
                 color=INK, fontsize=10.8, loc="left")
    ax.set_xlim(0.18, 0.42)
    ax.set_ylim(0, 210)
    _frame(ax)
    _save(fig, "KFE-110_fig2_cd_efficiency")


def fig3_radiation():
    rows = {r["species"]: r for r in load("KFE-110_radiation.csv")}
    species = ["argon", "tungsten"]
    lz = [float(rows[s]["L_Z_W_m3"]) for s in species]
    colors = [GOLD, PLASMA_INK]

    fig, ax = plt.subplots(figsize=(7.2, 4.3))
    x = range(len(species))
    ax.bar(x, lz, width=0.5, color=colors, zorder=3)
    ax.set_yscale("log")
    for i, v in enumerate(lz):
        ax.text(i, v * 1.25, f"{v:.3g} W m^3", ha="center", va="bottom",
                fontsize=8.6, color=INK, fontweight="bold")
    ax.annotate("", xy=(1, 5.7e-32), xytext=(1, 1.45e-33),
                arrowprops=dict(arrowstyle="<->", color=GREEN, lw=1.4))
    ax.text(1.06, 7e-33, "x39", fontsize=11, color=GREEN, fontweight="bold", va="center")
    ax.set_xticks(list(x))
    ax.set_xticklabels(["argon\n(reference seed)", "tungsten\n(wall sputter)"], fontsize=8.6)
    ax.set_ylabel("cooling function  L_Z(15 keV), W m^3", color=INK)
    ax.set_ylim(5e-34, 2e-31)
    ax.set_title("Impurity-radiation budget: tungsten tolerance 0.19 MW per ppm",
                 color=INK, fontsize=10.8, loc="left")
    ax.text(0.02, 0.04, "core-purity limit scheduled by the impurity-transport controller",
            transform=ax.transAxes, fontsize=7.8, color=MUTED, style="italic")
    _frame(ax)
    _save(fig, "KFE-110_fig3_radiation")


def main():
    os.makedirs(FIG, exist_ok=True)
    fig1_budget()
    fig2_cd_efficiency()
    fig3_radiation()
    print("KFE-110: figures regenerated into", os.path.relpath(FIG))


if __name__ == "__main__":
    main()
