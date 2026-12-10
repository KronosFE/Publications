#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-050 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-050_fig1_margins.{png,svg}   from  KFE-050_margins.csv
  Figure 2  KFE-050_fig2_thermal.{png,svg}   from  KFE-050_channel_map.csv
  Figure 3  KFE-050_fig3_fatigue.{png,svg}   from  KFE-050_fatigue.csv

Brand palette only: Kronos navy, gold, plasma-pink accent. No gradients / glows / teal.
Only dependency: matplotlib.

Run:  python3 KFE-050_make_figures.py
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
PINK_INK = "#9b2f6e"
INK = "#1b2431"
MUTED = "#5a6472"
GREY = "#9aa6b6"
WASH = "#f1ecf6"

INV2 = r"$^{-2}$"
PERFPY = r" %/fpy"


def load(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def fig1_margins():
    rows = load("KFE-050_margins.csv")
    labels = [r["mode"] for r in rows]
    util = [float(r["utilisation"]) for r in rows]
    # colour: life-limiter steel, thermomechanical gold, subdominant grey
    roles = [r["role"] for r in rows]
    cols = []
    for rr in roles:
        if rr == "life-limiter":
            cols.append(STEEL)
        elif rr == "thermomechanical":
            cols.append(GOLD)
        else:
            cols.append(GREY)

    fig, ax = plt.subplots(figsize=(8.6, 4.3))
    ypos = list(range(len(util)))[::-1]
    for y, v, c in zip(ypos, util, cols):
        ax.barh(y, v, height=0.6, color=c, zorder=3)
    ax.set_xscale("log")
    ax.set_xlim(1e-6, 2.4)
    ax.axvline(1.0, color=PLASMA, lw=1.8, ls="--", zorder=4)
    ax.text(1.0, max(ypos) + 0.2, "allowable-limit line = 1", color=PINK_INK,
            fontsize=8.6, ha="right", va="bottom", fontweight="bold")
    ax.set_yticks(ypos)
    ax.set_yticklabels(labels, fontsize=8.6)
    valfmt = ["binds", "0.94", "0.10", "0.024", "0.017", "3 x 10$^{-6}$"]
    for y, v, n in zip(ypos, util, valfmt):
        xoff = min(v * 1.5, 1.25) if v > 2e-6 else v * 2.4
        ax.text(xoff, y, n, va="center", fontsize=8.6,
                color=PINK_INK if n == "binds" else MUTED, fontweight="bold" if n == "binds" else "normal")
    ax.set_xlabel("fraction of the allowable limit reached (log scale)", fontsize=9.5, color=MUTED)
    ax.set_title("Plasma-facing-component lifetime-mode utilisation",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.text(0.0, -0.20, "Bulk displacement damage binds and sets the scheduled-replacement cadence; fatigue, swelling, erosion and structural temperature carry margin (BR-L1-A13, BR-SX-15, QS-12, BR-L2-A26, AG-CX-27).",
            fontsize=7.0, color=MUTED, transform=ax.get_xaxis_transform())
    fig.subplots_adjust(left=0.295, right=0.975, bottom=0.185, top=0.9)
    fig.savefig(os.path.join(FIG, "KFE-050_fig1_margins.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-050_fig1_margins.svg"))
    plt.close(fig)


def fig2_thermal():
    rows = load("KFE-050_channel_map.csv")
    depth = [float(r["channel_depth_mm"]) for r in rows]
    li = [float(r["li_peak_C"]) for r in rows]
    hcpb = [float(r["hcpb_peak_C"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.6, 4.2))
    ax.axhline(550, color=PLASMA, lw=1.8, ls="--", zorder=4)
    ax.text(10, 553, "RAFM limit 550 " + u"°" + "C", color=PINK_INK, fontsize=8.6,
            ha="right", va="bottom", fontweight="bold")
    ax.plot(depth, hcpb, "--", color=GOLD, lw=2.4, zorder=3,
            label="He-cooled HCPB (rejected)")
    ax.plot(depth, li, "-", color=STEEL, lw=2.8, zorder=4,
            label="self-cooled lithium")
    ax.plot(6, 516, "o", color=PLASMA, ms=9, zorder=5)
    ax.annotate("design point\n516 " + u"°" + "C at 6 mm (34 " + u"°" + "C margin)", (6, 516),
                textcoords="offset points", xytext=(10, -34), color=PINK_INK, fontsize=8.4, fontweight="bold")
    ax.plot(6, 712, "o", color=GOLD, ms=8, zorder=5)
    ax.annotate("712 " + u"°" + "C (overruns)", (6, 712), textcoords="offset points",
                xytext=(8, 6), color="#8a5a12", fontsize=8.4)
    ax.set_xlim(2, 10)
    ax.set_ylim(420, 820)
    ax.set_xlabel("first-wall coolant channel depth (mm)", fontsize=9.5, color=MUTED)
    ax.set_ylabel("peak RAFM structural temperature (" + u"°" + "C)", fontsize=9.5, color=MUTED)
    ax.set_title("Coolant down-select: peak structural temperature vs channel depth",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.legend(loc="upper left", fontsize=8.6, frameon=False)
    ax.text(0.0, -0.20, "The thermal design selects the coolant and channel geometry; the lithium wall passes with a 34 " + u"°" + "C margin at <= 6 mm channel depth (BR-SX-15).",
            fontsize=7.0, color=MUTED, transform=ax.get_xaxis_transform())
    fig.subplots_adjust(left=0.125, right=0.975, bottom=0.175, top=0.9)
    fig.savefig(os.path.join(FIG, "KFE-050_fig2_thermal.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-050_fig2_thermal.svg"))
    plt.close(fig)


def fig3_fatigue():
    rows = load("KFE-050_fatigue.csv")
    cx = [float(r["reversals_2Nf"]) for r in rows if r["kind"] == "curve"]
    cy = [float(r["strain_amp"]) for r in rows if r["kind"] == "curve"]
    marks = [r for r in rows if r["kind"] == "marker"]

    fig, ax = plt.subplots(figsize=(7.8, 4.3))
    ax.plot(cx, cy, "-", color=STEEL, lw=2.8, zorder=3, label="RAFM strain-life (Coffin-Manson-Basquin)")
    # two design load classes, labelled in the open lower-left with leader lines
    label_pos = {"marker": [(3.0e2, 0.00300), (3.0e2, 0.00255)]}
    txts = [
        "demountable joint: N$_f$ = 1.09 x 10$^{6}$ cyc (5434x the 200-mate duty)",
        "pulsed thermal cycle: cumulative Miner damage D = 3 x 10$^{-6}$",
    ]
    styles = [(PLASMA, "o", PINK_INK), (GOLD, "s", "#8a5a12")]
    for (col, mk, tc), m, tpos, tx in zip(styles, marks, label_pos["marker"], txts):
        x = float(m["reversals_2Nf"]); y = float(m["strain_amp"])
        ax.plot(x, y, mk, color=col, ms=10, zorder=5)
        ax.annotate(tx, xy=(x, y), xytext=tpos, ha="left", va="center",
                    color=tc, fontsize=8.0, fontweight="bold",
                    arrowprops=dict(arrowstyle="-", color=col, lw=1.0, alpha=0.8))
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlim(80, 2e8)
    ax.set_ylim(0.0021, 0.04)
    ax.set_xlabel("reversals to failure  2N$_f$", fontsize=9.5, color=MUTED)
    ax.set_ylabel("total strain amplitude  " + r"$\Delta\varepsilon_t/2$", fontsize=9.5, color=MUTED)
    ax.set_title("Fatigue strain-life and the two design load classes",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.legend(loc="upper right", fontsize=8.6, frameon=False)
    ax.text(0.0, -0.20, "Pulsed-cycle Miner damage D = 3 x 10" + r"$^{-6}$" + " and a demount-joint life 5434x the 200-mate duty: operation is not fatigue-limited (QS-12).",
            fontsize=7.0, color=MUTED, transform=ax.get_xaxis_transform())
    fig.subplots_adjust(left=0.115, right=0.975, bottom=0.175, top=0.9)
    fig.savefig(os.path.join(FIG, "KFE-050_fig3_fatigue.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-050_fig3_fatigue.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_margins()
    fig2_thermal()
    fig3_fatigue()
    print("KFE-050 figures regenerated into ../figures/ (png + svg).")
