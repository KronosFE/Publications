#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-074 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-074_fig1_hvdc_share.{png,svg}  from  KFE-074_dcfrac.csv
  Figure 2  KFE-074_fig2_cascade.{png,svg}     from  KFE-074_cascade.csv
  Figure 3  KFE-074_fig3_bus_step.{png,svg}    from  KFE-074_bus_step.csv

Brand palette only: Kronos navy, gold/ochre, plasma-pink accent, a green for the
HVDC-native / in-band value. No gradients / glows / teal. Only dependency: matplotlib.

Run:  python3 KFE-074_make_figures.py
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


def fig1_hvdc_share():
    rows = load("KFE-074_dcfrac.csv")
    eta = [float(r["eta_DEC"]) for r in rows]
    chi = [float(r["chi_DC_percent"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.2, 4.1))
    ax.axhspan(41.5, 54.1, color="#eef3ec", zorder=0)
    ax.axhline(50.0, color=LINE, lw=1.2, ls="--", zorder=1)
    ax.text(0.495, 50.4, "one half of gross output", fontsize=7.8, color=MUTED, va="bottom")
    ax.plot(eta, chi, "-", color=STEEL, lw=2.3, zorder=3)
    # canonical and register markers
    ax.plot([0.49], [41.5], "o", color=PLASMA_INK, ms=7, zorder=4)
    ax.annotate("canonical eta 0.49\nHVDC-native 42%", (0.49, 41.5),
                xytext=(0.505, 38.0), fontsize=8, color=PLASMA_INK)
    ax.plot([0.70], [54.1], "o", color=GOLD, ms=7, zorder=4)
    ax.annotate("register eta 0.70\nHVDC-native 54%", (0.70, 54.1),
                xytext=(0.60, 55.2), fontsize=8, color="#8a6a1e")
    ax.axvline(0.62, color=PLASMA, lw=1.0, ls=":", zorder=2)
    ax.text(0.623, 42.0, "crosses one half\nnear eta 0.62", fontsize=7.6, color=PLASMA_INK)
    ax.set_xlabel("direct-converter efficiency  eta_DEC", color=INK)
    ax.set_ylabel("HVDC-native share of gross  chi_DC (%)", color=INK)
    ax.set_title("About half of gross output is HVDC-native", color=INK, fontsize=12, loc="left")
    ax.set_xlim(0.47, 0.72)
    ax.set_ylim(36, 58)
    _frame(ax)
    _save(fig, "KFE-074_fig1_hvdc_share")


def fig2_cascade():
    rows = load("KFE-074_cascade.csv")
    dc = [r for r in rows if r["path"] == "dc-native"]
    ac = [r for r in rows if r["path"] == "ac"]
    dcx = [0] + [int(r["stage_index"]) for r in dc]
    dcy = [100.0] + [float(r["cumulative_eta_percent"]) for r in dc]
    acx = [0] + [int(r["stage_index"]) for r in ac]
    acy = [100.0] + [float(r["cumulative_eta_percent"]) for r in ac]

    fig, ax = plt.subplots(figsize=(7.2, 4.1))
    ax.plot(dcx, dcy, "-o", color=STEEL, lw=2.3, ms=6, zorder=3,
            label="DC-native path (2 to 3 stages)")
    ax.plot(acx, acy, "-s", color=GOLD, lw=2.3, ms=6, zorder=3,
            label="conventional AC path (4 to 5 stages)")
    ax.annotate("96.5% delivered", (dcx[-1], dcy[-1]), xytext=(dcx[-1] - 1.3, 97.4),
                fontsize=8.5, color=STEEL, fontweight="bold")
    ax.annotate("93.2% delivered", (acx[-1], acy[-1]), xytext=(acx[-1] - 1.6, 92.0),
                fontsize=8.5, color="#8a6a1e", fontweight="bold")
    ax.set_xlabel("power-electronic conversion stage from source to the 800 V rack bus", color=INK)
    ax.set_ylabel("cumulative delivered efficiency (%)", color=INK)
    ax.set_title("Fewer conversions to the bus, and no grid-frequency node", color=INK, fontsize=12, loc="left")
    ax.set_xlim(-0.2, 5.4)
    ax.set_ylim(91, 100.6)
    ax.legend(frameon=False, fontsize=8.5, loc="lower left")
    _frame(ax)
    _save(fig, "KFE-074_fig2_cascade")


def fig3_bus_step():
    rows = load("KFE-074_bus_step.csv")
    t = [float(r["t_ms"]) for r in rows]
    v = [float(r["V_bus"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.2, 4.1))
    ax.axhspan(796.0, 804.0, color="#eef3ec", zorder=0)
    ax.text(5.9, 804.1, "plus/minus 0.5% band", fontsize=7.6, color=GREEN, ha="right", va="bottom")
    ax.axhline(800.0, color=LINE, lw=1.0, ls="--", zorder=1)
    ax.plot(t, v, "-", color=STEEL, lw=2.3, zorder=3)
    # peak dip marker
    ax.plot([0.55], [793.2], "o", color=PLASMA_INK, ms=7, zorder=4)
    ax.annotate("peak dip 6.8 V (0.85%)", (0.55, 793.2), xytext=(0.85, 793.0),
                fontsize=8.5, color=PLASMA_INK)
    ax.axvline(2.5, color=GOLD, lw=1.2, ls=":", zorder=2)
    ax.text(2.6, 797.2, "back to plus/minus 0.5%\nin about 2.5 ms", fontsize=8, color="#8a6a1e")
    ax.set_xlabel("time after the 40% load step (ms)", color=INK)
    ax.set_ylabel("800 V rack-bus voltage (V)", color=INK)
    ax.set_title("Millisecond bus regulation on the electronics", color=INK, fontsize=12, loc="left")
    ax.set_xlim(0, 6)
    ax.set_ylim(791, 806)
    _frame(ax)
    _save(fig, "KFE-074_fig3_bus_step")


def main():
    os.makedirs(FIG, exist_ok=True)
    fig1_hvdc_share()
    fig2_cascade()
    fig3_bus_step()
    print("KFE-074: figures regenerated into", os.path.relpath(FIG))


if __name__ == "__main__":
    main()
