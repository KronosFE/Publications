#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-078 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-078_fig1_recon.{png,svg}    from  KFE-078_recon.csv
  Figure 2  KFE-078_fig2_roc.{png,svg}      from  KFE-078_roc.csv
  Figure 3  KFE-078_fig3_radhard.{png,svg}  from  KFE-078_radhard.csv

Brand palette only: Kronos navy, steel, gold/ochre, a green for the in-target /
retained value, plasma-pink accent. No gradients / glows / teal. Only dependency:
matplotlib.

Run:  python3 KFE-078_make_figures.py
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


def fig1_recon():
    rows = load("KFE-078_recon.csv")
    labels = [r["metric"] for r in rows]
    vals = [float(r["value_percent"]) for r in rows]
    kinds = [r["kind"] for r in rows]
    cmap = {"achieved": GREEN, "consistency": STEEL, "target": LINE,
            "prior": GOLD, "max": PLASMA_INK}
    colors = [cmap.get(k, STEEL) for k in kinds]

    fig, ax = plt.subplots(figsize=(7.50, 4.32))
    x = range(len(vals))
    ax.bar(x, vals, color=colors, width=0.62, zorder=3)
    ax.axhline(1.0, color=LINE, lw=1.3, ls="--", zorder=2)
    ax.text(len(vals) - 0.5, 1.06, "1% acceptance target (C1)",
            fontsize=8, color=MUTED, ha="right", va="bottom")
    for i, v in enumerate(vals):
        ax.text(i, v + 0.08, f"{v:.3f}".rstrip("0").rstrip(".") + "%",
                ha="center", va="bottom", fontsize=8.5, color=INK, fontweight="bold")
    short = ["RMS flux\nerror", "acceptance\ntarget", "prior\nattempt",
             "GS operator\nresidual", "max error\n(X-point)"]
    ax.set_xticks(list(x))
    ax.set_xticklabels(short[:len(vals)], fontsize=8.2)
    ax.set_ylabel("error, % of flux range", color=INK)
    ax.set_title("Equilibrium reconstruction accuracy against FreeGS",
                 color=INK, fontsize=12, loc="left")
    ax.set_ylim(0, 5.2)
    _frame(ax)
    _save(fig, "KFE-078_fig1_recon")


def fig2_roc():
    rows = load("KFE-078_roc.csv")
    names = ["strain-rate", "magnetization", "learned GNN", "fused"]
    auc = [float(r["AUC"]) for r in rows]
    tpr = [float(r["TPR_at_1pct_FPR"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.4, 4.2))
    x = range(len(names))
    w = 0.38
    xl = [i - w / 2 for i in x]
    xr = [i + w / 2 for i in x]
    bars_a = ax.bar(xl, auc, width=w, color=STEEL, zorder=3, label="AUC")
    bars_t = ax.bar(xr, tpr, width=w, color=GOLD, zorder=3,
                    label="TPR @ 1% FPR")
    # highlight the fused bars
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
    ax.set_title("Precursor discrimination: the fusion pays in the low-false-alarm corner",
                 color=INK, fontsize=11.5, loc="left")
    ax.set_ylim(0, 1.08)
    ax.legend(frameon=False, fontsize=8.6, loc="lower right")
    _frame(ax)
    _save(fig, "KFE-078_fig2_roc")


def fig3_radhard():
    rows = load("KFE-078_radhard.csv")
    k = [float(r["degradation_factor"]) for r in rows]
    fused = [float(r["AUC_fused"]) for r in rows]
    nv = [float(r["AUC_nv_alone"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.4, 4.2))
    ax.axhspan(0.95, 1.0, color="#eef3ec", zorder=0)
    ax.axhline(0.95, color=GREEN, lw=1.3, ls="--", zorder=2)
    ax.text(1.05, 0.953, "0.95 acceptance floor (C5)", fontsize=8, color=GREEN,
            va="bottom")
    ax.plot(k, fused, "-o", color=STEEL, lw=2.3, ms=5, zorder=3,
            label="fused mesh + model-fusion backup")
    ax.plot(k, nv, "-s", color=GOLD, lw=2.3, ms=5, zorder=3,
            label="NV channel alone")
    ax.plot([39], [0.950], "o", color=PLASMA_INK, ms=8, zorder=4)
    ax.annotate("holds the floor to 39x", (39, 0.950), xytext=(7.5, 0.905),
                fontsize=8.5, color=PLASMA_INK,
                arrowprops=dict(arrowstyle="->", color=PLASMA_INK, lw=1.0))
    ax.set_xscale("log")
    ax.set_xlabel("NV-channel degradation factor", color=INK)
    ax.set_ylabel("precursor AUC (fused)", color=INK)
    ax.set_title("Radiation-degraded retention: the protective function survives sensor loss",
                 color=INK, fontsize=11.5, loc="left")
    ax.set_xlim(1, 46)
    ax.set_ylim(0.58, 1.005)
    ax.legend(frameon=False, fontsize=8.6, loc="upper right")
    _frame(ax)
    _save(fig, "KFE-078_fig3_radhard")


def main():
    os.makedirs(FIG, exist_ok=True)
    fig1_recon()
    fig2_roc()
    fig3_radhard()
    print("KFE-078: figures regenerated into", os.path.relpath(FIG))


if __name__ == "__main__":
    main()
