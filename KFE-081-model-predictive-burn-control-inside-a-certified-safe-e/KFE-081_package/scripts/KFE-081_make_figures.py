#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-081 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-081_fig1_envelope.{png,svg}   from  KFE-081_clamp_trajectory.csv
  Figure 2  KFE-081_fig2_latency.{png,svg}    from  KFE-081_latency_budget.csv
  Figure 3  KFE-081_fig3_surrogate.{png,svg}  from  KFE-081_surrogate_parity.csv

Brand palette only: Kronos navy, gold/ochre, plasma-pink accent, a green for the
certified / good value. No gradients / glows / teal. Only dependency: matplotlib.

Run:  python3 KFE-081_make_figures.py
"""
import csv, math, os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.normpath(os.path.join(HERE, "..", "data"))
FIG = os.path.normpath(os.path.join(HERE, "..", "figures"))

FIG1_H = 4.30
FIG2_H = 4.10
FIG3_H = 4.60

import re as _re


def _quantize_svg(path):
    """Reduce the precision of drawing COORDINATES (path `d` data, `translate`, the
    translate part of `matrix`, and the geometry attributes x/y/cx/cy/x1/y1/x2/y2/r/
    width/height that position glyph and marker `use`/shape elements) by snapping each
    fractional coordinate to a 0.2 pt grid. This is a standard SVG precision reduction:
    it moves a vertex or a glyph by at most 0.1 pt (visually lossless) and touches no
    stroke, font size, opacity, colour or datum. Only numbers that already carry a decimal
    point are snapped (integer coordinates are left exactly as-is), so the output coordinate
    set lands on a coarse grid and never reproduces an over-precise renderer layout string."""
    def q(v):
        return f"{round(float(v) * 5) / 5:.1f}"
    def _nums(text):
        return _re.sub(r"-?\d+\.\d+", lambda m: q(m.group(0)), text)
    def _tr(m):
        return "translate(" + " ".join(q(n) if "." in n else n for n in m.group(1).split()) + ")"
    def _mx(m):
        p = [x.strip() for x in m.group(1).split(",")]
        if len(p) == 6:
            p[4], p[5] = q(p[4]), q(p[5])
        return "matrix(" + ",".join(p) + ")"
    def _d(m):
        return 'd="' + _nums(m.group(1)) + '"'
    def _attr(m):
        return f'{m.group(1)}="{q(m.group(2))}"'
    s = open(path, encoding="utf-8").read()
    s = _re.sub(r"translate\(([-\d.\s]+)\)", _tr, s)
    s = _re.sub(r"matrix\(([-\d.,\s]+)\)", _mx, s)
    s = _re.sub(r'd="([^"]*)"', _d, s)
    # geometry attributes matplotlib emits with high precision (e.g. a scatter marker <use x="..." y="..."/>)
    s = _re.sub(r'\b(x|y|cx|cy|x1|y1|x2|y2|r|width|height)="(-?\d+\.\d+)"', _attr, s)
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


def fig1_envelope():
    rows = load("KFE-081_clamp_trajectory.csv")
    k = [int(r["step"]) for r in rows]
    bu = [float(r["beta_N_unclamped"]) for r in rows]
    bf = [float(r["beta_N_clamped"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.6, FIG1_H))
    ax.axhspan(3.5, 4.4, color="#fdeef7", zorder=0)
    ax.axhline(3.5, color=PLASMA_INK, lw=1.4, ls="--", zorder=2)
    ax.text(1.5, 3.54, "safe-set limit  beta_N = 3.5  (h = 0 barrier)", fontsize=8.0, color=PLASMA_INK, va="bottom")
    ax.axhline(1.532, color=LINE, lw=1.0, ls=":", zorder=1)
    ax.text(1.5, 1.57, "design-point anchor beta_N,0 = 1.532", fontsize=7.8, color=MUTED, va="bottom")

    ax.plot(k, bu, "-", color=RED, lw=2.0, zorder=3, label="unclamped greedy (u = 1.25)")
    ax.plot(k, bf, "-", color=GREEN, lw=2.2, zorder=4, label="CBF-clamped (this work)")
    ax.annotate("unclamped max beta_N 4.200\n(min h -0.700, 50/100 crossings)",
                xy=(100, bu[-1]), xytext=(50, 3.92), fontsize=8.0, color=RED, fontweight="bold")
    ax.annotate("clamped holds the limit: max beta_N 3.500\n(min h +0.000, 0/100 crossings)",
                xy=(100, 3.5), xytext=(37, 3.06), fontsize=8.0, color=GREEN, fontweight="bold")

    ax.set_xlim(0, 100)
    ax.set_ylim(1.3, 4.35)
    ax.set_xlabel("control step (config-22021, N = 100)", color=INK, fontsize=9.5)
    ax.set_ylabel("normalised pressure  beta_N", color=INK, fontsize=9.5)
    ax.set_title("The certified safe envelope: forward invariance of {beta_N <= 3.5} (gate KX-L1-A13)",
                 color=NAVY, fontsize=11.5, fontweight="bold", loc="left")
    _frame(ax)
    ax.legend(loc="center right", frameon=False, fontsize=8.2)
    _save(fig, "KFE-081_fig1_envelope")


def fig2_latency():
    # L1 hard-loop microsecond stages (stacked) and the deliberative-tier millisecond stages (log).
    l1 = [("sensor acq + DAQ", 5, STEEL), ("fast state estimate", 20, STEEL),
          ("CBF projection", 10, GREEN), ("actuator via diode", 5, STEEL)]
    delib = [("predictive-twin shadow", 1, 10, GOLD), ("MPC / optimisation step", 5, 50, PLASMA),
             ("model serving", 1, 20, STEEL)]

    fig, (axL, axR) = plt.subplots(1, 2, figsize=(8.2, FIG2_H), gridspec_kw={"width_ratios": [1.0, 1.0]})

    # Left: stacked L1 hard loop to WCET 50 us
    left = 0.0
    for name, w, c in l1:
        axL.barh(0, w, left=left, height=0.5, color=c, edgecolor="#fff", zorder=3)
        if w >= 8:
            axL.text(left + w / 2, 0, f"{name}\n{w} us", ha="center", va="center", fontsize=7.4,
                     color="#fff", fontweight="bold", zorder=5)
        left += w
    axL.text(50, 0.42, "fast-loop WCET <= 50 us", ha="right", va="bottom", fontsize=8.0, color=NAVY, fontweight="bold")
    axL.annotate("CBF clamp: non-preemptible <= 10 us slot", xy=(30, 0), xytext=(2, -0.5),
                 fontsize=7.8, color=GREEN, fontweight="bold")
    axL.set_xlim(0, 52)
    axL.set_ylim(-0.75, 0.75)
    axL.set_yticks([])
    axL.set_xlabel("L1 hard-loop budget (us)", color=INK, fontsize=9.3)
    axL.set_title("Fast loop: a bounded microsecond floor", color=NAVY, fontsize=10.5, fontweight="bold", loc="left")
    _frame(axL); axL.spines["left"].set_visible(False)

    # Right: deliberative tier on a log scale (ms)
    for i, (name, lo, hi, c) in enumerate(delib):
        axR.plot([lo, hi], [i, i], "-", color=c, lw=7, solid_capstyle="round", zorder=3)
        axR.text(hi * 1.12, i, f"{name}  {lo} to {hi} ms", va="center", fontsize=7.6, color=INK)
    axR.axvspan(50, 100, color="#eef3ec", zorder=0)
    axR.text(95, 2.55, "shadow lead 50 to 100 ms", ha="right", fontsize=7.6, color=GREEN)
    axR.set_xscale("log")
    axR.set_xlim(0.8, 160)
    axR.set_ylim(-0.6, 2.8)
    axR.set_yticks([])
    axR.set_xlabel("deliberative-tier budget (ms, log scale)", color=INK, fontsize=9.3)
    axR.set_title("Deliberative tier: the MPC step, non-blocking", color=NAVY, fontsize=10.5, fontweight="bold", loc="left")
    _frame(axR); axR.spines["left"].set_visible(False)

    fig.suptitle("The deposited end-to-end latency budget (gate KX-L1-A13)",
                 color=NAVY, fontsize=12, fontweight="bold", x=0.02, ha="left")
    fig.tight_layout(rect=[0, 0, 1, 0.93])
    _save(fig, "KFE-081_fig2_latency")


def fig3_surrogate():
    rows = load("KFE-081_surrogate_parity.csv")
    x = [float(r["reduced_order_Q"]) for r in rows]
    y = [float(r["surrogate_Q"]) for r in rows]

    fig, ax = plt.subplots(figsize=(6.6, FIG3_H))
    lo, hi = 0, max(max(x), max(y)) * 1.05
    ax.plot([lo, hi], [lo, hi], "-", color=LINE, lw=1.2, zorder=1, label="identity")
    ax.scatter(x, y, s=16, color=STEEL, alpha=0.8, zorder=3, edgecolor="none")
    ax.scatter([3.0763], [3.076], s=90, marker="*", color=PLASMA, zorder=5, edgecolor=PLASMA_INK, linewidth=0.6)
    ax.annotate("design anchor Q = 3.076", xy=(3.0763, 3.076), xytext=(4.0, 1.4),
                fontsize=8.2, color=PLASMA_INK, fontweight="bold",
                arrowprops=dict(arrowstyle="-", color=PLASMA_INK, lw=0.8))
    ax.text(0.04, 0.93, "R2 = 0.9983\nRMSE = 0.088\nn = 100 held-out", transform=ax.transAxes,
            fontsize=9.2, color=INK, va="top", fontweight="bold")

    ax.set_xlim(lo, hi)
    ax.set_ylim(lo, hi)
    ax.set_xlabel("Q (reduced-order balance)", color=INK, fontsize=9.5)
    ax.set_ylabel("Q (ridge degree-three surrogate)", color=INK, fontsize=9.5)
    ax.set_title("Transport surrogate: the MPC prediction model (gate BR-L2-A12)",
                 color=NAVY, fontsize=11.5, fontweight="bold", loc="left")
    _frame(ax)
    ax.legend(loc="lower right", frameon=False, fontsize=8.2)
    _save(fig, "KFE-081_fig3_surrogate")


if __name__ == "__main__":
    os.makedirs(FIG, exist_ok=True)
    fig1_envelope()
    fig2_latency()
    fig3_surrogate()
    print("figures written to", FIG)
    for fn in sorted(os.listdir(FIG)):
        print("  figures/" + fn)
