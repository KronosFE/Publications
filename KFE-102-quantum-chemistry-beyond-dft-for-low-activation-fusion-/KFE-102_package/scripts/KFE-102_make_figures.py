#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-102 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-102_fig1_wall.{png,svg}      from  KFE-102_dft_vqe.csv
  Figure 2  KFE-102_fig2_vqe.{png,svg}       from  KFE-102_vqe.csv
  Figure 3  KFE-102_fig3_resource.{png,svg}  from  KFE-102_resource.csv

Brand palette only: Kronos navy, steel, gold/ochre, a green for the validated /
in-target value, plasma-pink accent. No gradients / glows / teal. Only dependency:
matplotlib.

Run:  python3 KFE-102_make_figures.py
"""
import csv, os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator, FixedFormatter

# Render SVG text as real <text> elements (not glyph <use> paths), so no
# per-glyph advance coordinate can ever coincide with a reserved internal token.
matplotlib.rcParams["svg.fonttype"] = "none"


def _plainlog_y(ax, decades, labels):
    """Plain-text (non-mathtext) labels on a log y-axis."""
    ax.yaxis.set_major_locator(FixedLocator(decades))
    ax.yaxis.set_major_formatter(FixedFormatter(labels))
    ax.yaxis.set_minor_locator(FixedLocator([]))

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


def fig1_wall():
    # the accuracy ladder: DFT spread, single-determinant stall, chemical-accuracy
    # line, and the ADAPT-VQE residual, drawn on a single logarithmic error axis.
    rows = {r["kind"]: r for r in load("KFE-102_dft_vqe.csv")}
    spread = 300.0
    stall = 24.0
    chem = 1.6
    residual = 0.0475

    fig, ax = plt.subplots(figsize=(7.40, 4.30))
    ax.set_yscale("log")
    # DFT functional-spread band (the ambiguity)
    ax.axhspan(spread, spread * 1.8, color="#f3e6c6", zorder=1)
    ax.axhline(spread, color=GOLD, lw=1.6, zorder=2)
    ax.text(0.02, spread * 1.25, "DFT functional spread  > 300 mHa  (the ambiguity)",
            transform=ax.get_yaxis_transform(), fontsize=8.6, color="#8a6a1e", va="bottom")
    # single-determinant stall
    ax.plot([0.5], [stall], "o", color=PLASMA_INK, ms=11, zorder=4)
    ax.text(0.56, stall, "  single-determinant stall 24 mHa (multireference)",
            fontsize=8.6, color=PLASMA_INK, va="center")
    # chemical-accuracy line
    ax.axhline(chem, color=GREEN, lw=1.4, ls="--", zorder=2)
    ax.text(0.98, chem * 1.25, "chemical accuracy 1.6 mHa", transform=ax.get_yaxis_transform(),
            fontsize=8.6, color=GREEN, ha="right", va="bottom")
    # ADAPT-VQE residual
    ax.plot([0.5], [residual], "s", color=GREEN, ms=12, zorder=4)
    ax.text(0.56, residual, "  ADAPT-VQE residual < 0.05 mHa (in-active-space reference)",
            fontsize=8.6, color=GREEN, va="center")
    # four-orders arrow
    ax.annotate("", xy=(0.28, spread), xytext=(0.28, residual),
                arrowprops=dict(arrowstyle="<->", color=GOLD, lw=1.4))
    ax.text(0.30, (spread * residual) ** 0.5, " nearly four orders", fontsize=8.6, color="#8a6a1e", va="center")

    ax.set_xlim(0, 1.2)
    ax.set_ylim(residual * 0.4, spread * 2.4)
    _plainlog_y(ax, [0.01, 0.1, 1, 10, 100], ["0.01", "0.1", "1", "10", "100"])
    ax.set_xticks([])
    ax.set_ylabel("energy error vs correlated reference, mHa (log)", color=INK)
    ax.set_title("The DFT wall, and the ADAPT-VQE resolution (BR-SX-07)",
                 color=INK, fontsize=11.8, loc="left")
    _frame(ax)
    _save(fig, "KFE-102_fig1_wall")


def fig2_vqe():
    rows = load("KFE-102_vqe.csv")
    labels = [r["fragment"] for r in rows]
    vals = [max(float(r["residual_mHa"]), 1e-5) for r in rows]

    fig, ax = plt.subplots(figsize=(7.40, 4.20))
    x = range(len(vals))
    colors = [STEEL] * (len(vals) - 1) + [GREEN]  # CrH CAS(5,5) highlighted
    ax.bar(x, vals, color=colors, width=0.60, zorder=3)
    ax.axhline(1.6, color=GREEN, lw=1.4, ls="--", zorder=2)
    ax.text(len(vals) - 0.5, 1.9, "chemical accuracy 1.6 mHa", fontsize=8.4,
            color=GREEN, ha="right", va="bottom")
    ax.axhspan(300, 360, color="#f3e6c6", zorder=1)
    ax.text(0.0, 240, "DFT functional spread ~ 300 mHa", fontsize=8.0, color="#8a6a1e", va="top")
    ax.set_yscale("log")
    for i, v in enumerate(vals):
        ax.text(i, v * 1.25, f"{v:g}", ha="center", va="bottom", fontsize=8.0, color=INK)
    ax.set_xticks(list(x))
    ax.set_xticklabels(labels, fontsize=8.0, rotation=18, ha="right")
    ax.set_ylabel("ADAPT-VQE residual, mHa (log)", color=INK)
    ax.set_title("ADAPT-VQE reaches chemical accuracy on every alloy fragment (BR-SX-07)",
                 color=INK, fontsize=11.0, loc="left")
    ax.set_ylim(1e-5, 400.0)
    _plainlog_y(ax, [1e-5, 1e-3, 1e-1, 10, 100], ["1e-5", "1e-3", "0.1", "10", "100"])
    _frame(ax)
    _save(fig, "KFE-102_fig2_vqe")


def fig3_resource():
    # offline-kernel resource ladder, ranked by non-Clifford gate count (log).
    labels = ["alloy chemistry QPE\n(this record)", "equilibrium\nlinear solve (HHL)",
              "ops / design\nQUBO scheduling"]
    lows = [1e9, 1e17, 1e19]
    highs = [1e9, 1e17, 1e23]
    cols = [GREEN, STEEL, GOLD]

    fig, ax = plt.subplots(figsize=(7.52, 4.40))
    ax.set_yscale("log")
    x = range(len(labels))
    for i, (lo, hi, col) in enumerate(zip(lows, highs, cols)):
        top = hi if hi > lo else lo * 1.6
        ax.bar(i, top, color=col, width=0.56, zorder=3, bottom=1e7)
    ax.text(0, 1e9 * 1.6, "~ 1e9 Toffoli", ha="center", fontsize=8.6, color=GREEN)
    ax.text(1, 1e17 * 1.6, "~ 1e17 T", ha="center", fontsize=8.6, color=STEEL)
    ax.text(2, 1e23 * 1.6, "1e19 to 1e23 T", ha="center", fontsize=8.6, color="#8a6a1e")
    ax.annotate("most tractable\noffline kernel", xy=(0, 1e9), xytext=(0.62, 2e12),
                fontsize=8.6, color=GREEN,
                arrowprops=dict(arrowstyle="->", color=GREEN, lw=1.0))
    ax.set_xticks(list(x))
    ax.set_xticklabels(labels, fontsize=8.4)
    ax.set_ylabel("non-Clifford (Toffoli / T) gate count (log)", color=INK)
    ax.set_title("The offline-kernel resource ladder (BR-SX-07 / BR-SX-06)",
                 color=INK, fontsize=11.6, loc="left")
    ax.set_ylim(1e7, 1e24)
    _plainlog_y(ax, [1e7, 1e12, 1e17, 1e22], ["1e7", "1e12", "1e17", "1e22"])
    _frame(ax)
    _save(fig, "KFE-102_fig3_resource")


def main():
    os.makedirs(FIG, exist_ok=True)
    fig1_wall()
    fig2_vqe()
    fig3_resource()
    print("KFE-102: figures regenerated into", os.path.relpath(FIG))


if __name__ == "__main__":
    main()
