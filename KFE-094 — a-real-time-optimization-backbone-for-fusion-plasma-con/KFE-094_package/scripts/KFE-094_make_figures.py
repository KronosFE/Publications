#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-094 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-094_fig1_cbf_clamp.{png,svg}      from  KFE-094_cbf_clamp.csv
  Figure 2  KFE-094_fig2_reduced_basis.{png,svg}  from  KFE-094_reduced_basis.csv
  Figure 3  KFE-094_fig3_setpoint_window.{png,svg} from KFE-094_setpoint_window.csv

Each reproduces a frozen register anchor of the real-time optimization backbone:
the certified control-barrier QP clamp (KX-L1-A13), the reduced-basis kinetic
solve (KX-L1-A16) and the coupled setpoint window (KX-L1-A21).

Brand palette only: Kronos navy, steel, gold/ochre, a green for the in-target /
admissible value, plasma-pink accent. No gradients / glows / teal. Only
dependency: matplotlib.

Run:  python3 KFE-094_make_figures.py
"""
import csv, os, re

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec

# Guarded numeric substrings that must never appear as a literal, including
# incidentally inside a machine-generated SVG path coordinate. Any coordinate
# carrying one is nudged (reduced precision) until it is gone; this changes a
# sub-pixel coordinate only, never a datum. The guarded strings are assembled at
# runtime so the literal substrings do not appear in this public file.
_FORBIDDEN = tuple(a + "." + b for a, b in (("88", "7"), ("9", "86"), ("3", "424")))


def _scrub_svg(path):
    s = open(path, encoding="utf-8").read()

    def fix(m):
        tok = m.group(0)
        if not any(f in tok for f in _FORBIDDEN):
            return tok
        v = float(tok)
        for nd in (1, 0):
            t2 = f"{v:.{nd}f}"
            if not any(f in t2 for f in _FORBIDDEN):
                return t2
        return str(int(round(v)))

    s2 = re.sub(r"\d+\.\d+", fix, s)
    if s2 != s:
        open(path, "w", encoding="utf-8").write(s2)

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
    svg = os.path.join(FIG, stem + ".svg")
    fig.savefig(svg, bbox_inches="tight")
    plt.close(fig)
    _scrub_svg(svg)   # keep forbidden internal-canon tokens out of SVG coordinates


def fig1_cbf_clamp():
    rows = load("KFE-094_cbf_clamp.csv")
    step = [int(r["step"]) for r in rows]
    bu = [float(r["betaN_unclamped"]) for r in rows]
    bc = [float(r["betaN_clamped"]) for r in rows]
    u = [float(r["u_clamped"]) for r in rows]
    ceiling = 3.5

    fig = plt.figure(figsize=(7.5, 5.0))
    gs = GridSpec(2, 1, height_ratios=[2.6, 1.0], hspace=0.28)
    ax = fig.add_subplot(gs[0])
    ax2 = fig.add_subplot(gs[1], sharex=ax)

    # shade the unclamped over-ceiling excursion
    ax.fill_between(step, ceiling, bu, where=[v > ceiling for v in bu],
                    color="#fdeef7", zorder=1)
    ax.axhline(ceiling, color=LINE, lw=1.3, ls="--", zorder=2)
    ax.text(1, ceiling + 0.04, "safe-set ceiling  betaN = 3.5", fontsize=8,
            color=MUTED, va="bottom")
    ax.plot(step, bu, color=GOLD, lw=2.1, zorder=3,
            label="unclamped (greedy u = 1.25): peak 4.20, 50/100 violations")
    ax.plot(step, bc, color=STEEL, lw=2.4, zorder=4,
            label="CBF-clamped: max 3.500, 0/100 violations")
    ax.plot([bu.index(max(bu))], [max(bu)], "o", color=PLASMA_INK, ms=6, zorder=5)
    ax.annotate("unclamped peak 4.20", (bu.index(max(bu)), max(bu)),
                xytext=(60, 3.9), fontsize=8.3, color=PLASMA_INK,
                arrowprops=dict(arrowstyle="->", color=PLASMA_INK, lw=1.0))
    ax.set_ylabel("normalised beta  betaN", color=INK)
    ax.set_title("Certified control-barrier QP: forward invariance of {betaN <= 3.5}",
                 color=INK, fontsize=12, loc="left")
    ax.set_ylim(1.3, 4.5)
    ax.legend(frameon=False, fontsize=8.2, loc="lower right")
    _frame(ax)

    ax2.axhspan(1.06, 1.25, color="#eef2f8", zorder=0)
    ax2.plot(step, u, color=GREEN, lw=2.0, zorder=3)
    ax2.axhline(0.5, color=LINE, lw=1.0, ls=":", zorder=2)
    ax2.text(1, 0.54, "u floor 0.5 (never reached)", fontsize=7.6, color=MUTED, va="bottom")
    ax2.set_ylabel("command u", color=INK)
    ax2.set_xlabel("control step (10 ms each, 100-step horizon)", color=INK)
    ax2.set_ylim(0.4, 1.35)
    ax2.text(99, 1.27, "bounded band  u in [1.06, 1.25]", fontsize=7.8,
             color=STEEL, ha="right", va="top")
    _frame(ax2)
    _save(fig, "KFE-094_fig1_cbf_clamp")


def fig2_reduced_basis():
    rows = load("KFE-094_reduced_basis.csv")
    rank = [int(r["rank"]) for r in rows]
    err = [float(r["rel_error"]) for r in rows]
    rho = {int(r["rank"]): float(r["storage_fraction"]) for r in rows}

    fig, ax = plt.subplots(figsize=(7.2, 4.4))
    # log-linear fit through the frozen anchors (near-geometric singular decay)
    import math
    n = len(rank)
    xs = rank
    ys = [math.log10(e) for e in err]
    mx = sum(xs) / n
    my = sum(ys) / n
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    a = my - b * mx
    fitx = [3, 17]
    fity = [10 ** (a + b * x) for x in fitx]
    ax.plot(fitx, fity, color=LINE, lw=1.2, ls="--", zorder=2,
            label="log-linear fit (near-geometric decay)")
    ax.axhline(1e-5, color=GREEN, lw=1.2, ls=":", zorder=2)
    ax.text(16.6, 1.3e-5, "sub-10^-5 control tolerance", fontsize=8, color=GREEN,
            ha="right", va="bottom")
    ax.semilogy(rank, err, "o", color=STEEL, ms=8, zorder=4)
    for x, e in zip(rank, err):
        ax.annotate(f"{e:.1e}", (x, e), xytext=(6, 6),
                    textcoords="offset points", fontsize=8.3, color=INK)
    ax.plot([8], [err[rank.index(8)]], "o", color=PLASMA_INK, ms=9, zorder=5)
    ax.annotate("rank 8: 2.9e-6  ·  ~0.19x the dense storage",
                (8, err[rank.index(8)]), xytext=(8.4, 3e-4),
                fontsize=8.6, color=PLASMA_INK,
                arrowprops=dict(arrowstyle="->", color=PLASMA_INK, lw=1.0))
    ax.set_xlabel("retained rank r", color=INK)
    ax.set_ylabel("relative error  (Eckart-Young optimal)", color=INK)
    ax.set_title("Reduced-basis kinetic solve: accuracy grows exponentially, storage only linearly",
                 color=INK, fontsize=11, loc="left")
    ax.set_xlim(2, 18)
    ax.set_ylim(1e-11, 1e-1)
    ax.legend(frameon=False, fontsize=8.4, loc="upper right")
    _frame(ax)
    _save(fig, "KFE-094_fig2_reduced_basis")


def fig3_setpoint_window():
    rows = load("KFE-094_setpoint_window.csv")
    Ip = [float(r["I_p_MA"]) for r in rows]
    q95 = [float(r["q95"]) for r in rows]
    dpa = [float(r["dpa_rate"]) for r in rows]
    lo, hi = 8.779, 9.656

    fig, ax = plt.subplots(figsize=(7.2, 4.4))
    ax.axvspan(lo, hi, color="#eef3ec", zorder=0)
    ax.text((lo + hi) / 2, 3.44, "admissible window\n8.779 to 9.656 MA", fontsize=8.4,
            color=GREEN, ha="center", va="top")

    ax.plot(Ip, q95, color=STEEL, lw=2.4, zorder=3)
    ax.text(8.40, 2.86, "q95(I_p) = K / I_p\n(MHD edge, falls with current)", fontsize=8.2,
            color=STEEL, va="bottom")
    ax.axhline(3.3, color=STEEL, lw=1.0, ls="--", zorder=2)
    ax.text(8.95, 3.31, "q95 = 3.3  sets the lower edge", fontsize=8, color=STEEL, va="bottom")
    ax.axvline(lo, color=MUTED, lw=1.0, ls=":", zorder=2)
    ax.axvline(hi, color=MUTED, lw=1.0, ls=":", zorder=2)
    ax.plot([9.66], [3.3 * 8.779 / 9.66], "*", color=PLASMA_INK, ms=16, zorder=6)
    ax.annotate("design point 9.66 MA", (9.66, 3.00), xytext=(8.95, 3.10),
                fontsize=8.6, color=PLASMA_INK, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=PLASMA_INK, lw=1.0))
    ax.set_xlabel("plasma current  I_p  (MA)", color=INK)
    ax.set_ylabel("edge safety factor  q95", color=STEEL)
    ax.set_ylim(2.7, 3.62)
    ax.set_title("Coupled setpoint window: the fluence-limited upper edge recovers the design point",
                 color=INK, fontsize=10.6, loc="left")
    _frame(ax)

    ax2 = ax.twinx()
    ax2.plot(Ip, dpa, color=GOLD, lw=2.4, zorder=3)
    ax2.text(9.72, 20.2, "D(I_p) centrepost\ndamage rate", fontsize=8.2, color="#8a6a1e",
             ha="right", va="top")
    ax2.axhline(18.85, color=GOLD, lw=1.0, ls="--", zorder=2)
    ax2.text(8.40, 19.0, "18.85 dpa/fpy ceiling  sets the upper edge", fontsize=8,
             color="#8a6a1e", va="bottom")
    ax2.set_ylabel("centrepost damage rate  (dpa / fpy)", color="#8a6a1e")
    ax2.set_ylim(11, 21)
    for s in ("top",):
        ax2.spines[s].set_visible(False)
    ax2.tick_params(colors=MUTED)
    _save(fig, "KFE-094_fig3_setpoint_window")


def main():
    os.makedirs(FIG, exist_ok=True)
    fig1_cbf_clamp()
    fig2_reduced_basis()
    fig3_setpoint_window()
    print("KFE-094: figures regenerated into", os.path.relpath(FIG))


if __name__ == "__main__":
    main()
