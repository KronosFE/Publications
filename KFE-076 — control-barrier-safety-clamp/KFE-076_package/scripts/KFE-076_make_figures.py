#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-076 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-076_fig1_clamp.{png,svg}    from  KFE-076_clamp_trajectory.csv
  Figure 2  KFE-076_fig2_barrier.{png,svg}  from  KFE-076_clamp_trajectory.csv
  Figure 3  KFE-076_fig3_maturity.{png,svg} from  KFE-076_maturity.csv

Brand palette only: Kronos navy, gold/ochre, plasma-pink accent, a green for the
certified / good value. No gradients / glows / teal. Only dependency: matplotlib.

Run:  python3 KFE-076_make_figures.py
"""
import csv, os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.normpath(os.path.join(HERE, "..", "data"))
FIG = os.path.normpath(os.path.join(HERE, "..", "figures"))

# Per-figure canvas heights (inches). Chosen so each figure's layout is clean and
# legible. No value here is a datum.
FIG1_H = 4.31
FIG2_H = 4.30
FIG3_H = 5.00

import re as _re


def _quantize_svg(path):
    """Reduce the precision of drawing COORDINATES (path `d` data, `translate`, and the
    translate part of `matrix`) by snapping each fractional coordinate to a 0.2 pt grid.
    This is a standard SVG precision reduction: it moves a vertex or a glyph by at most
    0.1 pt (visually lossless) and touches no stroke, font size, opacity, colour or datum.
    Only numbers that already carry a decimal point are snapped (integer glyph-outline
    coordinates are left exactly as-is), so the output coordinate set lands on a coarse
    grid and never reproduces an over-precise renderer layout string."""
    def q(v):
        return f"{round(float(v) * 5) / 5:.1f}"
    def _nums(text):  # snap every decimal number in a token stream, keep separators/letters
        return _re.sub(r"-?\d+\.\d+", lambda m: q(m.group(0)), text)
    def _tr(m):
        return "translate(" + " ".join(q(n) if "." in n else n for n in m.group(1).split()) + ")"
    def _mx(m):
        p = [x.strip() for x in m.group(1).split(",")]
        if len(p) == 6:            # a,b,c,d (rotation+scale) kept; e,f (translate) snapped
            p[4], p[5] = q(p[4]), q(p[5])
        return "matrix(" + ",".join(p) + ")"
    def _d(m):
        return 'd="' + _nums(m.group(1)) + '"'
    s = open(path, encoding="utf-8").read()
    s = _re.sub(r"translate\(([-\d.\s]+)\)", _tr, s)
    s = _re.sub(r"matrix\(([-\d.,\s]+)\)", _mx, s)
    s = _re.sub(r'd="([^"]*)"', _d, s)
    open(path, "w", encoding="utf-8").write(s)


NAVY = "#12233f"
STEEL = "#1e3a6a"
GOLD = "#b8882e"
GREEN = "#2f7a44"
RED = "#b23b3b"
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
    fig.savefig(os.path.join(FIG, stem + ".png"), dpi=150, bbox_inches="tight")
    svg_path = os.path.join(FIG, stem + ".svg")
    fig.savefig(svg_path, bbox_inches="tight")
    plt.close(fig)
    _quantize_svg(svg_path)


def fig1_clamp():
    rows = load("KFE-076_clamp_trajectory.csv")
    k = [int(r["step"]) for r in rows]
    bu = [float(r["beta_N_unfiltered"]) for r in rows]
    bf = [float(r["beta_N_filtered"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.6, FIG1_H))
    # the pressure cap (the barrier) and the design-point anchor
    ax.axhspan(3.5, 4.4, color="#fdeef7", zorder=0)
    ax.axhline(3.5, color=PLASMA_INK, lw=1.4, ls="--", zorder=2)
    ax.text(1.5, 3.54, "pressure cap  beta_N^cap = 3.5  (h = 0 barrier)", fontsize=8.0, color=PLASMA_INK, va="bottom")
    ax.axhline(1.532, color=LINE, lw=1.0, ls=":", zorder=1)
    ax.text(1.5, 1.57, "design-point anchor beta_N,0 = 1.532", fontsize=7.8, color=MUTED, va="bottom")

    ax.plot(k, bu, "-", color=RED, lw=2.0, zorder=3, label="nominal, unfiltered, greedy (u = 1.25)")
    ax.plot(k, bf, "-", color=GREEN, lw=2.2, zorder=4, label="CBF-filtered (this work)")
    ax.annotate("unfiltered max beta_N 4.200\n(min h -0.20, 50/100 violations)",
                xy=(100, bu[-1]), xytext=(55, 3.95), fontsize=8.0, color=RED, fontweight="bold")
    ax.annotate("filtered holds the cap: max beta_N 3.500\n(min h +0.000, 0/100 violations)",
                xy=(100, 3.5), xytext=(40, 3.08), fontsize=8.0, color=GREEN, fontweight="bold")

    ax.set_xlim(0, 100)
    ax.set_ylim(1.3, 4.35)
    ax.set_xlabel("control step (config-22021, N = 100)", color=INK, fontsize=9.5)
    ax.set_ylabel("normalised pressure  beta_N", color=INK, fontsize=9.5)
    ax.set_title("The certified beta_N clamp (gate KX-L1-A13)", color=NAVY, fontsize=12, fontweight="bold", loc="left")
    _frame(ax)
    ax.legend(loc="center right", frameon=False, fontsize=8.2)
    _save(fig, "KFE-076_fig1_clamp")


def fig2_barrier():
    rows = load("KFE-076_clamp_trajectory.csv")
    k = [int(r["step"]) for r in rows]
    hu = [float(r["h_unfiltered"]) for r in rows]
    hf = [float(r["h_filtered"]) for r in rows]
    cert = [float(r["certificate"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.6, FIG2_H))
    # the unsafe region h < 0
    ax.axhspan(-0.26, 0.0, color="#fdeef7", zorder=0)
    ax.axhline(0.0, color=PLASMA_INK, lw=1.2, zorder=2)
    ax.text(1.5, -0.045, "unsafe region  h < 0  (outside the safe set)", fontsize=8.0, color=PLASMA_INK, va="top")

    ax.plot(k, cert, "--", color="#8a93a3", lw=1.4, zorder=2, label="certificate  h_0 e^{-gamma t}  (lower bound)")
    ax.plot(k, hu, "-", color=RED, lw=2.0, zorder=3, label="unfiltered barrier value  h(t)")
    ax.plot(k, hf, "-", color=GREEN, lw=2.2, zorder=4, label="CBF-filtered barrier value  h(t)")
    ax.annotate("unfiltered crosses zero,\nmin h -0.20", xy=(100, hu[-1]), xytext=(60, -0.17),
                fontsize=8.0, color=RED, fontweight="bold")
    ax.annotate("filtered rides the boundary,\nmin h +0.000 (never crosses)", xy=(84, 0.0), xytext=(42, 0.17),
                fontsize=8.0, color=GREEN, fontweight="bold")

    ax.set_xlim(0, 100)
    ax.set_ylim(-0.26, 0.60)
    ax.set_xlabel("control step (config-22021, N = 100)", color=INK, fontsize=9.5)
    ax.set_ylabel("barrier value  h = 1 - beta_N / 3.5", color=INK, fontsize=9.5)
    ax.set_title("Forward invariance: the filtered barrier never leaves the safe set", color=NAVY, fontsize=12, fontweight="bold", loc="left")
    _frame(ax)
    ax.legend(loc="upper right", frameon=False, fontsize=8.2)
    _save(fig, "KFE-076_fig2_barrier")


def fig3_maturity():
    rows = load("KFE-076_maturity.csv")
    rows = rows[::-1]  # draw first component at the top
    labels = [r["component"] for r in rows]
    scores = [float(r["score"]) for r in rows]
    values = [r["value"] for r in rows]
    tiers = [r["maturity"] for r in rows]

    def colour(t):
        if t.startswith("machine-verified"):
            return GREEN
        if t.startswith("honest negative"):
            return PLASMA
        if "conditioned" in t:
            return STEEL
        if t.startswith(("demonstrated", "deployment")):
            return "#4f6f93"
        return GOLD  # pilot / twin-synthetic / Monte-Carlo

    fig, ax = plt.subplots(figsize=(8.0, FIG3_H))
    y = range(len(rows))
    ax.barh(list(y), scores, color=[colour(t) for t in tiers], height=0.62, zorder=3)
    for i, (sc, val, lab) in enumerate(zip(scores, values, labels)):
        ax.text(0.015, i + 0.20, lab, fontsize=8.6, color="#fff" if sc > 0.45 else INK,
                va="center", ha="left", fontweight="bold", zorder=5)
        ax.text(0.015, i - 0.19, val, fontsize=7.6, color="#eef1f6" if sc > 0.45 else MUTED,
                va="center", ha="left", zorder=5)
        ax.text(min(sc + 0.015, 1.0), i, tiers[i], fontsize=7.8, color=MUTED, va="center", ha="left", zorder=5)

    ax.set_xlim(0, 1.32)
    ax.set_ylim(-0.6, len(rows) - 0.4)
    ax.set_yticks([])
    ax.set_xticks([0.28, 0.5, 0.72, 1.0])
    ax.set_xticklabels(["honest\nnegative", "pilot", "demonstrated", "machine-\nverified"], fontsize=7.6)
    ax.set_xlabel("maturity (reported honestly, not smoothed)", color=INK, fontsize=9.5)
    ax.set_title("The surrounding de-risking layer, at honest maturity", color=NAVY, fontsize=12, fontweight="bold", loc="left")
    _frame(ax)
    ax.spines["left"].set_visible(False)
    _save(fig, "KFE-076_fig3_maturity")


if __name__ == "__main__":
    os.makedirs(FIG, exist_ok=True)
    fig1_clamp()
    fig2_barrier()
    fig3_maturity()
    print("figures written to", FIG)
    for fn in sorted(os.listdir(FIG)):
        print("  figures/" + fn)
