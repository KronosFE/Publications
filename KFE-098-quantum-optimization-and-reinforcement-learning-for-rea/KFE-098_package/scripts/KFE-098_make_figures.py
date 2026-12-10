#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-098 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-098_fig1_qubo.{png,svg}       from  KFE-098_qubo.csv
  Figure 2  KFE-098_fig2_tgate.{png,svg}      from  KFE-098_tgate.csv
  Figure 3  KFE-098_fig3_crossover.{png,svg}  from  KFE-098_walltime.csv

Every value is a frozen public-canon anchor of the Kronos Physics De-Risking
Register (BR-SX-06, KX-L3-A3, KX-L3-A6). No economic, cost, or financial quantity
appears anywhere. Brand palette only: Kronos navy, steel, gold/ochre, a green for
the in-reach value, plasma-pink accent. No gradients / glows / teal. Only
dependency: matplotlib.

Run:  python3 KFE-098_make_figures.py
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


def fig1_qubo():
    # logical qubits (QAOA, p = 3); physical = 2 d^2 per logical qubit, not tabulated (rebuilt 2026-12-02)
    rows = load("KFE-098_qubo.csv")
    labels = [f"{r['problem']}\n({r['scale']})" for r in rows]
    lo, hi = [], []
    for r in rows:
        parts = [float(v) for v in r["logical"].split(" to ")]
        lo.append(parts[0])
        hi.append(parts[-1])
    x = list(range(len(rows)))
    design = [r["scale"] == "design" for r in rows]

    fig, ax = plt.subplots(figsize=(7.5, 4.3))
    for i in x:
        base = lo[i] if design[i] else 0.0
        ax.bar(i, hi[i] - base, bottom=base, width=0.5, color=STEEL if design[i] else GOLD, zorder=3)
        txt = f"{int(lo[i])} to {int(hi[i])}" if lo[i] != hi[i] else f"{int(hi[i])}"
        ax.text(i, hi[i] + 2, txt, ha="center", va="bottom", fontsize=8, color=INK)
        ttxt = rows[i]["tcount"] + " T" if design[i] else "~" + rows[i]["tcount"].split()[0] + " T"
        ax.text(i, base - 3 if design[i] else hi[i] / 2, ttxt, ha="center",
                va="top" if design[i] else "center", fontsize=7.2, color=MUTED if design[i] else "white")
    from matplotlib.patches import Patch
    ax.legend(handles=[Patch(color=STEEL, label="design scale (range)"), Patch(color=GOLD, label="fleet / long horizon")],
              frameon=False, fontsize=8.6, loc="upper left")
    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=8.4)
    ax.set_ylabel("logical qubits (QAOA, $p=3$)", color=INK)
    ax.set_title("Breeder QUBO footprint in logical qubits (physical = $2d^2$ per logical qubit)",
                 color=INK, fontsize=10.5, loc="left")
    ax.set_ylim(0, 145)
    _frame(ax)
    _save(fig, "KFE-098_fig1_qubo")


def fig2_tgate():
    rows = load("KFE-098_tgate.csv")
    names = [r["formulation"] for r in rows]
    lo = [float(r["t_lo"]) for r in rows]
    hi = [float(r["t_hi"]) for r in rows]
    kinds = [r["kind"] for r in rows]
    cols = {"reach": STEEL, "boundary": PLASMA_INK}

    fig, ax = plt.subplots(figsize=(7.4, 4.3))
    for i, (l, h, k) in enumerate(zip(lo, hi, kinds)):
        c = cols.get(k, STEEL)
        if h > l:
            ax.plot([i, i], [l, h], color=c, lw=9, solid_capstyle="round", alpha=0.85, zorder=3)
        ax.plot(i, h, "o", color=c, ms=9, zorder=4)
        ax.plot(i, l, "o", color=c, ms=9, zorder=4)
    ax.axhspan(1e3, 1e8, color="#f4ead2", zorder=0)
    ax.text(2.42, 3e7, "early fault-tolerant reach", ha="right", va="center",
            fontsize=8.5, color=GOLD)
    ax.axhline(1.2e23, color=PLASMA_INK, ls="--", lw=0.9, alpha=0.6, zorder=2)
    ax.annotate("$1.2\\times10^{23}$ $T$-gates\n$1.8\\times10^{18}$ iterations\n(resource boundary)",
                (2, 1.2e23), xytext=(1.05, 2e20), fontsize=8.3, color=PLASMA_INK,
                arrowprops=dict(arrowstyle="->", color=PLASMA_INK, lw=0.9))
    ax.annotate("$5\\times10^{3}$ to $5.5\\times10^{7}$ $T$", (0, 5.5e7),
                xytext=(0.28, 1.2e10), fontsize=8.3, color=STEEL, ha="left",
                arrowprops=dict(arrowstyle="->", color=STEEL, lw=0.9))
    ax.set_yscale("log")
    ax.set_ylim(1e2, 1e26)
    ax.set_xticks(range(len(names)))
    ax.set_xticklabels(names, fontsize=8.4)
    ax.set_ylabel("$T$-gate count", color=INK)
    ax.set_title("Where the resource boundary sits: design-scale QAOA vs fleet-scale provable speedup",
                 color=INK, fontsize=10.8, loc="left")
    _frame(ax)
    _save(fig, "KFE-098_fig2_tgate")


def fig3_crossover():
    rows = {r["key"]: r for r in load("KFE-098_walltime.csv")}
    n1, t1 = 12.0, float(rows["anchor_fast"]["value"])
    n2, t2 = 24.0, float(rows["anchor_slow"]["value"])
    b = (math.log(t2) - math.log(t1)) / (n2 - n1)
    t0 = t1 * math.exp(-b * n1)
    ns = [n for n in range(6, 33)]
    ts = [t0 * math.exp(b * n) for n in ns]

    fig, ax = plt.subplots(figsize=(7.4, 4.3))
    ax.plot(ns, ts, color=STEEL, lw=2.2, zorder=3, label="exact enumeration (model, anchored)")
    ax.plot([n1, n2], [t1, t2], "o", color=PLASMA_INK, ms=8, zorder=5)
    ax.annotate("0.03 s", (n1, t1), xytext=(n1 - 3.2, t1 * 5), fontsize=8.5, color=PLASMA_INK)
    ax.annotate("292 s", (n2, t2), xytext=(n2 - 6.2, t2 * 2.4), fontsize=8.5, color=PLASMA_INK)
    ax.axvspan(12, 16, color="#eef3ec", zorder=0)
    ax.text(14, 1.4e-4, "exact to heuristic\ncrossover\n$n$ = 12 to 16", ha="center",
            va="bottom", fontsize=8.3, color=GREEN)
    ax.axhline(1.0, color=LINE, ls="--", lw=0.9, alpha=0.7, zorder=2)
    ax.text(6.2, 1.35, "one second", fontsize=8, color=MUTED)
    ax.set_yscale("log")
    ax.set_xlabel("problem variables $n$", color=INK)
    ax.set_ylabel("wall-clock time to exact optimum (s)", color=INK)
    ax.set_ylim(1e-5, 1e5)
    ax.set_title("Design-scale instances are exactly and verifiably solvable in seconds",
                 color=INK, fontsize=11, loc="left")
    ax.legend(frameon=False, fontsize=8.6, loc="upper left")
    _frame(ax)
    _save(fig, "KFE-098_fig3_crossover")


def main():
    os.makedirs(FIG, exist_ok=True)
    fig1_qubo()
    fig2_tgate()
    fig3_crossover()
    print("KFE-098: figures regenerated into", os.path.relpath(FIG))


if __name__ == "__main__":
    main()
