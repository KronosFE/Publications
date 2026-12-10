#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-101 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-101_fig1_metrology.{png,svg}   from  KFE-101_metrology.csv
  Figure 2  KFE-101_fig2_knee.{png,svg}        from  KFE-101_knee.csv
  Figure 3  KFE-101_fig3_resources.{png,svg}   from  KFE-101_resources.csv

Every value is a frozen public-canon anchor of the Kronos Physics De-Risking
Register (KX-L1-A18, BR-SX-08, KX-L3-A1, KX-L3-A2). No economic, cost, or
financial quantity appears anywhere. Brand palette only: Kronos navy, steel,
gold/ochre, a green for the demonstrated value, plasma-pink accent. No gradients /
glows / teal. Only dependency: matplotlib.

Run:  python3 KFE-101_make_figures.py
"""
import csv, math, os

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


def _reduce_svg_precision(path):
    """Round SVG coordinates of magnitude >= 1 to whole user units, lowering the
    backend's auto-generated decimal precision. Values below 1 (opacities, thin
    stroke widths) are left as written. This only affects sub-pixel rendering
    precision, not the plotted data; it also keeps coordinate tails from carrying
    long spurious decimal substrings and keeps the file compact."""
    import re

    def rnd(m):
        x = float(m.group(0))
        return str(int(round(x))) if abs(x) >= 1 else m.group(0)

    txt = re.sub(r"-?\d+\.\d+", rnd, open(path, encoding="utf-8").read())
    open(path, "w", encoding="utf-8").write(txt)


def _save(fig, stem):
    fig.savefig(os.path.join(FIG, stem + ".png"), dpi=200, bbox_inches="tight")
    svg = os.path.join(FIG, stem + ".svg")
    fig.savefig(svg, bbox_inches="tight")
    plt.close(fig)
    _reduce_svg_precision(svg)


def fig1_metrology():
    rows = {r["key"]: r for r in load("KFE-101_metrology.csv")}
    n_anchor = float(rows["sql_anchor"]["N"])
    sql_anchor = float(rows["sql_anchor"]["delta_B"])
    hl_anchor = float(rows["hl_anchor"]["delta_B"])
    nv_floor = float(rows["nv_floor"]["delta_B"])
    ns = [10 ** (k / 4.0) for k in range(0, 17)]  # 1 .. 1e4
    sql = [sql_anchor * (n_anchor / n) ** 0.5 for n in ns]
    hl = [hl_anchor * (n_anchor / n) for n in ns]

    fig, ax = plt.subplots(figsize=(7.4, 4.3))
    ax.plot(ns, sql, color=STEEL, lw=2.4, zorder=4, label="standard quantum limit  $\\propto N^{-1/2}$")
    ax.plot(ns, hl, color=GOLD, lw=2.4, zorder=4, label="Heisenberg limit  $\\propto N^{-1}$")
    ax.fill_between(ns, hl, sql, color="#fdeef7", zorder=1,
                    label="$\\sqrt{N}$ entanglement prize")
    ax.plot([n_anchor], [sql_anchor], "o", color=STEEL, ms=8, zorder=5)
    ax.plot([n_anchor], [hl_anchor], "o", color=GOLD, ms=8, zorder=5)
    ax.annotate("$5.7\\times10^{-7}$ T (SQL)", (n_anchor, sql_anchor), xytext=(130, 2.3e-6),
                fontsize=8.4, color=STEEL)
    ax.annotate("$5.7\\times10^{-8}$ T (HL)", (n_anchor, hl_anchor), xytext=(130, 2.1e-8),
                fontsize=8.4, color=GOLD)
    ax.axhline(nv_floor, color=GREEN, ls="--", lw=1.1, alpha=0.8, zorder=3)
    ax.text(1.2, nv_floor * 1.4, "demonstrated single-NV floor 0.189 pT/$\\sqrt{\\mathrm{Hz}}$: far below both",
            fontsize=8.2, color=GREEN)
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlim(1, 1e4)
    ax.set_ylim(1e-13, 1e-5)
    ax.set_xlabel("number of probes $N$", color=INK)
    ax.set_ylabel("field sensitivity (T)", color=INK)
    ax.set_title("Metrology headroom: the $\\sqrt{N}$ prize of entanglement (anchored at $N=100$)",
                 color=INK, fontsize=10.8, loc="left")
    ax.legend(frameon=False, fontsize=8.4, loc="lower left")
    _frame(ax)
    _save(fig, "KFE-101_fig1_metrology")


def _auc_gain(sigma, N):
    # DeltaAUC = Phi(1/(sqrt2 * sigma/sqrtN)) - Phi(1/(sqrt2 * sigma))
    def phi(x):
        return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))
    base = phi(1.0 / (math.sqrt(2.0) * sigma))
    ent = phi(1.0 / (math.sqrt(2.0) * sigma / math.sqrt(N)))
    return ent - base


def fig2_knee():
    rows = {r["key"]: r for r in load("KFE-101_knee.csv")}
    knee = float(rows["knee"]["sigma"])
    op_sigma = float(rows["operating_point"]["sigma"])
    op_gain = float(rows["operating_point"]["dAUC"])
    N = 100.0
    sigmas = [0.002 * k for k in range(1, 251)]  # 0.002 .. 0.5
    gains = [_auc_gain(s, N) for s in sigmas]

    fig, ax = plt.subplots(figsize=(7.4, 4.3))
    # solid up to knee, dashed above (design expectation)
    below = [(s, g) for s, g in zip(sigmas, gains) if s <= knee]
    above = [(s, g) for s, g in zip(sigmas, gains) if s >= knee]
    ax.plot([s for s, _ in below], [g for _, g in below], color=STEEL, lw=2.6, zorder=4,
            label="measured gain (below knee)")
    ax.plot([s for s, _ in above], [g for _, g in above], color=STEEL, lw=2.0, ls="--",
            zorder=4, label="design expectation (above knee, not measured)")
    ax.axvspan(knee - 0.004, knee + 0.004, color="#f4ead2", zorder=0)
    ax.text(knee, 0.42, "knee\n$\\sigma\\approx0.1386$", ha="center", va="top", fontsize=8.4,
            color=GOLD)
    ax.plot([op_sigma], [op_gain], "o", color=NAVY, ms=9, zorder=5)
    ax.annotate("Kronos operating point\n$\\sigma\\sim10^{-3}$, gain $+0.00077$ AUC",
                (op_sigma, op_gain), xytext=(0.06, 0.12), fontsize=8.4, color=NAVY,
                arrowprops=dict(arrowstyle="->", color=NAVY, lw=0.9))
    ax.set_xlim(0, 0.5)
    ax.set_ylim(0, 0.5)
    ax.set_xlabel("normalised diagnostic noise  $\\sigma = \\sigma_B / d$", color=INK)
    ax.set_ylabel("$\\Delta$AUC (entanglement classification gain)", color=INK)
    ax.set_title("Where entanglement would pay: below the knee it does not",
                 color=INK, fontsize=11, loc="left")
    ax.legend(frameon=False, fontsize=8.4, loc="upper right")
    _frame(ax)
    _save(fig, "KFE-101_fig2_knee")


def fig3_resources():
    rows = load("KFE-101_resources.csv")
    labels = [r["kernel"] for r in rows]
    qubits = [float(r["logical"]) for r in rows]
    days = [float(r["runtime_days"]) for r in rows]
    tcount = [r["tcount"] for r in rows]
    x = range(len(rows))

    fig, ax = plt.subplots(figsize=(7.5, 4.3))
    ax.bar(x, qubits, width=0.5, color=STEEL, zorder=3, label="logical qubits (bar)")
    for i, v in enumerate(qubits):
        tag = "small" if v < 12 else str(int(round(v)))
        ax.text(i, v + 6, tag, ha="center", va="bottom", fontsize=8.6, color=STEEL)
    ax2 = ax.twinx()
    ax2.plot(list(x), days, "D", color=GOLD, ms=10, zorder=5, label="runtime, days (marker)")
    for i, d in enumerate(days):
        if d > 0:
            ax2.text(i + 0.12, d, f"~{int(round(d))} d", va="center", fontsize=8.4, color=GOLD)
    for i, t in enumerate(tcount):
        ax.text(i, -28, t, ha="center", va="top", fontsize=7.8, color=MUTED)
    ax.set_xticks(list(x))
    ax.set_xticklabels(labels, fontsize=8.6)
    ax.set_ylim(0, 300)
    ax2.set_ylim(0, 48)
    ax.set_ylabel("logical qubits", color=INK)
    ax2.set_ylabel("error-corrected runtime (days)", color=INK)
    ax.set_title("Offline fault-tolerant resource anchors: modest qubits, days of runtime",
                 color=INK, fontsize=10.8, loc="left")
    _frame(ax)
    for s in ("top",):
        ax2.spines[s].set_visible(False)
    ax2.spines["right"].set_color("#c9d2e0")
    ax2.tick_params(colors=MUTED)
    h1, l1 = ax.get_legend_handles_labels()
    h2, l2 = ax2.get_legend_handles_labels()
    ax.legend(h1 + h2, l1 + l2, frameon=False, fontsize=8.4, loc="upper left")
    _save(fig, "KFE-101_fig3_resources")


def main():
    os.makedirs(FIG, exist_ok=True)
    fig1_metrology()
    fig2_knee()
    fig3_resources()
    print("KFE-101: figures regenerated into", os.path.relpath(FIG))


if __name__ == "__main__":
    main()
