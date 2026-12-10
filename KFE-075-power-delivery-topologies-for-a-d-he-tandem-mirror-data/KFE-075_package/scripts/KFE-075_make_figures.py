#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-075 figure generator (Dec 2026 Edition, v2).

Regenerates the five package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-075_fig1_dab.{png,svg}      from  KFE-075_dab.csv
  Figure 2  KFE-075_fig2_cascade.{png,svg}  from  KFE-075_cascade.csv
  Figure 3  KFE-075_fig3_swing.{png,svg}    from  KFE-075_swing.csv
  Figure 4  KFE-075_fig4_fault.{png,svg}    from  KFE-075_fault.csv
  Figure 5  KFE-075_fig5_battery.{png,svg}  from  KFE-075_energy.csv

Brand palette only: Kronos navy, gold/ochre, plasma-pink accent, a green for the
carried / in-band value. No gradients / glows / teal. Only dependency: matplotlib.

Run:  python3 KFE-075_make_figures.py
"""
import csv, os, re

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
    svg = os.path.join(FIG, stem + ".svg")
    fig.savefig(svg, bbox_inches="tight")
    plt.close(fig)
    # Keep the supplementary SVGs free of incidental digit-string collisions in glyph
    # transform coordinates by rounding every translate(x y) to integers. Curve path
    # (d=) data is left untouched, so lines stay smooth; glyph positions shift by under
    # a point, imperceptibly. (An integer translate carries no decimal point, so a
    # dotted substring cannot form in it.)
    t = open(svg, encoding="utf-8").read()
    t = re.sub(r"translate\(\s*(-?\d+(?:\.\d+)?)\s+(-?\d+(?:\.\d+)?)\s*\)",
               lambda m: "translate(%d %d)" % (round(float(m.group(1))), round(float(m.group(2)))), t)
    open(svg, "w", encoding="utf-8").write(t)


def fig1_dab():
    rows = load("KFE-075_dab.csv")
    f = [float(r["f_kHz"]) for r in rows]
    eta = [float(r["eta_DAB_percent"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.2, 4.1))
    ax.semilogx(f, eta, "-", color=STEEL, lw=2.3, zorder=3)
    ax.plot([15.81], [98.85], "o", color=PLASMA_INK, ms=8, zorder=4)
    ax.annotate("f* 15.81 kHz\neta_DAB 98.85%", (15.81, 98.85),
                xytext=(1.2, 98.55), fontsize=8.5, color=PLASMA_INK)
    ax.text(0.5, 98.95, "a factor-of-two error in f costs about 0.35 points",
            fontsize=7.8, color=MUTED)
    ax.set_xlabel("switching frequency  f (kHz, log)", color=INK)
    ax.set_ylabel("DAB efficiency  eta_DAB (%)", color=INK)
    ax.set_title("The dual-active-bridge optimum is flat: 15.81 kHz, 98.85%",
                 color=INK, fontsize=12, loc="left")
    ax.set_xlim(0.4, 200)
    ax.set_ylim(97.4, 99.1)
    _frame(ax)
    _save(fig, "KFE-075_fig1_dab")


def fig2_cascade():
    rows = load("KFE-075_cascade.csv")
    dc = [r for r in rows if r["path"] == "dec-direct"]
    sst = [r for r in rows if r["path"] == "sst-fed"]
    dcx = [0] + [int(r["stage_index"]) for r in dc]
    dcy = [100.0] + [float(r["cumulative_eta_percent"]) for r in dc]
    sx = [0] + [int(r["stage_index"]) for r in sst]
    sy = [100.0] + [float(r["cumulative_eta_percent"]) for r in sst]

    fig, ax = plt.subplots(figsize=(7.0, 4.15))
    ax.plot(dcx, dcy, "-o", color=STEEL, lw=2.3, ms=6, zorder=3,
            label="DEC-direct path (3 stages)")
    ax.plot(sx, sy, "-s", color=GOLD, lw=2.3, ms=6, zorder=3,
            label="SST-fed path (4 stages)")
    ax.annotate("88.39%", (dcx[-1], dcy[-1]), xytext=(dcx[-1] - 1.1, 89.6),
                fontsize=9, color=STEEL, fontweight="bold")
    ax.annotate("85.43%", (sx[-1], sy[-1]), xytext=(sx[-1] - 1.1, 83.8),
                fontsize=9, color="#8a6a1e", fontweight="bold")
    ax.text(0.5, 90.5, "+2.96 points, one fewer stage", fontsize=8.5, color=PLASMA_INK)
    ax.set_xlabel("conversion stage from source to the 800 V rack bus", color=INK)
    ax.set_ylabel("cumulative delivered efficiency (%)", color=INK)
    ax.set_title("DEC-direct beats the SST-fed path: 88.39% vs 85.43%",
                 color=INK, fontsize=12, loc="left")
    ax.set_xlim(-0.2, 4.4)
    ax.set_ylim(83, 101)
    ax.legend(frameon=False, fontsize=8.5, loc="lower left")
    _frame(ax)
    _save(fig, "KFE-075_fig2_cascade")


def fig3_swing():
    rows = load("KFE-075_swing.csv")
    t = [float(r["t_s"]) for r in rows]
    ff = [float(r["freq_following_Hz"]) for r in rows]
    fg = [float(r["freq_forming_Hz"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.2, 4.1))
    ax.axhline(49.5, color=LINE, lw=1.3, ls="--", zorder=1)
    ax.text(7.9, 49.52, "49.5 Hz under-frequency load-shed", fontsize=7.8,
            color=MUTED, ha="right", va="bottom")
    ax.plot(t, fg, "-", color=STEEL, lw=2.3, zorder=3, label="grid-forming")
    ax.plot(t, ff, "-", color=GOLD, lw=2.3, zorder=3, label="grid-following")
    ax.plot([1.23], [49.900], "o", color=PLASMA_INK, ms=7, zorder=4)
    ax.annotate("grid-forming nadir 49.900 Hz", (1.23, 49.900),
                xytext=(1.6, 49.93), fontsize=8.5, color=PLASMA_INK)
    ax.plot([1.15], [49.373], "o", color=GOLD, ms=7, zorder=4)
    ax.annotate("grid-following nadir 49.373 Hz (sheds load)", (1.15, 49.373),
                xytext=(1.6, 49.36), fontsize=8.5, color="#8a6a1e")
    ax.set_xlabel("time after the generation loss (s)", color=INK)
    ax.set_ylabel("island frequency (Hz)", color=INK)
    ax.set_title("Grid-forming holds the nadir above load-shed: +0.527 Hz",
                 color=INK, fontsize=12, loc="left")
    ax.set_xlim(0, 8)
    ax.set_ylim(49.3, 50.02)
    ax.legend(frameon=False, fontsize=8.5, loc="lower right")
    _frame(ax)
    _save(fig, "KFE-075_fig3_swing")


def fig4_fault():
    rows = load("KFE-075_fault.csv")
    t = [float(r["t_us"]) for r in rows]
    i = [float(r["current_kA"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.0, 4.15))
    ax.plot(t, i, color=GOLD, lw=2.0, ls="--", zorder=2)
    ax.plot([248.4], [316.2], "o", color=GOLD, ms=7, zorder=4)
    ax.annotate("I_pk 316.2 kA at 248 us\n(reached only if never interrupted)",
                (248.4, 316.2), xytext=(150, 250), fontsize=8.5, color="#8a6a1e")
    ax.plot([2], [4.0], "o", color=PLASMA_INK, ms=8, zorder=5)
    ax.annotate("2 us breaker: 4.0 kA (1.3%), ~40 J", (2, 4.0),
                xytext=(40, 40), fontsize=8.5, color=PLASMA_INK)
    for tc, ic in [(1, 2.0), (5, 10.0), (10, 20.0)]:
        ax.plot([tc], [ic], "o", color=GREEN, ms=4.5, zorder=5)
    ax.text(40, 90, "1 us -> 2 kA  ·  5 us -> 10 kA  ·  10 us -> 20 kA",
            fontsize=7.8, color=GREEN)
    ax.set_xlabel("time after the short (us)", color=INK)
    ax.set_ylabel("fault current (kA)", color=INK)
    ax.set_title("A 2 us breaker clears the fault at 1.3% of the 316.2 kA peak",
                 color=INK, fontsize=12, loc="left")
    ax.set_xlim(0, 310)
    ax.set_ylim(0, 330)
    _frame(ax)
    _save(fig, "KFE-075_fig4_fault")


def fig5_battery():
    rows = load("KFE-075_energy.csv")
    order = {"full-IT": 0, "critical set": 1, "black-start aux": 2}
    rows.sort(key=lambda r: order.get(r["case"], 9))
    labels = ["full-IT\n(not carried)", "critical set\n(carried)", "black-start\n(carried)"]
    mass = [float(r["mass_t"]) for r in rows]
    colors = [GOLD, GREEN, STEEL]

    fig, ax = plt.subplots(figsize=(7.2, 4.1))
    xs = range(len(mass))
    ax.bar(list(xs), mass, width=0.55, color=colors, zorder=3)
    for x, m in zip(xs, mass):
        ax.text(x, m + 0.25, f"{m:.1f} t", ha="center", fontsize=10,
                color=INK, fontweight="bold")
    ax.axvspan(0.55, 2.5, color="#eef3ec", zorder=0)
    ax.text(1.5, 10.8, "the design: 2.5 t critical + 3.3 t black-start",
            ha="center", fontsize=8.5, color=GREEN)
    ax.set_xticks(list(xs))
    ax.set_xticklabels(labels, fontsize=9)
    ax.set_ylabel("battery mass (tonnes) at 200 Wh/kg", color=INK)
    ax.set_title("Ride-through by load-shed, not a 12.5 t full-IT store",
                 color=INK, fontsize=12, loc="left")
    ax.set_ylim(0, 14)
    _frame(ax)
    _save(fig, "KFE-075_fig5_battery")


def main():
    os.makedirs(FIG, exist_ok=True)
    fig1_dab()
    fig2_cascade()
    fig3_swing()
    fig4_fault()
    fig5_battery()
    print("KFE-075: figures regenerated into", os.path.relpath(FIG))


if __name__ == "__main__":
    main()
