#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-058 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-058_fig1_offset.{png,svg}      from  KFE-058_surrogate_offset.csv
  Figure 2  KFE-058_fig2_confirmed.{png,svg}   from  KFE-058_dft_confirmed.csv
  Figure 3  KFE-058_fig3_activation.{png,svg}  from  KFE-058_activation.csv

Brand palette only: Kronos navy, gold/ochre, plasma-pink accent, a green for the
selected / good value. No gradients / glows / teal. Only dependency: matplotlib.

Run:  python3 KFE-058_make_figures.py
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


def fig1_offset():
    rows = load("KFE-058_surrogate_offset.csv")
    names = [r["family"] for r in rows]
    vals = [float(r["offset_eV_atom"]) for r in rows]
    colors = [PLASMA_INK if r["outlier"] == "yes" else STEEL for r in rows]

    fig, ax = plt.subplots(figsize=(7.6, 3.8))
    y = list(range(len(vals)))[::-1]
    # typical over-binding band 0.1 to 0.3 eV/atom (on the negative, over-bound side)
    ax.axvspan(-0.3, -0.1, color="#eef3ec", zorder=0)
    ax.axvline(0.0, color="#c9d2e0", lw=1.0, zorder=1)
    ax.barh(y, vals, color=colors, height=0.6, zorder=3)
    for yi, v, r in zip(y, vals, rows):
        c = PLASMA_INK if r["outlier"] == "yes" else STEEL
        ax.text(v - 0.006, yi, ("%+.2f" % v), va="center", ha="right", fontsize=8.4, color=c, fontweight="bold")

    ax.set_yticks(y)
    ax.set_yticklabels(names, fontsize=8.8)
    ax.set_xlim(-0.47, 0.055)
    ax.set_xlabel("measured surrogate offset  E(CHGNet) - E(DFT)  (eV / atom)", fontsize=9.5, color=MUTED)
    ax.set_title("The measured surrogate error: CHGNet runs over-bound (BR-L2-A9)",
                 fontsize=10.2, color=INK, fontweight="bold", loc="left", pad=16)
    _frame(ax)
    # band label at the top of the plot (blended transform: x in data, y in axes)
    ax.text(-0.2, 1.015, "typical over-binding band 0.1 to 0.3 eV/atom",
            transform=ax.get_xaxis_transform(), fontsize=7.8, color=GREEN, va="bottom", ha="center")
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-058_fig1_offset.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-058_fig1_offset.svg"))
    plt.close(fig)


def fig2_confirmed():
    rows = load("KFE-058_dft_confirmed.csv")
    names = [r["composition"] for r in rows]
    vals = [float(r["E_f_DFT_eV_atom"]) for r in rows]
    colors = []
    for r in rows:
        if r["flagship"] == "yes":
            colors.append(GREEN)
        elif r["palette"] == "Ta-free":
            colors.append(GOLD)
        else:
            colors.append(STEEL)

    fig, ax = plt.subplots(figsize=(7.6, 4.2))
    y = list(range(len(vals)))[::-1]
    # near-neutral acceptance band |E_f| < 0.05
    ax.axvspan(-0.05, 0.05, color="#eef3ec", zorder=0)
    ax.axvline(0.0, color="#c9d2e0", lw=1.0, zorder=1)
    ax.barh(y, vals, color=colors, height=0.6, zorder=3)
    for yi, v, r in zip(y, vals, rows):
        off = 0.0016 if v >= 0 else -0.0016
        ha = "left" if v >= 0 else "right"
        c = GREEN if r["flagship"] == "yes" else (GOLD if r["palette"] == "Ta-free" else STEEL)
        lbl = ("%+.4f" % v).rstrip("0").rstrip(".")
        ax.text(v + off, yi, lbl, va="center", ha=ha, fontsize=8.0, color=c, fontweight="bold")

    ax.set_yticks(y)
    ax.set_yticklabels(names, fontsize=8.4)
    ax.set_xlim(-0.03, 0.035)
    ax.set_xlabel("DFT-confirmed formation energy (eV / atom)", fontsize=9.5, color=MUTED)
    ax.set_title("Stage 2: DFT re-bases the leads to near-neutral (BR-L2-A35)",
                 fontsize=10.2, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    ax.text(0.016, 0.97, "shaded: near-neutral\nacceptance band\n|E_f| < 0.05 eV/atom\ngreen flagship, navy Ta-bearing,\nochre Ta-free",
            transform=ax.transAxes, fontsize=7.2, color=MUTED, va="top", ha="left")
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-058_fig2_confirmed.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-058_fig2_confirmed.svg"))
    plt.close(fig)


def fig3_activation():
    rows = load("KFE-058_activation.csv")
    times = [1, 10, 100]
    fig, ax = plt.subplots(figsize=(7.6, 3.8))
    for r in rows:
        levels = [int(r["class_level_1yr"]), int(r["class_level_10yr"]), int(r["class_level_100yr"])]
        clean = r["long_lived_fraction"] == "0.0"
        color = GREEN if clean else PLASMA_INK
        ls = "-" if clean else "--"
        lw = 2.6 if clean else 2.0
        label = r["material"] + ("  (long-lived fraction 0.0)" if clean else "  (long-lived fraction 1.0)")
        ax.plot(times, levels, ls, color=color, lw=lw, marker="o", markersize=7, zorder=3, label=label)

    ax.set_xscale("log")
    ax.set_xlim(0.7, 160)
    ax.set_xticks(times)
    ax.set_xticklabels(["1 yr", "10 yr", "100 yr"], fontsize=9)
    ax.set_ylim(-0.4, 3.4)
    ax.set_yticks([0, 1, 2, 3])
    ax.set_yticklabels(["clearable", "very-low", "low-level (LLW)", "intermediate+ (ILW+)"], fontsize=8.6)
    ax.set_xlabel("cooling time (log)", fontsize=9.5, color=MUTED)
    ax.set_title("Stage 3: the activation down-select, clean palette clears, dirty does not (ENV-A2)",
                 fontsize=9.8, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    ax.axhspan(-0.4, 0.4, color="#eef3ec", zorder=0)
    ax.text(1.0, 0.12, "clearable endpoint", fontsize=7.6, color=GREEN, va="center")
    ax.legend(loc="center right", fontsize=7.6, frameon=False)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-058_fig3_activation.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-058_fig3_activation.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_offset()
    fig2_confirmed()
    fig3_activation()
    print("KFE-058 figures regenerated into ../figures/ (png + svg).")
