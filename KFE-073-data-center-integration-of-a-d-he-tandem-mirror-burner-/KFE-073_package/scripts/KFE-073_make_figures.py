#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-073 figure generator (Dec 2026 Edition, v2).

Regenerates the four package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-073_fig1_tieriv.{png,svg}       from  KFE-073_tier_iv.csv
  Figure 2  KFE-073_fig2_btm.{png,svg}          from  KFE-073_btm.csv
  Figure 3  KFE-073_fig3_pue.{png,svg}          from  KFE-073_pue_lever.csv
  Figure 4  KFE-073_fig4_wasteheat.{png,svg}    from  KFE-073_cop_model.csv + KFE-073_wasteheat.csv

Brand palette only: Kronos navy, gold/ochre, plasma-pink accent, a green for the
met / exported value, grey for the baseline. No gradients / glows / teal. Only
dependency: matplotlib.

Run:  python3 KFE-073_make_figures.py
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
GREY = "#9aa6b6"


def load(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _frame(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)


def fig1_tieriv():
    rows = load("KFE-073_tier_iv.csv")
    labels = ["%s\n%s h MTBF" % (r["config"], r["mtbf_h"]) for r in rows]
    p = [float(r["p_meet_tier_iv"]) for r in rows]
    colors = [GREY if r["outcome"] == "misses" else (STEEL if r["config"] == "N+2" else GREEN) for r in rows]

    fig, ax = plt.subplots(figsize=(7.4, 4.0))
    ax.axhspan(0.5, 1.0, color="#eef3ec", zorder=0)
    ax.text(len(rows) - 1, 0.97, "meets the service level", ha="right", va="top", fontsize=8, color=GREEN)
    bars = ax.bar(range(len(rows)), p, width=0.56, color=colors, zorder=3)
    for xi, (pi, r) in enumerate(zip(p, rows)):
        ax.text(xi, pi + 0.02, "%.2f" % pi, ha="center", fontsize=11, color=INK, fontweight="bold")
        if r["outcome"] == "misses":
            ax.text(xi, 0.04, "misses", ha="center", fontsize=8, color=GREY)
    ax.set_xticks(range(len(rows)))
    ax.set_xticklabels(labels)
    ax.set_ylim(0, 1.0)
    ax.set_ylabel("P(meet Tier-IV, 99.995%)", fontsize=9.5, color=MUTED)
    ax.set_title("Tier-IV attainment: the baseline fleet misses, the two levers clear it (MV-CX-22)",
                 fontsize=10.0, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-073_fig1_tieriv.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-073_fig1_tieriv.svg"))
    plt.close(fig)


def fig2_btm():
    rows = load("KFE-073_btm.csv")
    paths = [r["path"] for r in rows]
    avail = [float(r["delivered_availability_pct"]) for r in rows]
    ttp = [float(r["time_to_power_months"]) for r in rows]
    cols = [GREY, STEEL]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.8, 3.9))
    ax1.bar(range(2), avail, width=0.55, color=cols, zorder=3)
    for xi, v in enumerate(avail):
        ax1.text(xi, v + 0.2, "%.1f" % v, ha="center", fontsize=11, color=INK, fontweight="bold")
    ax1.set_ylim(88, 100)
    ax1.set_xticks(range(2)); ax1.set_xticklabels(paths, fontsize=8.5)
    ax1.set_ylabel("delivered availability (%)", fontsize=9.5, color=MUTED)
    ax1.set_title("+6.3 points behind the meter", fontsize=9.5, color=INK, fontweight="bold", loc="left")
    _frame(ax1)

    ax2.bar(range(2), ttp, width=0.55, color=[GREY, GREEN], zorder=3)
    for xi, v in enumerate(ttp):
        ax2.text(xi, v + 1.2, "%d" % v, ha="center", fontsize=11, color=INK, fontweight="bold")
    ax2.set_ylim(0, 90)
    ax2.set_xticks(range(2)); ax2.set_xticklabels(paths, fontsize=8.5)
    ax2.set_ylabel("time to power (months)", fontsize=9.5, color=MUTED)
    ax2.set_title("30 vs 78 months (queue skipped)", fontsize=9.5, color=INK, fontweight="bold", loc="left")
    _frame(ax2)

    fig.suptitle("Behind-the-meter versus grid-tied dispatch (MV-CX-18)",
                 fontsize=10.2, color=INK, fontweight="bold", x=0.02, ha="left")
    fig.tight_layout(rect=(0, 0, 1, 0.95))
    fig.savefig(os.path.join(FIG, "KFE-073_fig2_btm.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-073_fig2_btm.svg"))
    plt.close(fig)


def fig3_pue():
    rows = load("KFE-073_pue_lever.csv")
    labels = [r["lever"].replace(" ", "\n", 1) for r in rows]
    running = [float(r["running_pue"]) for r in rows]
    delta = [float(r["delta_pue"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.8, 4.2))
    # baseline bar
    ax.bar(0, running[0] - 1.0, bottom=1.0, width=0.6, color=GREY, zorder=3)
    ax.text(0, running[0] + 0.004, "%.2f" % running[0], ha="center", fontsize=10, color=MUTED, fontweight="bold")
    # waterfall steps
    for i in range(1, len(rows)):
        top = running[i - 1]
        bot = running[i]
        ax.bar(i, top - bot, bottom=bot, width=0.6, color=STEEL, zorder=3)
        ax.text(i, top + 0.004, "%.2f" % delta[i], ha="center", fontsize=8.5, color=STEEL)
        ax.plot([i - 1 + 0.3, i - 0.3], [top, top], color="#c9d2e0", lw=0.8, zorder=2)
    # final marker
    ax.axhline(running[-1], color=GREEN, lw=1.2, ls="--", zorder=1)
    ax.text(len(rows) - 0.4, running[-1] - 0.012, "final PUE %.2f" % running[-1], ha="right", fontsize=9,
            color=GREEN, fontweight="bold")
    ax.axhline(0.92 + 0.0, color=PLASMA, lw=0, ls=":")  # (ERE annotated in caption)
    ax.text(len(rows) - 1, 1.012, "ERE = PUE - ERF = 1.17 - 0.25 = 0.92", ha="right", fontsize=8.5, color=PLASMA_INK)

    ax.set_xticks(range(len(rows)))
    ax.set_xticklabels(["baseline", "DC-native", "liquid\ncooling", "absorption", "aux /\nlighting"], fontsize=8)
    ax.set_ylim(1.0, 1.40)
    ax.set_ylabel("PUE", fontsize=9.5, color=MUTED)
    ax.set_title("The PUE pathway: four composing levers, 1.35 to 1.17 (MV-CX-14)",
                 fontsize=10.2, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-073_fig3_pue.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-073_fig3_pue.svg"))
    plt.close(fig)


def fig4_wasteheat():
    cop = load("KFE-073_cop_model.csv")
    tc = [float(r["T_c_C"]) for r in cop]
    hp = [float(r["COP_HP"]) for r in cop]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.8, 3.9))
    # left: electric cooling cut 16.7 -> 1.5
    ax1.bar([0, 1], [16.7, 1.5], width=0.55, color=[GREY, GREEN], zorder=3)
    ax1.text(0, 17.0, "16.7", ha="center", fontsize=11, color=INK, fontweight="bold")
    ax1.text(1, 1.9, "1.5", ha="center", fontsize=11, color=GREEN, fontweight="bold")
    ax1.text(0.5, 9.5, "91% cut", ha="center", fontsize=9.5, color=PLASMA_INK, fontweight="bold")
    ax1.set_xticks([0, 1]); ax1.set_xticklabels(["vapour-\ncompression", "absorption"], fontsize=8.5)
    ax1.set_ylim(0, 19)
    ax1.set_ylabel("electric cooling load (MWe)", fontsize=9.5, color=MUTED)
    ax1.set_title("Cooling for almost no electricity (MV-CX-12)", fontsize=9.3, color=INK, fontweight="bold", loc="left")
    _frame(ax1)

    # right: COP vs capture temperature
    ax2.plot(tc, hp, "-", color=STEEL, lw=2.2, zorder=3)
    ax2.axvspan(24, 35, color="#eef3ec", zorder=0)
    ax2.text(29.5, max(hp) * 0.9, "air\nlow COP", ha="center", fontsize=7.5, color=MUTED)
    # mark the 55 C practical point
    ax2.plot([55], [8.7], "o", ms=11, mfc="none", mec=PLASMA, mew=2, zorder=5)
    ax2.text(55, 8.7 + 1.6, "direct-liquid 55 C\nCOP 8.7, ERF ~1.0", ha="center", fontsize=7.8, color=PLASMA_INK,
             fontweight="bold")
    ax2.set_xlabel("capture temperature T_c (C)", fontsize=9.5, color=MUTED)
    ax2.set_ylabel("heat-pump COP", fontsize=9.5, color=MUTED)
    ax2.set_title("The capture temperature governs reuse (MV-CX-13)", fontsize=9.3, color=INK, fontweight="bold",
                  loc="left")
    _frame(ax2)

    fig.suptitle("Waste heat: cooling cut, useful heat exported",
                 fontsize=10.2, color=INK, fontweight="bold", x=0.02, ha="left")
    fig.tight_layout(rect=(0, 0, 1, 0.95))
    fig.savefig(os.path.join(FIG, "KFE-073_fig4_wasteheat.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-073_fig4_wasteheat.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_tieriv()
    fig2_btm()
    fig3_pue()
    fig4_wasteheat()
    print("KFE-073 figures regenerated into ../figures/ (png + svg).")
