#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-033 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-033_fig1_fluence.{png,svg}    from  KFE-033_trade.csv + KFE-033_removal.csv
  Figure 2  KFE-033_fig2_life.{png,svg}       from  KFE-033_trade.csv
  Figure 3  KFE-033_fig3_cadence.{png,svg}    from  KFE-033_cadence.csv

Brand palette only: Kronos navy, gold, plasma-pink accent. No gradients / glows / teal.
Only dependency: matplotlib.

Run:  python3 KFE-033_make_figures.py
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
INK = "#1b2431"
MUTED = "#5a6472"
GREY = "#9aa6b6"


def load(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def fig1_fluence():
    rows = load("KFE-033_trade.csv")
    x = [float(r["wc_cm"]) for r in rows]
    phi = [float(r["phi_fast_fpy"]) for r in rows]
    rem = load("KFE-033_removal.csv")

    fig, ax = plt.subplots(figsize=(7.4, 3.9))
    ax.plot(x, phi, "-o", color=STEEL, lw=2.6, ms=6, zorder=5)
    ax.plot([45], [1.729e23], "*", color=PLASMA, ms=18, zorder=6)
    ax.set_yscale("log")
    ax.set_ylim(7e22, 1.1e26)
    ax.set_xlim(-2, 50)
    ax.set_xlabel("tungsten-carbide shield thickness across the 45 cm standoff (cm)", fontsize=9.5, color=MUTED)
    ax.set_ylabel(r"centrepost fast fluence (n m$^{-2}$ fpy$^{-1}$, log)", fontsize=9.5, color=STEEL)
    ax.tick_params(colors=MUTED)
    ax.annotate("2.928e25 (bare)", xy=(0, 2.928e25), xytext=(2.6, 3.6e25), fontsize=8.2, color=STEEL)
    ax.annotate("1.729e23 (full WC)", xy=(45, 1.729e23), xytext=(44, 9.6e22), fontsize=8.2, color="#9b2f6e", ha="right")
    ax.annotate(u"×169 over 45 cm", xy=(6.5, 7.2e23), fontsize=9.4, color="#9b2f6e", fontweight="bold")
    # per-interval removal coefficient (hardening with depth)
    ax.text(0.0, 8.6e25, r"removal coefficient $\Sigma_r^{\rm eff}$ (cm$^{-1}$):", ha="left", fontsize=7.8, color=GOLD)
    for seg in rem:
        xm = 0.5 * (float(seg["x0_cm"]) + float(seg["x1_cm"]))
        ax.text(xm, 5.4e25, seg["sigma_r_eff_cm1"], ha="center", fontsize=8.2, color=GOLD, fontweight="bold")
    ax.set_title("Fast-fluence attenuation across the inboard standoff (BR-L1-A13b)",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.text(0.0, -0.205,
            "Four 2.5e9-history OpenMC tallies on ENDF/B-VIII.0 (E > 0.1 MeV).",
            fontsize=7.8, color=MUTED, transform=ax.get_xaxis_transform())
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-033_fig1_fluence.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-033_fig1_fluence.svg"))
    plt.close(fig)


def fig2_life():
    rows = load("KFE-033_trade.csv")
    x = [float(r["wc_cm"]) for r in rows]
    l22 = [float(r["life_1e22_fpy"]) for r in rows]
    lf = [float(r["life_fischer_fpy"]) for r in rows]
    l23 = [float(r["life_1e23_fpy"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.4, 3.9))
    ax.plot(x, l23, "-^", color=GOLD, lw=2.2, ms=5, zorder=4, label=r"optimistic ceiling 1$\times10^{23}$")
    ax.plot(x, lf, "-o", color=STEEL, lw=2.6, ms=5.5, zorder=5, label=r"REBCO ceiling 3.9$\times10^{22}$")
    ax.plot(x, l22, "-s", color=GREY, lw=2.0, ms=4.5, zorder=4, label=r"conservative ceiling 1$\times10^{22}$")
    ax.plot([45], [0.226], "*", color=PLASMA, ms=18, zorder=6)
    ax.axhspan(0.0008, 0.13, color=GREY, alpha=0.14, zorder=1)
    ax.axhline(0.13, color=GREY, lw=1.3, ls="--", zorder=2)
    ax.text(1.5, 0.14, "0.13 fpy admissibility floor (BOM-01)", fontsize=7.8, color=MUTED)
    ax.annotate("design 0.226 fpy", xy=(45, 0.226), xytext=(44, 0.33), fontsize=8.4, color="#9b2f6e", ha="right", fontweight="bold")
    ax.set_yscale("log")
    ax.set_ylim(0.0008, 0.9)
    ax.set_xlim(-2, 50)
    ax.set_xlabel("tungsten-carbide shield thickness across the 45 cm standoff (cm)", fontsize=9.5, color=MUTED)
    ax.set_ylabel("centrepost cartridge life (fpy, log)", fontsize=9.5, color=STEEL)
    ax.tick_params(colors=MUTED)
    ax.set_title("Cartridge life at three fast-fluence ceilings (SC-BR-2)",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.legend(loc="lower right", fontsize=7.8, frameon=False)
    ax.text(0.0, -0.205,
            "Every split falls far below a multi-fpy lifetime part: the centrepost is a scheduled-replacement cartridge.",
            fontsize=7.8, color=MUTED, transform=ax.get_xaxis_transform())
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-033_fig2_life.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-033_fig2_life.svg"))
    plt.close(fig)


def fig3_cadence():
    rows = load("KFE-033_cadence.csv")
    pts = ["design", "mid-current"]
    swaps = {r["operating_point"]: float(r["swaps_fpy"]) for r in rows}
    avail = {r["operating_point"]: float(r["availability"]) for r in rows}
    ref = float(rows[0]["reference_cf"])

    fig, (axL, axR) = plt.subplots(1, 2, figsize=(7.6, 3.9))

    # left: replacement cadence
    sv = [swaps[p] for p in pts]
    axL.bar([0, 1], sv, width=0.56, color=[STEEL, GOLD], zorder=3)
    for i, v in enumerate(sv):
        axL.text(i, v + 0.08, f"{v:.1f}", ha="center", fontsize=10, color=INK, fontweight="bold")
    axL.set_xticks([0, 1])
    axL.set_xticklabels(["design\n9.66 MA", "mid-current\n8.78 MA"], fontsize=9, color=MUTED)
    axL.set_ylim(0, 5.6)
    axL.set_ylabel("replacement cadence (swaps fpy$^{-1}$)", fontsize=9.3, color=MUTED)
    axL.set_title("Replacement cadence", fontsize=10.2, color=INK, fontweight="bold", loc="left", pad=8)
    axL.text(0.02, -0.30, "design CAD regression 4.9 swaps fpy$^{-1}$ (BR-SX-12)",
             fontsize=7.4, color=MUTED, transform=axL.get_xaxis_transform())
    for s in ("top", "right"):
        axL.spines[s].set_visible(False)
    axL.spines["left"].set_color("#c9d2e0"); axL.spines["bottom"].set_color("#c9d2e0")
    axL.tick_params(colors=MUTED)

    # right: swap-limited fleet availability
    av = [avail[p] for p in pts]
    axR.bar([0, 1], av, width=0.56, color=[STEEL, GOLD], zorder=3)
    for i, v in enumerate(av):
        axR.text(i, v + 0.012, f"{v:.3f}", ha="center", fontsize=10, color=INK, fontweight="bold")
    axR.axhline(ref, color=PLASMA, lw=1.6, ls="--", zorder=4)
    axR.text(1.46, ref + 0.012, f"target {ref:.2f}", ha="right", fontsize=8.2, color="#9b2f6e")
    axR.set_xticks([0, 1])
    axR.set_xticklabels(["design\n0.22 fpy", "mid-current\n0.496 fpy"], fontsize=9, color=MUTED)
    axR.set_ylim(0, 0.78)
    axR.set_ylabel("swap-limited fleet availability", fontsize=9.3, color=MUTED)
    axR.set_title("Fleet availability (honest negative)", fontsize=10.2, color=INK, fontweight="bold", loc="left", pad=8)
    for s in ("top", "right"):
        axR.spines[s].set_visible(False)
    axR.spines["left"].set_color("#c9d2e0"); axR.spines["bottom"].set_color("#c9d2e0")
    axR.tick_params(colors=MUTED)

    fig.suptitle("Replacement cadence and swap-limited fleet availability (BR-SX-18, BR-SX-16)",
                 fontsize=11, color=INK, fontweight="bold", x=0.012, ha="left", y=0.995)
    fig.tight_layout(rect=(0, 0, 1, 0.94))
    fig.savefig(os.path.join(FIG, "KFE-033_fig3_cadence.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-033_fig3_cadence.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_fluence()
    fig2_life()
    fig3_cadence()
    print("KFE-033 figures regenerated into ../figures/ (png + svg).")
