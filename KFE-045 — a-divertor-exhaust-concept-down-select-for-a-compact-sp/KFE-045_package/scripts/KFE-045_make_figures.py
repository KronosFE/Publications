#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-045 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-045_fig1_heatflux_ladder.{png,svg}  from  KFE-045_heatflux_ladder.csv
  Figure 2  KFE-045_fig2_cascade_closure.{png,svg}  from  KFE-045_cascade_closure.csv
  Figure 3  KFE-045_fig3_flowing_li.{png,svg}       from  KFE-045_flowing_li.csv

Brand palette only: Kronos navy, gold, plasma-pink accent. No gradients / glows / teal.
Only dependency: matplotlib.

Run:  python3 KFE-045_make_figures.py
"""
import csv, math, os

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
INK = "#1b2431"
MUTED = "#5a6472"
LINE = "#9aa6b6"


def load(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def fig1_ladder():
    rows = load("KFE-045_heatflux_ladder.csv")
    rows = sorted(rows, key=lambda r: int(r["order"]))
    labels = ["single null", "Super-X", "stacked\ndetached", "Super-X\n× DN", "flowing-Li\nbox"]
    vals = [float(r["flux_mwm2"]) for r in rows]
    txt = ["1370", "171", "≤10", "4.4", "0.16"]
    # single null = gold (the problem); geometric legs = steel; detached/liquid-metal = plasma accent
    colors = [GOLD, STEEL, PLASMA, STEEL, PLASMA]

    fig, ax = plt.subplots(figsize=(7.8, 4.0))
    x = list(range(len(vals)))
    ax.bar(x, vals, width=0.62, color=colors, zorder=3)
    for xi, v, t in zip(x, vals, txt):
        ax.text(xi, v * 1.12, t, ha="center", va="bottom", fontsize=9, color=INK, fontweight="bold")
    # coolable monoblock cap at 10 MW/m2
    ax.axhline(10.0, color=PLASMA, lw=1.5, ls="--", zorder=2)
    ax.set_yscale("log")
    ax.set_ylim(0.08, 3000)
    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=8.4)
    ax.set_ylabel("peak target heat flux (MW/m², log scale)", fontsize=9.5, color=MUTED)
    ax.set_title("The peak-heat-flux ladder by divertor option",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    ax.legend(handles=[Line2D([0], [0], color=PLASMA, lw=1.5, ls="--",
              label="coolable monoblock cap ~10 MW/m²")],
              loc="upper right", fontsize=8.2, frameon=False)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.set_xlabel("divertor option (mitigation increasing to the right); HX-14, BR-CX-02, BR-SX-09",
                  fontsize=7.6, color=MUTED)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-045_fig1_heatflux_ladder.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-045_fig1_heatflux_ladder.svg"))
    plt.close(fig)


def fig2_cascade_closure():
    rows = load("KFE-045_cascade_closure.csv")
    casc = [r for r in rows if r["kind"] == "cascade"]
    clos = [r for r in rows if r["kind"] == "closure"]

    fig, (axL, axR) = plt.subplots(1, 2, figsize=(7.8, 3.9))

    # --- left: lever cascade (log y) ---
    clabels = ["attached\nsingle null", "after\nSuper-X", "after\ndouble null", "coolable\nband"]
    cvals = [float(r["value"]) for r in casc]
    ccolors = [GOLD, STEEL, STEEL, PLASMA]
    xc = list(range(len(cvals)))
    axL.bar(xc, cvals, width=0.6, color=ccolors, zorder=3)
    for xi, v in zip(xc, cvals):
        axL.text(xi, v * 1.12, f"{v:g}", ha="center", va="bottom", fontsize=8.6, color=INK, fontweight="bold")
    axL.axhspan(1, 10, color=PLASMA, alpha=0.10, zorder=1)
    axL.text(0.02, 3.0, "coolable band ≤10 MW/m²", fontsize=7.6, color=PLASMA_INK)
    axL.annotate("÷8.0 Super-X", xy=(1, 171), xytext=(0.2, 420), fontsize=7.4, color=MUTED)
    axL.annotate("÷1.8 DN", xy=(2, 95), xytext=(1.55, 260), fontsize=7.4, color=MUTED)
    axL.annotate("≤0.5% seed", xy=(3, 10), xytext=(2.4, 34), fontsize=7.4, color=PLASMA_INK)
    axL.set_yscale("log")
    axL.set_ylim(0.8, 3000)
    axL.set_xticks(xc); axL.set_xticklabels(clabels, fontsize=8.0)
    axL.set_ylabel("running peak target flux (MW/m²)", fontsize=9.0, color=MUTED)
    axL.set_title("The lever cascade", fontsize=9.8, color=INK, fontweight="bold", loc="left", pad=8)
    for s in ("top", "right"):
        axL.spines[s].set_visible(False)
    axL.spines["left"].set_color("#c9d2e0"); axL.spines["bottom"].set_color("#c9d2e0")
    axL.tick_params(colors=MUTED)

    # --- right: Monte-Carlo closure bars ---
    plabels = ["Super-X", "× DN", "× snowflake"]
    pvals = [float(r["value"]) for r in clos]
    pcolors = [GOLD, STEEL, PLASMA]
    xp = list(range(len(pvals)))
    axR.bar(xp, pvals, width=0.58, color=pcolors, zorder=3)
    for xi, v in zip(xp, pvals):
        axR.text(xi, v + 2.5, f"{v:g}%", ha="center", va="bottom", fontsize=9, color=INK, fontweight="bold")
    axR.axhline(90, color=LINE, lw=1.3, ls="--", zorder=2)
    axR.text(2.45, 91.5, "robust ≥ 90%", ha="right", fontsize=7.8, color=MUTED)
    axR.set_ylim(0, 105)
    axR.set_xticks(xp); axR.set_xticklabels(plabels, fontsize=8.4)
    axR.set_ylabel("closure probability (%)", fontsize=9.0, color=MUTED)
    axR.set_title("Monte-Carlo closure (N = 4000, ≤0.5% Ar)", fontsize=9.3, color=INK, fontweight="bold", loc="left", pad=8)
    for s in ("top", "right"):
        axR.spines[s].set_visible(False)
    axR.spines["left"].set_color("#c9d2e0"); axR.spines["bottom"].set_color("#c9d2e0")
    axR.tick_params(colors=MUTED)

    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-045_fig2_cascade_closure.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-045_fig2_cascade_closure.svg"))
    plt.close(fig)


def fig3_flowing_li():
    rows = load("KFE-045_flowing_li.csv")
    film = [r for r in rows if r["kind"] == "film"]
    cfd = {r["label"]: float(r["y"]) for r in rows if r["kind"] == "cfd"}

    fig, (axL, axR) = plt.subplots(1, 2, figsize=(7.8, 3.9))

    # --- left: handled flux vs film speed, q = C sqrt(v) ---
    vx = [float(r["x"]) for r in film]
    vy = [float(r["y"]) for r in film]
    cfilm = 2.11
    vv = [v / 10.0 for v in range(20, 101)]
    axL.plot(vv, [cfilm * math.sqrt(v) for v in vv], "-", color=STEEL, lw=2.4, zorder=3)
    axL.plot(vx, vy, "o", ms=8, color=STEEL, zorder=5)
    for x, y in zip(vx, vy):
        axL.text(x, y + 0.22, f"{y:g}", ha="center", fontsize=8.6, color=STEEL)
    axL.text(2.1, 1.0, "vapor box caps delivered surface load at 0.16 MW/m²", fontsize=7.4, color=PLASMA_INK)
    axL.set_xlim(1.5, 10.5); axL.set_ylim(0, 8)
    axL.set_xlabel("film speed v (m/s)", fontsize=9.0, color=MUTED)
    axL.set_ylabel("handled surface heat flux (MW/m²)", fontsize=9.0, color=MUTED)
    axL.set_title("Flowing-lithium handled flux (HX-16): q ∝ √v", fontsize=9.3, color=INK, fontweight="bold", loc="left", pad=8)
    for s in ("top", "right"):
        axL.spines[s].set_visible(False)
    axL.spines["left"].set_color("#c9d2e0"); axL.spines["bottom"].set_color("#c9d2e0")
    axL.tick_params(colors=MUTED)

    # --- right: real-CAD interface temperature vs the limit ---
    tlabels = ["detached\n(+72)", "attached\n(off-design)"]
    tvals = [cfd["detached"], cfd["attached"]]
    tcolors = [STEEL, GOLD]
    xb = list(range(len(tvals)))
    axR.bar(xb, tvals, width=0.55, color=tcolors, zorder=3)
    for xi, v in zip(xb, tvals):
        tag = f"{int(v)} °C" if xi == 0 else "over +55"
        axR.text(xi, v + 8, tag, ha="center", va="bottom", fontsize=9, color=INK, fontweight="bold")
    axR.axhline(cfd["limit"], color=PLASMA, lw=1.5, ls="--", zorder=2)
    axR.text(len(tvals) - 0.5, cfd["limit"] + 8, f"CuCrZr limit {int(cfd['limit'])} °C",
             ha="right", va="bottom", fontsize=8.0, color=PLASMA_INK)
    axR.set_ylim(0, 470)
    axR.set_xticks(xb); axR.set_xticklabels(tlabels, fontsize=8.2)
    axR.set_ylabel("CuCrZr interface temperature (°C)", fontsize=9.0, color=MUTED)
    axR.set_title("Real-CAD detachment CFD (P3-CFD-02)", fontsize=9.3, color=INK, fontweight="bold", loc="left", pad=8)
    for s in ("top", "right"):
        axR.spines[s].set_visible(False)
    axR.spines["left"].set_color("#c9d2e0"); axR.spines["bottom"].set_color("#c9d2e0")
    axR.tick_params(colors=MUTED)

    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-045_fig3_flowing_li.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-045_fig3_flowing_li.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_ladder()
    fig2_cascade_closure()
    fig3_flowing_li()
    print("KFE-045 figures regenerated into ../figures/ (png + svg).")
