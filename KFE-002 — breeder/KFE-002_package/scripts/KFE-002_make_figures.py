#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-002 (Hyperion breeder), figure generator (Dec 2026 Edition, v2).

Regenerates the two package figures from the public data in ../data/, with no
network access and no proprietary inputs:

  Figure 1  negative-triangularity turbulence suppression  (../data/KFE-002_nt_confinement.csv)
  Figure 2  the tritium breeding ladder                    (../data/KFE-002_breeding_ladder.csv)

Brand palette only (navy + plasma-pink accent); no gradients, glows, or teal.

Run:  python3 KFE-002_make_figures.py      ->  ../figures/KFE-002_fig*.{png,svg}
Requires: matplotlib (the CSV reads with the standard library).
"""
import csv, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.normpath(os.path.join(HERE, "..", "data"))
FIGS = os.path.normpath(os.path.join(HERE, "..", "figures"))

NAVY = "#12233f"
BLUE = "#1e3a6a"
GOLD = "#b8882e"
PLASMA = "#F24FAA"
INK = "#101724"
MUTED = "#5a6472"
LINE = "#d9dce2"

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "text.color": INK, "axes.edgecolor": MUTED, "axes.labelcolor": INK,
    "xtick.color": MUTED, "ytick.color": MUTED, "figure.facecolor": "white",
    "axes.facecolor": "white", "savefig.facecolor": "white",
})


def save(fig, stem):
    for ext in ("png", "svg"):
        fig.savefig(os.path.join(FIGS, f"{stem}.{ext}"), dpi=150, bbox_inches="tight")
    plt.close(fig)


def fig1_nt():
    rows = list(csv.DictReader(open(os.path.join(DATA, "KFE-002_nt_confinement.csv"), encoding="utf-8")))
    labels = [r["scale_label"] for r in rows]
    lo = [float(r["suppression_low"]) for r in rows]
    hi = [float(r["suppression_high"]) for r in rows]
    mid = [(a + b) / 2 for a, b in zip(lo, hi)]
    y = list(range(len(rows)))[::-1]
    fig, ax = plt.subplots(figsize=(7.4, 2.8))
    ax.barh(y, mid, color=PLASMA, height=0.52, zorder=3)
    for yi, a, b in zip(y, lo, hi):
        ax.plot([a, b], [yi, yi], color=NAVY, lw=2.2, zorder=4)
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=10)
    ax.set_xlim(0, 100)
    ax.set_xlabel("Reduction in saturated turbulent heat flux vs positive-triangularity twin (%)", fontsize=9)
    ax.set_title("Figure 1 · The negative-triangularity confinement lever", fontsize=11, color=NAVY, loc="left", weight="bold")
    for yi, m, a, b in zip(y, mid, lo, hi):
        ax.text(b + 2, yi, f"{int(a)}–{int(b)}%", va="center", fontsize=9, color=INK, weight="bold")
    ax.grid(axis="x", color=LINE, lw=0.6, zorder=0)
    ax.spines[["top", "right"]].set_visible(False)
    save(fig, "KFE-002_fig1_nt_confinement")


def fig2_ladder():
    rows = list(csv.DictReader(open(os.path.join(DATA, "KFE-002_breeding_ladder.csv"), encoding="utf-8")))
    labels = [r["config"] for r in rows]
    tbr = [float(r["net_TBR"]) for r in rows]
    y = list(range(len(rows)))[::-1]
    colors = [BLUE] * (len(rows) - 1) + [PLASMA]
    fig, ax = plt.subplots(figsize=(7.4, 3.0))
    ax.barh(y, [t - 1.0 for t in tbr], left=1.0, color=colors, height=0.56, zorder=3)
    ax.axvline(1.0, color=MUTED, lw=1.2, zorder=4)
    ax.axvline(1.2097, color=GOLD, lw=1.4, ls="--", zorder=4)
    ax.text(1.2097, len(rows) - 0.4, "export bar · TBR 1.2097", color=GOLD, fontsize=8, ha="center")
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=10)
    ax.set_xlim(1.0, 1.5)
    ax.set_xlabel("Net tritium breeding ratio (TBR)", fontsize=9)
    ax.set_title("Figure 2 · The tritium breeding ladder", fontsize=11, color=NAVY, loc="left", weight="bold")
    for yi, t in zip(y, tbr):
        ax.text(t + 0.006, yi, f"{t:.3f}".rstrip("0").rstrip("."), va="center", fontsize=9, color=INK, weight="bold")
    ax.grid(axis="x", color=LINE, lw=0.6, zorder=0)
    ax.spines[["top", "right"]].set_visible(False)
    save(fig, "KFE-002_fig2_breeding_ladder")


if __name__ == "__main__":
    fig1_nt()
    fig2_ladder()
    print("KFE-002 figures written to", FIGS)
