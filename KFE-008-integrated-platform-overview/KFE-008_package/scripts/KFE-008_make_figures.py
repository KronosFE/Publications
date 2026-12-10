#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-008 (integrated platform overview), figure generator (Dec 2026 Edition, v2).

Regenerates the two package figures from the public data in ../data/, with no
network access and no proprietary inputs:

  Figure 1 (fig1)  the net tritium breeding ladder   (../data/KFE-008_breeding_ladder.csv)
  Figure 2 (fig2)  breeders required per burner       (../data/KFE-008_fleet_ratio.csv)

Brand palette only (navy + plasma-pink accent); no gradients, glows, or teal.

Run:  python3 KFE-008_make_figures.py      ->  ../figures/KFE-008_fig*.{png,svg}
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


def rows(fn):
    out = []
    for r in csv.DictReader(open(os.path.join(DATA, fn), encoding="utf-8")):
        if (r.get("config") or r.get("tbr_net") or "").startswith("#"):
            continue
        out.append(r)
    return out


def save(fig, stem):
    for ext in ("png", "svg"):
        fig.savefig(os.path.join(FIGS, f"{stem}.{ext}"), dpi=150, bbox_inches="tight")
    plt.close(fig)


def fig1_ladder():
    data = rows("KFE-008_breeding_ladder.csv")
    labels = [r["config"] for r in data]
    tbr = [float(r["net_TBR"]) for r in data]
    y = list(range(len(data)))[::-1]
    colors = [BLUE] * (len(data) - 1) + [PLASMA]
    fig, ax = plt.subplots(figsize=(7.4, 3.0))
    ax.barh(y, [t - 0.70 for t in tbr], left=0.70, color=colors, height=0.56, zorder=3)
    ax.axvline(1.05, color=GOLD, lw=1.4, ls="--", zorder=4)
    ax.text(1.05, len(data) - 0.4, "self-sufficiency · TBR 1.05", color=GOLD, fontsize=8, ha="center")
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=10)
    ax.set_xlim(0.70, 1.50)
    ax.set_xlabel("Net tritium breeding ratio (TBR)", fontsize=9)
    ax.set_title("Figure 2 · The net tritium breeding ladder", fontsize=11, color=NAVY, loc="left", weight="bold")
    for yi, t in zip(y, tbr):
        ax.text(t + 0.008, yi, f"{t:.3f}".rstrip("0").rstrip("."), va="center", fontsize=9, color=INK, weight="bold")
    ax.grid(axis="x", color=LINE, lw=0.6, zorder=0)
    ax.spines[["top", "right"]].set_visible(False)
    save(fig, "KFE-008_fig1_breeding_ladder")


def fig2_fleet():
    data = rows("KFE-008_fleet_ratio.csv")
    labels = [f"TBR {r['tbr_net']}" for r in data]
    n = [float(r["breeders_per_burner"]) for r in data]
    y = list(range(len(data)))[::-1]
    colors = [BLUE if r["tbr_net"] != "1.42" else PLASMA for r in data]
    fig, ax = plt.subplots(figsize=(7.4, 3.0))
    ax.barh(y, n, color=colors, height=0.56, zorder=3)
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=10)
    ax.set_xlim(0, 210)
    ax.set_xlabel("Breeders required per burner (indigenous He-3; lower is better)", fontsize=9)
    ax.set_title("Figure 4 · The fleet coupling and the lunar gate", fontsize=11, color=NAVY, loc="left", weight="bold")
    for yi, v in zip(y, n):
        ax.text(v + 3, yi, f"{int(v)}", va="center", fontsize=9, color=INK, weight="bold")
    ax.grid(axis="x", color=LINE, lw=0.6, zorder=0)
    ax.spines[["top", "right"]].set_visible(False)
    save(fig, "KFE-008_fig2_fleet_ratio")


if __name__ == "__main__":
    fig1_ladder()
    fig2_fleet()
    print("KFE-008 figures written to", FIGS)
