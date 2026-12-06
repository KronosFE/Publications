#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-093 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-093_fig1_clamp.{png,svg}   from  KFE-093_clamp.csv
  Figure 2  KFE-093_fig2_ladder.{png,svg}  from  KFE-093_ladder.csv
  Figure 3  KFE-093_fig3_cbfqp.{png,svg}   from  KFE-093_cbfqp.csv

Brand palette only: Kronos navy, steel, gold/ochre, a green for the
in-bound / demonstrated value, plasma-pink accent. No gradients / glows / teal.
Only dependency: matplotlib.

Run:  python3 KFE-093_make_figures.py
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
    rows = load("KFE-093_clamp.csv")
    greedy = next(r for r in rows if r["kind"] == "greedy")
    clamped = next(r for r in rows if r["kind"] == "clamped")
    bound = float(next(r for r in rows if r["kind"] == "bound")["peak_betaN"])

    fig, (axL, axR) = plt.subplots(1, 2, figsize=(7.60, 4.10))

    # (a) peak normalised beta
    names = ["unclamped\n(greedy)", "clamped\n(CBF-QP)"]
    peaks = [float(greedy["peak_betaN"]), float(clamped["peak_betaN"])]
    axL.bar([0, 1], peaks, color=[GOLD, GREEN], width=0.6, zorder=3)
    axL.axhline(bound, color=LINE, lw=1.3, ls="--", zorder=2)
    axL.text(-0.46, bound + 0.07, "certified beta_N = 3.5 bound", fontsize=8,
             color=MUTED, ha="left", va="bottom")
    for i, v in enumerate(peaks):
        axL.text(i, v + 0.06, f"{v:.3f}", ha="center", va="bottom",
                 fontsize=9, color=INK, fontweight="bold")
    axL.set_xticks([0, 1])
    axL.set_xticklabels(names, fontsize=8.6)
    axL.set_ylabel("peak normalised beta", color=INK)
    axL.set_ylim(0, 4.7)
    axL.set_title("(a) peak normalised beta", color=INK, fontsize=10.5, loc="left")
    _frame(axL)

    # (b) forward-invariance violations per 100 trajectories
    viol = [int(greedy["violations_per_100"]), int(clamped["violations_per_100"])]
    axR.bar([0, 1], viol, color=[GOLD, GREEN], width=0.6, zorder=3)
    for i, v in enumerate(viol):
        axR.text(i, v + 1.2, f"{v}/100", ha="center", va="bottom",
                 fontsize=9, color=INK, fontweight="bold")
    axR.set_xticks([0, 1])
    axR.set_xticklabels(names, fontsize=8.6)
    axR.set_ylabel("violations per 100 trajectories", color=INK)
    axR.set_ylim(0, 60)
    axR.set_title("(b) forward-invariance violations", color=INK, fontsize=10.5, loc="left")
    _frame(axR)

    fig.suptitle("The demonstrated certified clamp (KX-L1-A13): 0 of 100 violations, h_min +0.000",
                 color=INK, fontsize=11.5, x=0.012, ha="left")
    fig.tight_layout(rect=(0, 0, 1, 0.95))
    _save(fig, "KFE-093_fig1_clamp")


def fig2_ladder():
    rows = load("KFE-093_ladder.csv")
    cmap = {"design": STEEL, "clamp": GREEN, "nowall": GOLD, "rwm": PLASMA_INK}
    fig, ax = plt.subplots(figsize=(7.40, 4.20))

    # clamp-guaranteed band from 0 to the bound
    bound = float(next(r for r in rows if r["kind"] == "clamp")["betaN"])
    ax.axhspan(0, bound, color="#eef3ec", zorder=0)
    for r in rows:
        y = float(r["betaN"])
        c = cmap.get(r["kind"], STEEL)
        ls = "-" if r["kind"] in ("design", "clamp") else "--"
        ax.axhline(y, color=c, lw=2.0, ls=ls, zorder=3)
        ax.text(0.015, y + 0.04, f"{r['level']}  (beta_N {r['betaN']})",
                fontsize=8.6, color=c, va="bottom", fontweight="bold")
    ax.text(0.985, bound - 0.12, "clamp-guaranteed operating band",
            fontsize=8.2, color=GREEN, ha="right", va="top")
    ax.set_ylim(0, 6.0)
    ax.set_xlim(0, 1)
    ax.set_xticks([])
    ax.set_ylabel("normalised beta", color=INK)
    ax.set_title("Normalised-beta headroom defended by the certified clamp",
                 color=INK, fontsize=11.5, loc="left")
    _frame(ax)
    _save(fig, "KFE-093_fig2_ladder")


def fig3_cbfqp():
    rows = load("KFE-093_cbfqp.csv")
    h = [float(r["barrier_h"]) for r in rows]
    u = [float(r["u_applied"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.40, 4.20))
    ax.axhspan(1.061, 1.250, color="#eef2f8", zorder=0)
    ax.plot(h, u, "-o", color=STEEL, lw=2.3, ms=4.5, zorder=3,
            label="applied multiplier u = CBF projection of the request")
    ax.axhline(1.250, color=GOLD, lw=1.2, ls="--", zorder=2)
    ax.text(0.98, 1.252, "greedy request u = 1.250", fontsize=8, color=GOLD,
            ha="right", va="bottom")
    ax.axhline(1.061, color=GREEN, lw=1.2, ls="--", zorder=2)
    ax.text(0.02, 1.063, "boundary correction u = 1.061", fontsize=8, color=GREEN,
            ha="left", va="bottom")
    ax.plot([0.0], [1.061], "o", color=PLASMA_INK, ms=8, zorder=4)
    ax.annotate("barrier at zero: minimally-invasive correction",
                (0.0, 1.061), xytext=(0.22, 1.095), fontsize=8.4, color=PLASMA_INK,
                arrowprops=dict(arrowstyle="->", color=PLASMA_INK, lw=1.0))
    ax.set_xlabel("barrier value  h  (0 = at the safety boundary)", color=INK)
    ax.set_ylabel("applied control multiplier  u", color=INK)
    ax.set_title("The minimally-invasive CBF-QP filter: bounded authority, floor u=0.5 untouched",
                 color=INK, fontsize=11.0, loc="left")
    ax.set_xlim(0, 1.0)
    ax.set_ylim(1.00, 1.30)
    ax.legend(frameon=False, fontsize=8.4, loc="lower right")
    _frame(ax)
    _save(fig, "KFE-093_fig3_cbfqp")


def main():
    os.makedirs(FIG, exist_ok=True)
    fig1_clamp()
    fig2_ladder()
    fig3_cbfqp()
    print("KFE-093: figures regenerated into", os.path.relpath(FIG))


if __name__ == "__main__":
    main()
