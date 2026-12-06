#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-049 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-049_fig1_yield_map.{png,svg}     from  KFE-049_yields.csv
  Figure 2  KFE-049_fig2_speciation.{png,svg}    from  KFE-049_thresholds.csv + KFE-049_speciation.csv
  Figure 3  KFE-049_fig3_closure.{png,svg}       from  KFE-049_closure.csv

Brand palette only: Kronos navy, gold, plasma-pink accent. No gradients / glows / teal.
Only dependency: matplotlib.

Run:  python3 KFE-049_make_figures.py
"""
import csv, math, os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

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

N_ML = 1.58e19  # tungsten monolayer areal density, m^-2


def load(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def fig1_yield_map():
    rows = sorted(load("KFE-049_yields.csv"), key=lambda r: int(r["order"]))
    labels = ["deuterium\non tungsten", "any ion\non tungsten", "divertor\nalloy"]
    vals = [float(r["peak_yield"]) for r in rows]
    txt = ["1.35×10⁻²", "8.92×10⁻²", "1.44×10⁻¹"]
    # tungsten channels steel/navy; the alloy (light-element carried) in the plasma accent
    colors = [STEEL, NAVY, PLASMA]

    fig, ax = plt.subplots(figsize=(7.8, 4.0))
    x = list(range(len(vals)))
    ax.bar(x, vals, width=0.60, color=colors, zorder=3)
    for xi, v, t in zip(x, vals, txt):
        ax.text(xi, v * 1.14, t, ha="center", va="bottom", fontsize=9, color=INK, fontweight="bold")
    # accepted literature value, order 1e-2
    ax.axhline(1e-2, color=GOLD, lw=1.5, ls="--", zorder=2)
    ax.set_yscale("log")
    ax.set_ylim(3e-3, 0.4)
    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=8.6)
    ax.set_ylabel("peak physical-sputtering yield (atoms/ion, log scale)", fontsize=9.3, color=MUTED)
    ax.set_title("The sputter-yield map: the three carrying peaks",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    ax.legend(handles=[Line2D([0], [0], color=GOLD, lw=1.5, ls="--",
              label="accepted tungsten literature yield, order 1e-2")],
              loc="upper left", fontsize=8.2, frameon=False)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.set_xlabel("peaks at the helium 1000 eV, 60 deg corner; hydrogenic tungsten is zero below threshold (BR-L2-A27)",
                  fontsize=7.6, color=MUTED)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-049_fig1_yield_map.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-049_fig1_yield_map.svg"))
    plt.close(fig)


def fig2_speciation():
    thr = load("KFE-049_thresholds.csv")
    spec = load("KFE-049_speciation.csv")

    fig, (axL, axR) = plt.subplots(1, 2, figsize=(7.8, 3.9))

    # --- left: analytic thresholds, grouped by target, D/T/He ---
    targets = [r["target"] for r in thr]
    dD = [float(r["Eth_D_eV"]) for r in thr]
    dT = [float(r["Eth_T_eV"]) for r in thr]
    dHe = [float(r["Eth_He_eV"]) for r in thr]
    x = list(range(len(targets)))
    w = 0.26
    axL.bar([i - w for i in x], dD, w, color=STEEL, label="D", zorder=3)
    axL.bar(x, dT, w, color=GOLD, label="T", zorder=3)
    axL.bar([i + w for i in x], dHe, w, color=PLASMA, label="He", zorder=3)
    axL.axhline(100, color=MUTED, lw=1.3, ls="--", zorder=2)
    axL.text(len(targets) - 0.5, 108, "100 eV", ha="right", fontsize=7.8, color=MUTED)
    axL.set_xticks(x); axL.set_xticklabels(targets, fontsize=9)
    axL.set_ylabel("analytic sputtering threshold E_th (eV)", fontsize=9.0, color=MUTED)
    axL.set_title("Thresholds: light Ti, V fall far below", fontsize=9.5, color=INK, fontweight="bold", loc="left", pad=8)
    axL.legend(fontsize=8, frameon=False, loc="upper right")
    axL.text(3.0, 150, "heavy W/Ta/Re", fontsize=7.6, color=STEEL)
    axL.text(2.75, 20, "light Ti/V below 100 eV", fontsize=7.6, color=PLASMA_INK)
    for s in ("top", "right"):
        axL.spines[s].set_visible(False)
    axL.spines["left"].set_color("#c9d2e0"); axL.spines["bottom"].set_color("#c9d2e0")
    axL.tick_params(colors=MUTED)

    # --- right: alloy partial yields at the peak, by element ---
    els = [r["element"] for r in spec]
    py = [float(r["partial_yield"]) * 100 for r in spec]   # plot in units of 1e-2 atoms/ion
    pcol = [PLASMA if r["class"] == "light" else STEEL for r in spec]
    xb = list(range(len(els)))
    axR.bar(xb, py, width=0.62, color=pcol, zorder=3)
    for xi, v in zip(xb, py):
        axR.text(xi, v + 0.12, f"{v:.1f}", ha="center", va="bottom", fontsize=8.4, color=INK, fontweight="bold")
    axR.set_xticks(xb); axR.set_xticklabels(els, fontsize=9)
    axR.set_ylim(0, 4.5)
    axR.set_ylabel("partial yield at the alloy peak (x10⁻² atoms/ion)", fontsize=8.8, color=MUTED)
    axR.set_title("Alloy peak: light Ti, V carry the yield", fontsize=9.5, color=INK, fontweight="bold", loc="left", pad=8)
    axR.legend(handles=[Patch(color=PLASMA, label="light (Ti, V)"), Patch(color=STEEL, label="heavy (W, Ta, Re)")],
               fontsize=7.8, frameon=False, loc="upper right")
    for s in ("top", "right"):
        axR.spines[s].set_visible(False)
    axR.spines["left"].set_color("#c9d2e0"); axR.spines["bottom"].set_color("#c9d2e0")
    axR.tick_params(colors=MUTED)

    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-049_fig2_speciation.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-049_fig2_speciation.svg"))
    plt.close(fig)


def fig3_closure():
    rows = load("KFE-049_closure.csv")
    sh_h = [(float(r["x"]), float(r["y"])) for r in rows if r["kind"] == "sheath" and r["series"] == "hydrogenic"]
    sh_he = [(float(r["x"]), float(r["y"])) for r in rows if r["kind"] == "sheath" and r["series"] == "helium"]
    mono = [(float(r["x"]), float(r["y"]), r["series"]) for r in rows if r["kind"] == "monolayer"]

    fig, (axL, axR) = plt.subplots(1, 2, figsize=(7.8, 3.9))

    # --- left: sheath impact energy vs target Te, with threshold + detached bands ---
    # tungsten deuterium threshold band inferred from the matrix (160-230 eV, bracketing 213)
    axL.axhspan(160, 230, color=STEEL, alpha=0.10, zorder=1)
    axL.text(30, 196, "W D threshold band (213 eV)", ha="right", fontsize=7.4, color=STEEL)
    # detached-target Te band 1-8 eV
    axL.axvspan(1, 8, color=PLASMA, alpha=0.10, zorder=1)
    axL.text(8.4, 300, "detached target 1-8 eV", ha="left", fontsize=7.4, color=PLASMA_INK)
    xh, yh = zip(*sh_h)
    xe, ye = zip(*sh_he)
    axL.plot(xh, yh, "-o", color=STEEL, lw=2.2, ms=4, label="hydrogenic (Z=1)", zorder=4)
    axL.plot(xe, ye, "-o", color=GOLD, lw=2.2, ms=4, label="helium (Z=2)", zorder=4)
    axL.set_xlim(0, 31); axL.set_ylim(0, 340)
    axL.set_xlabel("target electron temperature T_e (eV)", fontsize=9.0, color=MUTED)
    axL.set_ylabel("sheath impact energy E_imp (eV)", fontsize=9.0, color=MUTED)
    axL.set_title("Closure: design energies sit below threshold", fontsize=9.2, color=INK, fontweight="bold", loc="left", pad=8)
    axL.legend(fontsize=7.8, frameon=False, loc="lower right")
    for s in ("top", "right"):
        axL.spines[s].set_visible(False)
    axL.spines["left"].set_color("#c9d2e0"); axL.spines["bottom"].set_color("#c9d2e0")
    axL.tick_params(colors=MUTED)

    # --- right: monolayer fluence Phi_ML = n_ML / Y vs operating yield ---
    yy = [v / 1000.0 for v in range(5, 300)]       # Y from 0.005 to 0.3
    axR.plot(yy, [N_ML / y for y in yy], "-", color=STEEL, lw=2.2, zorder=3)
    mcol = {"deuterium on tungsten": PLASMA, "all-species tungsten": NAVY, "divertor alloy": GOLD}
    for Y, P, series in mono:
        axR.plot([Y], [P], "o", ms=8, color=mcol.get(series, STEEL), zorder=5)
    axR.annotate("D on W: 1.2×10²¹ m⁻²", xy=(0.0135, 1.2e21), xytext=(0.016, 3.2e21),
                 fontsize=7.6, color=PLASMA_INK,
                 arrowprops=dict(arrowstyle="-", color=LINE, lw=0.9))
    axR.text(0.006, 2.0e20, "sub-threshold: Y → 0,\nfluence unbounded", fontsize=7.4, color=PLASMA_INK)
    axR.set_xscale("log"); axR.set_yscale("log")
    axR.set_xlim(5e-3, 0.35); axR.set_ylim(5e19, 6e21)
    axR.set_xlabel("operating yield Y (atoms/ion, log scale)", fontsize=9.0, color=MUTED)
    axR.set_ylabel("monolayer fluence Φ_ML = n_ML / Y (m⁻²)", fontsize=8.8, color=MUTED)
    axR.set_title("Sub-monolayer-per-pulse margin", fontsize=9.3, color=INK, fontweight="bold", loc="left", pad=8)
    for s in ("top", "right"):
        axR.spines[s].set_visible(False)
    axR.spines["left"].set_color("#c9d2e0"); axR.spines["bottom"].set_color("#c9d2e0")
    axR.tick_params(colors=MUTED)

    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-049_fig3_closure.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-049_fig3_closure.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_yield_map()
    fig2_speciation()
    fig3_closure()
    print("KFE-049 figures regenerated into ../figures/ (png + svg).")
