#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-047 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-047_fig1_detach_scan.{png,svg}  from  KFE-047_detach_scan.csv
  Figure 2  KFE-047_fig2_ladders.{png,svg}      from  KFE-047_ladders.csv
  Figure 3  KFE-047_fig3_closedloop.{png,svg}   from  KFE-047_closedloop.csv

Brand palette only: Kronos navy, gold, plasma-pink accent. No gradients / glows / teal.
Only dependency: matplotlib.

Run:  python3 KFE-047_make_figures.py
"""
import csv, os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.normpath(os.path.join(HERE, "..", "data"))
FIG = os.path.normpath(os.path.join(HERE, "..", "figures"))

NAVY = "#12233f"
STEEL = "#1e3a6a"
GOLD = "#b8882e"
PLASMA = "#F24FAA"
PLASMA_INK = "#9b2f6e"
GREEN = "#2f7a44"
INK = "#1b2431"
MUTED = "#5a6472"
LINE = "#9aa6b6"


def load(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _despine(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)


def fig1_scan():
    rows = load("KFE-047_detach_scan.csv")
    n = [float(r["n_core_1e20"]) for r in rows]
    te = [float(r["T_et_eV"]) for r in rows]
    ratio = [r["ratio_nt_nu"] for r in rows]
    state = [r["state"] for r in rows]
    col = {"attached": GOLD, "marginal": STEEL, "onset": GREEN}

    fig, ax = plt.subplots(figsize=(7.6, 4.0))
    ax.plot(n, te, "-", color=STEEL, lw=2.0, zorder=2)
    for x, y, rr, st in zip(n, te, ratio, state):
        ax.plot([x], [y], "o", ms=12, color=col[st], zorder=4)
        ax.text(x, y + 0.7, f"{y:g} eV", ha="center", fontsize=9.5, color=INK, fontweight="bold")
        ax.text(x, y - 1.1, f"n_t/n_u {rr}", ha="center", fontsize=8.0, color=MUTED)
        ax.text(x, 15.6, st, ha="center", fontsize=8.4, color=col[st], fontweight="bold")
    ax.axhline(5.0, color=PLASMA, lw=1.5, ls="--", zorder=1)
    ax.text(3.95, 5.4, "5 eV detachment threshold", ha="right", fontsize=8.4, color=PLASMA_INK)
    ax.set_xlim(0.5, 4.5)
    ax.set_ylim(0, 16.5)
    ax.set_xticks(n)
    ax.set_xlabel("core density n (10^20 m^-3)", fontsize=9.5, color=MUTED)
    ax.set_ylabel("target electron temperature (eV)", fontsize=9.5, color=MUTED)
    ax.set_title("UEDGE target-temperature collapse across the density scan (BR-L2-A21)",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    _despine(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-047_fig1_detach_scan.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-047_fig1_detach_scan.svg"))
    plt.close(fig)


def fig2_ladders():
    rows = load("KFE-047_ladders.csv")
    hf = [r for r in rows if r["kind"] == "heatflux"]
    seed = [r for r in rows if r["kind"] == "seed"]

    fig, (axL, axR) = plt.subplots(1, 2, figsize=(7.8, 3.9))

    # --- left: heat-flux ladder (log) ---
    hlabels = ["conv.\nleg", "Super-X", "x DN\ndetached"]
    hvals = [float(r["value"]) for r in hf]
    hcolors = [GOLD, STEEL, GREEN]
    xh = list(range(len(hvals)))
    axL.bar(xh, hvals, width=0.6, color=hcolors, zorder=3)
    for xi, v in zip(xh, hvals):
        axL.text(xi, v * 1.14, f"{v:g}", ha="center", va="bottom", fontsize=9, color=INK, fontweight="bold")
    axL.axhline(10.0, color=PLASMA, lw=1.5, ls="--", zorder=2)
    axL.text(2.45, 12.0, "10 MW/m2 coolable limit", ha="right", fontsize=7.8, color=PLASMA_INK)
    axL.set_yscale("log")
    axL.set_ylim(1.0, 3000)
    axL.set_xticks(xh); axL.set_xticklabels(hlabels, fontsize=8.4)
    axL.set_ylabel("peak target heat flux (MW/m2, log)", fontsize=9.0, color=MUTED)
    axL.set_title("Peak-load ladder (HX-14, BR-CX-02)", fontsize=9.6, color=INK, fontweight="bold", loc="left", pad=8)
    axL.annotate("8x Super-X", xy=(1, 171), xytext=(0.15, 470), fontsize=7.4, color=MUTED)
    axL.annotate("1.8x DN", xy=(2, 4.4), xytext=(1.5, 30), fontsize=7.4, color=MUTED)
    _despine(axL)

    # --- right: argon seed ladder ---
    slabels = ["1 lever", "Super-X", "+ DN", "+ snow-\nflake"]
    svals = [float(r["value"]) for r in seed]
    scolors = [GOLD, STEEL, STEEL, GREEN]
    xs = list(range(len(svals)))
    axR.bar(xs, svals, width=0.6, color=scolors, zorder=3)
    for xi, v, r in zip(xs, svals, seed):
        tag = "2 to 3" if r["order"] == "2" else (f"{v:g}" if v != 0.5 else "<=0.5")
        axR.text(xi, v + 0.18, tag, ha="center", va="bottom", fontsize=8.6, color=INK, fontweight="bold")
    axR.set_ylim(0, 7.2)
    axR.set_xticks(xs); axR.set_xticklabels(slabels, fontsize=8.2)
    axR.set_ylabel("required core argon seed (%)", fontsize=9.0, color=MUTED)
    axR.set_title("Seed ladder to core-tolerable (BR-L2-A11-SUM)", fontsize=9.2, color=INK, fontweight="bold", loc="left", pad=8)
    _despine(axR)

    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-047_fig2_ladders.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-047_fig2_ladders.svg"))
    plt.close(fig)


def fig3_closedloop():
    rows = load("KFE-047_closedloop.csv")
    temp = [r for r in rows if r["panel"] == "temp"]
    guard = [r for r in rows if r["panel"] == "guard"]

    fig, (axT, axB) = plt.subplots(2, 1, figsize=(7.6, 5.4))

    # --- top: detachment hold ---
    t = [float(r["t_ms"]) for r in temp]
    t_open = [float(r["a"]) for r in temp]
    t_closed = [float(r["b"]) for r in temp]
    axT.plot(t, t_open, color=GOLD, lw=2.2, ls="--", label="open loop (fixed seed)")
    axT.plot(t, t_closed, color=STEEL, lw=2.4, ls="-", label="closed loop")
    axT.axhline(5.0, color=PLASMA, lw=1.4, ls="--")
    axT.text(400, 5.3, "5 eV threshold", fontsize=8.0, color=PLASMA_INK)
    axT.axvline(150, color=GOLD, lw=1.0, ls=":")
    axT.text(156, 8.6, "+35% exhaust step", fontsize=7.8, color="#8a6a1f")
    axT.set_ylim(0, 10.5)
    axT.set_xlabel("time (ms)", fontsize=9.0, color=MUTED)
    axT.set_ylabel("target T_e (eV)", fontsize=9.0, color=MUTED)
    axT.set_title("Closed-loop detachment hold through a +35% transient (model)",
                  fontsize=9.8, color=INK, fontweight="bold", loc="left", pad=8)
    axT.legend(loc="center right", fontsize=8.0, frameon=False)
    _despine(axT)

    # --- bottom: guard clip ---
    tb = [float(r["t_ms"]) for r in guard]
    cmd = [float(r["a"]) for r in guard]
    gapp = [float(r["b"]) for r in guard]
    axB.plot(tb, cmd, color=GOLD, lw=2.0, ls="--", label="controller command")
    axB.plot(tb, gapp, color=PLASMA, lw=2.2, ls="-", label="guard-applied seed")
    axB.axhline(1.0, color=PLASMA_INK, lw=1.3, ls="--")
    axB.text(400, 1.04, "core-radiation collapse boundary", fontsize=7.8, color=PLASMA_INK)
    axB.axvline(250, color=GOLD, lw=1.0, ls=":")
    axB.text(256, 0.2, "f_rad set-point 0.75 to 0.92", fontsize=7.8, color="#8a6a1f")
    axB.set_ylim(0, 1.45)
    axB.set_xlabel("time (ms)", fontsize=9.0, color=MUTED)
    axB.set_ylabel("argon seed (normalised)", fontsize=9.0, color=MUTED)
    axB.set_title("Radiated-fraction controller under the collapse guard (model)",
                  fontsize=9.8, color=INK, fontweight="bold", loc="left", pad=8)
    axB.legend(loc="lower right", fontsize=8.0, frameon=False)
    _despine(axB)

    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-047_fig3_closedloop.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-047_fig3_closedloop.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_scan()
    fig2_ladders()
    fig3_closedloop()
    print("KFE-047 figures regenerated into ../figures/ (png + svg).")
