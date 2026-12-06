#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-109 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-109_fig1_power.{png,svg}   from  KFE-109_power.csv
  Figure 2  KFE-109_fig2_decay.{png,svg}   from  KFE-109_decay.csv
  Figure 3  KFE-109_fig3_cryo.{png,svg}    from  KFE-109_penalty.csv + KFE-109_magnets.csv

Brand palette only: Kronos navy, steel, gold/ochre, a green for the in-target /
retained value, plasma-pink accent, a violet for the separate burner device. No
gradients / glows / teal. Only dependency: matplotlib.

Run:  python3 KFE-109_make_figures.py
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
VIOLET = "#5a3b78"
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


def fig1_power():
    rows = {r["quantity"]: r for r in load("KFE-109_power.csv")}
    p_fus = float(rows["fusion power"]["value"])
    p_n = float(rows["neutron power"]["value"])
    p_chg = float(rows["charged-particle power"]["value"])
    p_th = float(rows["blanket thermal power"]["value"])
    mdot = float(rows["coolant mass flow"]["value"])

    fig, ax = plt.subplots(figsize=(7.50, 4.20))
    # row 1: fusion power
    ax.barh(2, p_fus, color=STEEL, height=0.6, zorder=3)
    ax.text(p_fus / 2, 2, f"P_fus {p_fus:g} MW", ha="center", va="center",
            color="#fff", fontsize=9.5, fontweight="bold")
    # row 1b: split (neutrons + charged)
    ax.barh(1, p_n, color="#4a6ea0", height=0.6, zorder=3)
    ax.barh(1, p_chg, left=p_n, color=GOLD, height=0.6, zorder=3)
    ax.text(p_n / 2, 1, f"neutrons {p_n:g}", ha="center", va="center",
            color="#fff", fontsize=9)
    ax.text(p_n + p_chg / 2, 1, f"chg {p_chg:g}", ha="center", va="center",
            color="#fff", fontsize=8)
    # row 0: thermal power
    ax.barh(0, p_th, color=GREEN, height=0.6, zorder=3)
    ax.text(p_th / 2, 0, f"P_th {p_th:g} MW (x M_n 1.15)", ha="center",
            va="center", color="#fff", fontsize=9.5, fontweight="bold")
    ax.set_yticks([2, 1, 0])
    ax.set_yticklabels(["fusion", "split", "blanket"], fontsize=9)
    ax.set_xlabel("power, MW", color=INK)
    ax.set_xlim(0, 105)
    ax.set_title(f"Breeder power balance: {p_th:g} MW blanket load, {mdot:g} kg/s He at dT 200 K",
                 color=INK, fontsize=11, loc="left")
    _frame(ax)
    _save(fig, "KFE-109_fig1_power")


def fig2_decay():
    rows = load("KFE-109_decay.csv")
    t = [float(r["time_s"]) for r in rows]
    pd = [float(r["P_d_MW"]) for r in rows]
    teq = [float(r["T_eq_C"]) for r in rows]
    ceiling = float(rows[0]["ceiling_C"])

    fig, ax = plt.subplots(figsize=(7.50, 4.32))
    ax.set_xscale("log")
    ax.plot(t, pd, "--o", color=STEEL, lw=2.2, ms=5, zorder=3,
            label="decay heat P_d (MW)")
    ax.set_xlabel("time after shutdown (s)", color=INK)
    ax.set_ylabel("decay heat, MW", color=STEEL)
    ax.tick_params(axis="y", colors=STEEL)
    ax.set_ylim(0, 1.05)
    ax.annotate("0.95 MW (1 s)", (t[0], pd[0]), xytext=(2.2, 0.86),
                fontsize=8.5, color=STEEL)
    ax.annotate("95 kW (1 day)", (t[-1], pd[-1]), xytext=(9000, 0.20),
                fontsize=8.5, color=STEEL)

    ax2 = ax.twinx()
    ax2.plot(t, teq, "-o", color=GOLD, lw=2.4, ms=5, zorder=4,
             label="wall temperature T_eq (C)")
    ax2.axhline(ceiling, color=LINE, lw=1.3, ls="--", zorder=2)
    ax2.text(1.1, ceiling + 8, f"~{ceiling:g} C sub-damage ceiling",
             fontsize=8, color=MUTED, va="bottom")
    ax2.plot([t[0]], [teq[0]], "o", color=PLASMA_INK, ms=8, zorder=5)
    ax2.plot([t[-1]], [teq[-1]], "o", color=GREEN, ms=8, zorder=5)
    ax2.set_ylabel("wall temperature, C", color=GOLD)
    ax2.tick_params(axis="y", colors=GOLD)
    ax2.set_ylim(0, 1000)
    ax.set_title("Passive decay-heat rejection: wall temperature stays below the ceiling",
                 color=INK, fontsize=11, loc="left")
    _frame(ax)
    for s in ("top",):
        ax2.spines[s].set_visible(False)
    _save(fig, "KFE-109_fig2_decay")


def fig3_cryo():
    pen = load("KFE-109_penalty.csv")
    tc = [float(r["T_c_K"]) for r in pen]
    plant = [float(r["wpw_plant"]) for r in pen]
    ideal = [float(r["wpw_ideal"]) for r in pen]
    mags = load("KFE-109_magnets.csv")

    fig, (axa, axb) = plt.subplots(1, 2, figsize=(7.60, 3.90),
                                   gridspec_kw={"width_ratios": [1.1, 1]})
    # (a) refrigeration penalty
    axa.plot(tc, plant, "-o", color=STEEL, lw=2.3, ms=5, zorder=3,
             label="plant (30% Carnot)")
    axa.plot(tc, ideal, "--", color=LINE, lw=1.6, zorder=2, label="ideal Carnot")
    axa.plot([tc[0]], [plant[0]], "o", color=PLASMA_INK, ms=8, zorder=4)
    axa.annotate("~219 W/W at 4.5 K", (tc[0], plant[0]), xytext=(14, 190),
                 fontsize=8.5, color=PLASMA_INK,
                 arrowprops=dict(arrowstyle="->", color=PLASMA_INK, lw=1.0))
    axa.set_xlabel("cold-end temperature, K", color=INK)
    axa.set_ylabel("W per W lifted", color=INK)
    axa.set_title("(a) refrigeration penalty", color=INK, fontsize=10, loc="left")
    axa.legend(frameon=False, fontsize=8)
    _frame(axa)

    # (b) two distinct magnets
    names = [f"{m['magnet']}\n{float(m['field_T']):g} T\n({m['machine']})" for m in mags]
    margins = [float(m["margin_K"]) for m in mags]
    colors = [STEEL, VIOLET]
    bars = axb.bar(range(len(mags)), margins, color=colors, width=0.6, zorder=3)
    for i, m in enumerate(mags):
        axb.text(i, margins[i] + 1.2, f"{margins[i]:g} K", ha="center",
                 va="bottom", fontsize=9, color=INK, fontweight="bold")
        axb.text(i, margins[i] / 2, f"load {m['load_fraction']}", ha="center",
                 va="center", fontsize=8, color="#fff")
    axb.set_xticks(range(len(mags)))
    axb.set_xticklabels(names, fontsize=8)
    axb.set_ylabel("temperature margin, K", color=INK)
    axb.set_ylim(0, 60)
    axb.set_title("(b) two distinct magnets", color=INK, fontsize=10, loc="left")
    _frame(axb)
    fig.tight_layout()
    _save(fig, "KFE-109_fig3_cryo")


def main():
    os.makedirs(FIG, exist_ok=True)
    fig1_power()
    fig2_decay()
    fig3_cryo()
    print("KFE-109: figures regenerated into", os.path.relpath(FIG))


if __name__ == "__main__":
    main()
