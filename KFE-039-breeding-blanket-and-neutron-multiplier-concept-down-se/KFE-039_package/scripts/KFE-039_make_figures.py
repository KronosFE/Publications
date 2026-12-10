#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-039 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-039_fig1_ladder.{png,svg}        from  KFE-039_ladder.csv
  Figure 2  KFE-039_fig2_breeder_form.{png,svg}  from  KFE-039_breeder_form.csv
  Figure 3  KFE-039_fig3_coverage.{png,svg}      from  KFE-039_coverage.csv

Brand palette only: Kronos navy, gold, plasma-pink accent. No gradients / glows / teal.
Only dependency: matplotlib.

Run:  python3 KFE-039_make_figures.py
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
INK = "#1b2431"
MUTED = "#5a6472"
LINE = "#9aa6b6"


def load(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def fig1_ladder():
    rows = load("KFE-039_ladder.csv")
    concepts = [r for r in rows if r["kind"] == "concept"]
    bar = [float(r["tbr_1d"]) for r in rows if r["kind"] == "bar"][0]
    resolved = [(r["concept"], float(r["tbr_1d"])) for r in rows if r["kind"] == "resolved"]

    labels = ["bare", "Be 0.65", "Be 0.80", "5 cm Be", "65 cm", "80 cm", "advanced"]
    vals = [float(r["tbr_1d"]) for r in concepts]
    txt = ["0.742", "1.026", "1.062", "1.18-1.20", "1.241", "1.254", "1.419"]
    # bare = no-go (gold-warn); passing concepts = steel; advanced ceiling = plasma accent
    colors = [GOLD, STEEL, STEEL, STEEL, STEEL, STEEL, PLASMA]

    fig, ax = plt.subplots(figsize=(7.8, 4.0))
    x = list(range(len(vals)))
    ax.bar(x, vals, width=0.64, color=colors, zorder=3)
    for xi, v, t in zip(x, vals, txt):
        ax.text(xi, v + 0.02, t, ha="center", va="bottom", fontsize=8.8, color=INK, fontweight="bold")
    # self-sufficiency bar and the unity line (labelled via the legend to avoid colliding with bar values)
    ax.axhline(bar, color=PLASMA, lw=1.5, ls="--", zorder=2)
    ax.axhline(1.0, color=LINE, lw=1.1, ls=":", zorder=1)
    # resolved 3-D CAD points as diamonds carried in to the right of the ladder, labels staggered
    xp = len(vals) + 0.55
    ax.text(xp + 0.18, 1.255, "resolved 3-D CAD", ha="left", va="center", fontsize=7.8, color=NAVY, fontweight="bold")
    for name, v in resolved:
        ax.plot([xp], [v], "D", ms=9, color=NAVY, zorder=5)
        tag = "1.12 single null" if "single" in name else "1.07 double null"
        dy = 0.055 if "single" in name else -0.055
        ax.text(xp + 0.18, v + dy, tag, ha="left", va="center", fontsize=7.6, color=NAVY)
    legend_handles = [
        Line2D([0], [0], color=PLASMA, lw=1.5, ls="--", label="self-sufficiency bar 1.05"),
        Line2D([0], [0], color=LINE, lw=1.1, ls=":", label="unity (breakeven)"),
    ]
    ax.legend(handles=legend_handles, loc="upper left", fontsize=8.2, frameon=False,
              handlelength=2.2, borderaxespad=0.3)

    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=8.4, rotation=12, ha="right")
    ax.set_ylim(0, 1.62)
    ax.set_xlim(-0.75, len(vals) + 2.4)
    ax.set_ylabel("one-dimensional net TBR", fontsize=9.5, color=MUTED)
    ax.set_title("The TBR ladder by concept (one-dimensional net TBR, ENDF/B-VIII.0)",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.set_xlabel("blanket / multiplier concept (breeding lever increasing to the right); BR-L2-A7, BR-L2-A11h, BR-L2-A7u",
                  fontsize=7.6, color=MUTED)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-039_fig1_ladder.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-039_fig1_ladder.svg"))
    plt.close(fig)


def fig2_breeder_form():
    rows = load("KFE-039_breeder_form.csv")
    thermal = [r for r in rows if r["axis"] == "thermal"]
    barrier = [r for r in rows if r["axis"] == "barrier"]

    fig, (axL, axR) = plt.subplots(1, 2, figsize=(7.8, 3.9))

    # --- left: thermal pass/fail against the RAFM limit ---
    tlabels, tvals, tcolors = [], [], []
    limit = None
    for r in thermal:
        if r["verdict"] == "limit":
            limit = float(r["value"]); continue
        tlabels.append("self-cooled\nliquid Li" if "liquid Li" in r["item"] else "as-configured\nHe ceramic")
        tvals.append(float(r["value"]))
        tcolors.append(STEEL if r["verdict"] == "pass" else GOLD)
    xb = list(range(len(tvals)))
    axL.bar(xb, tvals, width=0.55, color=tcolors, zorder=3)
    for xi, v in zip(xb, tvals):
        axL.text(xi, v + 8, f"{int(v)} °C", ha="center", va="bottom", fontsize=9, color=INK, fontweight="bold")
    axL.axhline(limit, color=PLASMA, lw=1.5, ls="--", zorder=2)
    axL.text(len(tvals) - 0.5, limit + 8, f"RAFM limit {int(limit)} °C", ha="right", va="bottom",
             fontsize=8.2, color=PLASMA_INK)
    axL.set_xticks(xb); axL.set_xticklabels(tlabels, fontsize=8.2)
    axL.set_ylim(0, 820)
    axL.set_ylabel("peak structure temperature (°C)", fontsize=9.3, color=MUTED)
    axL.set_title("Breeder-form thermal-hydraulics (BR-SX-15)", fontsize=9.8, color=INK, fontweight="bold", loc="left", pad=8)
    for s in ("top", "right"):
        axL.spines[s].set_visible(False)
    axL.spines["left"].set_color("#c9d2e0"); axL.spines["bottom"].set_color("#c9d2e0")
    axL.tick_params(colors=MUTED)

    # --- right: tritium-retention ladder, orders of magnitude WEAKER than lithium (rightward) ---
    order = ["liquid lithium (reference)", "Pb-15.7Li", "tin (Sn)"]
    short = {"liquid lithium (reference)": "lithium", "Pb-15.7Li": "Pb-15.7Li", "tin (Sn)": "tin"}
    rowmap = {r["item"]: r for r in barrier}
    ypos = [2, 1, 0]  # lithium on top
    for yi, key in zip(ypos, order):
        mag = abs(float(rowmap[key]["value"]))
        col = GOLD if mag >= 6 else (MUTED if mag > 0 else STEEL)
        if mag > 0:
            axR.barh(yi, mag, height=0.52, color=col, zorder=3)
            axR.text(mag + 0.15, yi, f"{mag:g} orders", va="center", ha="left", fontsize=8.6, color=INK)
        else:
            axR.plot([0.04], [yi], "s", ms=9, color=STEEL, zorder=4)
            axR.text(0.22, yi, "reference (best retention)", va="center", ha="left",
                     fontsize=8.2, color=STEEL, fontweight="bold")
    axR.set_yticks(ypos); axR.set_yticklabels([short[k] for k in order], fontsize=9)
    axR.set_xlim(0, 8.6); axR.set_ylim(-0.7, 2.6)
    axR.axvline(0, color=LINE, lw=1.1, zorder=2)
    axR.set_xlabel("orders of magnitude weaker than lithium", fontsize=8.8, color=MUTED)
    axR.set_title("Tritium barrier (BR-SX-03)", fontsize=9.8, color=INK, fontweight="bold", loc="left", pad=8)
    axR.text(0.05, -0.5, "coatings: Al2O3 (PRF ~1000) > Er2O3 (~300) > TiC > TiN",
             va="center", ha="left", fontsize=7.4, color=MUTED)
    for s in ("top", "right"):
        axR.spines[s].set_visible(False)
    axR.spines["left"].set_color("#c9d2e0"); axR.spines["bottom"].set_color("#c9d2e0")
    axR.tick_params(colors=MUTED)

    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-039_fig2_breeder_form.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-039_fig2_breeder_form.svg"))
    plt.close(fig)


def fig3_coverage():
    rows = load("KFE-039_coverage.csv")
    levers = [r for r in rows if r["kind"] == "lever"]
    resolved = [float(r["net_at_fcov087"]) for r in rows if r["kind"] == "resolved"]

    labels = ["literal packed", "solid-Be lever", "advanced stack"]
    tbr1d = [float(r["tbr_1d"]) for r in levers]
    at087 = [float(r["net_at_fcov087"]) for r in levers]
    cross = [float(r["fcov_for_tbr105"]) for r in levers]
    colors = [GOLD, STEEL, PLASMA]

    fig, ax = plt.subplots(figsize=(7.4, 3.9))
    fcov = [i / 100.0 for i in range(40, 101)]
    for lab, t1, c in zip(labels, tbr1d, colors):
        ax.plot(fcov, [f * t1 for f in fcov], "-", color=c, lw=2.2, zorder=3, label=lab)
    # self-sufficiency bar 1.05
    ax.axhline(1.05, color=LINE, lw=1.3, ls="--", zorder=2)
    ax.text(0.40, 1.07, "self-sufficiency bar 1.05", fontsize=8.4, color=MUTED)
    # nominal coverage marker 0.87
    ax.axvline(0.87, color="#c9d2e0", lw=1.1, ls=":", zorder=1)
    ax.text(0.872, 0.46, "nominal f_cov = 0.87", fontsize=8.2, color=MUTED, rotation=90, va="bottom")
    # resolved 3-D CAD band 1.07 - 1.12 (coverage already folded in); label parked upper-left, clear of the cluster
    ax.axhspan(min(resolved), max(resolved), color=NAVY, alpha=0.10, zorder=1)
    ax.text(0.405, max(resolved) + 0.055, "resolved 3-D CAD band 1.07 to 1.12 (coverage folded in)",
            fontsize=7.8, color=NAVY, ha="left", va="center", fontweight="bold")
    for t1, a087, cr, c in zip(tbr1d, at087, cross, colors):
        ax.plot([0.87], [a087], "s", ms=8, color=c, zorder=5)
        ax.text(0.885, a087, f"{a087:g}", fontsize=8.2, color=c, va="center")
        if cr <= 1.0:
            ax.plot([cr], [1.05], "o", ms=8, mfc="white", mec=c, mew=1.8, zorder=6)
            ax.text(cr, 1.085, f"{cr:g}", fontsize=8.0, color=c, ha="center")

    ax.set_xlim(0.4, 1.02)
    ax.set_ylim(0.4, 1.5)
    ax.set_xlabel("breeding coverage fraction  f_cov", fontsize=9.5, color=MUTED)
    ax.set_ylabel("device-integrated net TBR", fontsize=9.5, color=MUTED)
    ax.set_title("The coverage discount and the three-dimensional resolution (HX-02)",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.legend(loc="upper left", fontsize=8.2, frameon=False)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-039_fig3_coverage.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-039_fig3_coverage.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_ladder()
    fig2_breeder_form()
    fig3_coverage()
    print("KFE-039 figures regenerated into ../figures/ (png + svg).")
