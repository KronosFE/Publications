#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-091 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-091_fig1_auc.{png,svg}            from  KFE-091_auc.csv
  Figure 2  KFE-091_fig2_observability.{png,svg}  from  KFE-091_observability.csv
  Figure 3  KFE-091_fig3_nvdeg.{png,svg}          from  KFE-091_nvdeg.csv

Brand palette only: Kronos navy, steel, gold/ochre, a green for the in-target /
retained value, plasma-pink accent. No gradients / glows / teal. Only dependency:
matplotlib.

Run:  python3 KFE-091_make_figures.py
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


def _num(s):
    try:
        return float(s)
    except (TypeError, ValueError):
        return None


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


def fig1_auc():
    rows = load("KFE-091_auc.csv")
    names = ["strain-rate", "magnetization", "learned GNN", "fused"]
    auc = [float(r["AUC"]) for r in rows]
    tpr = [_num(r["TPR_at_1pct_FPR"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.4, 4.3))
    x = range(len(names))
    w = 0.38
    xl = [i - w / 2 for i in x]
    xr = [i + w / 2 for i in x]
    ax.bar(xl, auc, width=w, color=STEEL, zorder=3, label="AUC")
    tpr_x = [i + w / 2 for i, v in zip(x, tpr) if v is not None]
    tpr_v = [v for v in tpr if v is not None]
    ax.bar(tpr_x, tpr_v, width=w, color=GOLD, zorder=3, label="TPR @ 1% FPR")
    # highlight the fused bars (last group)
    ax.bar(xl[-1], auc[-1], width=w, color=GREEN, zorder=4)
    if tpr[-1] is not None:
        ax.bar(xr[-1], tpr[-1], width=w, color=PLASMA_INK, zorder=4)
    for i, v in enumerate(auc):
        ax.text(i - w / 2, v + 0.012, f"{v:.3f}", ha="center", va="bottom",
                fontsize=8, color=INK)
    for i, v in enumerate(tpr):
        if v is not None:
            ax.text(i + w / 2, v + 0.012, f"{v:.3f}", ha="center", va="bottom",
                    fontsize=8, color=INK)
    ax.set_xticks(list(x))
    ax.set_xticklabels(names, fontsize=8.6)
    ax.set_ylabel("area under ROC  /  true-positive rate", color=INK)
    ax.set_title("Real-time estimator performance: the fusion pays in the trip corner",
                 color=INK, fontsize=11.5, loc="left")
    ax.set_ylim(0, 1.08)
    ax.legend(frameon=False, fontsize=8.6, loc="lower right")
    _frame(ax)
    _save(fig, "KFE-091_fig1_auc")


def fig2_observability():
    rows = load("KFE-091_observability.csv")
    n = [float(r["n_diagnostics"]) for r in rows]
    r2 = [float(r["mean_R2"]) for r in rows]
    anchor = [(float(r["n_diagnostics"]), float(r["mean_R2"]))
              for r in rows if r.get("is_anchor") == "1"]

    fig, ax = plt.subplots(figsize=(7.4, 4.2))
    ax.axhline(0.86, color=GREEN, lw=1.3, ls="--", zorder=2)
    ax.text(10, 0.868, "mean R² ≈ 0.86", fontsize=8.5, color=GREEN,
            ha="right", va="bottom")
    ax.plot(n, r2, "-o", color=STEEL, lw=2.3, ms=4.5, zorder=3)
    for ax0, ay0 in anchor:
        ax.plot([ax0], [ay0], "o", color=PLASMA_INK, ms=9, zorder=4)
        ax.annotate("six diagnostics, R² 0.86", (ax0, ay0), xytext=(6.4, 0.66),
                    fontsize=8.5, color=PLASMA_INK,
                    arrowprops=dict(arrowstyle="->", color=PLASMA_INK, lw=1.0))
    ax.set_xlabel("number of diagnostics", color=INK)
    ax.set_ylabel("mean coefficient of determination R²", color=INK)
    ax.set_title("Observability of the controller-relevant internal state",
                 color=INK, fontsize=11.5, loc="left")
    ax.set_xlim(1.6, 10.4)
    ax.set_ylim(0.3, 1.0)
    _frame(ax)
    _save(fig, "KFE-091_fig2_observability")


def fig3_nvdeg():
    rows = load("KFE-091_nvdeg.csv")
    k = [float(r["degradation_factor"]) for r in rows]
    fused = [float(r["AUC_fused"]) for r in rows]
    nv = [float(r["AUC_nv_alone"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.4, 4.2))
    ax.axhspan(0.95, 1.0, color="#eef3ec", zorder=0)
    ax.axhline(0.95, color=GREEN, lw=1.3, ls="--", zorder=2)
    ax.text(1.05, 0.953, "0.95 acceptance floor (SH-037)", fontsize=8, color=GREEN,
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
    _save(fig, "KFE-091_fig3_nvdeg")


def main():
    os.makedirs(FIG, exist_ok=True)
    fig1_auc()
    fig2_observability()
    fig3_nvdeg()
    print("KFE-091: figures regenerated into", os.path.relpath(FIG))


if __name__ == "__main__":
    main()
