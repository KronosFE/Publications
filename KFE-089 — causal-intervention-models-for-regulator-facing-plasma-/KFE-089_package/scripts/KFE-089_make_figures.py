#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-089 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-089_fig1_clamp.{png,svg}      from  KFE-089_clamp.csv
  Figure 2  KFE-089_fig2_sobol.{png,svg}      from  KFE-089_sobol.csv
  Figure 3  KFE-089_fig3_detection.{png,svg}  from  KFE-089_detection.csv

Brand palette only: Kronos navy, steel, gold/ochre, a green for the in-target /
safe value, plasma-pink accent. No gradients / glows / teal. Only dependency:
matplotlib.

Run:  python3 KFE-089_make_figures.py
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


def fig1_clamp():
    rows = load("KFE-089_clamp.csv")
    labels = [r["policy"] for r in rows]
    peak = [float(r["max_betaN"]) for r in rows]
    cross = [int(r["crossings_of_100"]) for r in rows]
    colors = [GOLD, GREEN]

    fig, ax = plt.subplots(figsize=(7.50, 4.32))
    x = range(len(peak))
    ax.bar(x, peak, color=colors, width=0.56, zorder=3)
    ax.axhline(3.500, color=PLASMA_INK, lw=1.4, ls="--", zorder=2)
    ax.text(len(peak) - 0.5, 3.56, "betaN safety barrier = 3.500",
            fontsize=8.5, color=PLASMA_INK, ha="right", va="bottom")
    tags = [f"{cross[0]} of 100 crossings", f"{cross[1]} of 100 crossings"]
    for i, v in enumerate(peak):
        ax.text(i, v + 0.05, f"{v:.3f}".rstrip("0").rstrip("."),
                ha="center", va="bottom", fontsize=10, color=INK, fontweight="bold")
        ax.text(i, 0.12, tags[i], ha="center", va="bottom", fontsize=8.6,
                color="#fff", fontweight="bold")
    ax.set_xticks(list(x))
    ax.set_xticklabels(["unclamped greedy\n(u = 1.25)", "certified do(u) clamp\n(u in [1.061, 1.250])"],
                       fontsize=8.6)
    ax.set_ylabel("peak normalised pressure, betaN", color=INK)
    ax.set_title("A certified intervention caps the normalised pressure at the barrier",
                 color=INK, fontsize=11.5, loc="left")
    ax.set_ylim(0, 4.7)
    _frame(ax)
    _save(fig, "KFE-089_fig1_clamp")


def fig2_sobol():
    rows = [r for r in load("KFE-089_sobol.csv")]
    names = ["confinement\nH_98", "ion temp.\nT_i0", "breeding\nratio"]
    s1 = [float(r["S1"]) for r in rows]
    st = [float(r["ST"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.4, 4.2))
    x = range(len(names))
    w = 0.38
    xl = [i - w / 2 for i in x]
    xr = [i + w / 2 for i in x]
    ax.bar(xl, s1, width=w, color=STEEL, zorder=3, label="first-order S1")
    ax.bar(xr, st, width=w, color=GOLD, zorder=3, label="total S_T")
    # highlight the governing confinement factor
    ax.patches[0].set_color(GREEN)
    ax.patches[len(names)].set_color(PLASMA_INK)
    for i, v in enumerate(s1):
        ax.text(i - w / 2, v + 0.012, f"{v:.3f}", ha="center", va="bottom",
                fontsize=8, color=INK)
    for i, v in enumerate(st):
        ax.text(i + w / 2, v + 0.012, f"{v:.3f}", ha="center", va="bottom",
                fontsize=8, color=INK)
    ax.set_xticks(list(x))
    ax.set_xticklabels(names, fontsize=8.8)
    ax.set_ylabel("Sobol index of the breeder-Q / tritium variance", color=INK)
    ax.set_title("The confinement factor governs the gain: 88.5 percent of the variance",
                 color=INK, fontsize=11.5, loc="left")
    ax.set_ylim(0, 1.02)
    ax.legend(frameon=False, fontsize=8.6, loc="upper right")
    _frame(ax)
    _save(fig, "KFE-089_fig2_sobol")


def fig3_detection():
    rows = load("KFE-089_detection.csv")
    names = ["strain-rate", "magnetization", "learned GNN", "fused"]
    auc = [float(r["AUC"]) for r in rows]
    tpr = [float(r["TPR_at_1pct_FPR"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.4, 4.2))
    x = range(len(names))
    w = 0.38
    xl = [i - w / 2 for i in x]
    xr = [i + w / 2 for i in x]
    bars_a = ax.bar(xl, auc, width=w, color=STEEL, zorder=3, label="AUC")
    bars_t = ax.bar(xr, tpr, width=w, color=GOLD, zorder=3, label="TPR @ 1% FPR")
    bars_a[-1].set_color(GREEN)
    bars_t[-1].set_color(PLASMA_INK)
    for i, v in enumerate(auc):
        ax.text(i - w / 2, v + 0.012, f"{v:.3f}", ha="center", va="bottom",
                fontsize=8, color=INK)
    for i, v in enumerate(tpr):
        ax.text(i + w / 2, v + 0.012, f"{v:.3f}", ha="center", va="bottom",
                fontsize=8, color=INK)
    ax.set_xticks(list(x))
    ax.set_xticklabels(names, fontsize=8.6)
    ax.set_ylabel("area under ROC  /  true-positive rate", color=INK)
    ax.set_title("The attributable state estimate the intervention acts on",
                 color=INK, fontsize=11.5, loc="left")
    ax.set_ylim(0, 1.08)
    ax.legend(frameon=False, fontsize=8.6, loc="lower right")
    _frame(ax)
    _save(fig, "KFE-089_fig3_detection")


def main():
    os.makedirs(FIG, exist_ok=True)
    fig1_clamp()
    fig2_sobol()
    fig3_detection()
    print("KFE-089: figures regenerated into", os.path.relpath(FIG))


if __name__ == "__main__":
    main()
