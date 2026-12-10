#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-079 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-079_fig1_latency.{png,svg}    from  KFE-079_latency.csv
  Figure 2  KFE-079_fig2_degree.{png,svg}     from  KFE-079_degree_selection.csv
  Figure 3  KFE-079_fig3_spectrum.{png,svg}   from  KFE-079_gk_spectrum.csv

Brand palette only: Kronos navy/steel, gold/ochre, plasma-pink accent, a green for
the selected / demonstrated value. No gradients / glows / teal. Only dependency:
matplotlib.

Run:  python3 KFE-079_make_figures.py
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


def fig1_latency():
    rows = load("KFE-079_latency.csv")
    # order from slowest to fastest, keep the budget out of the bars
    bars = [r for r in rows if r["tier"] != "budget"]
    bars.sort(key=lambda r: float(r["latency_ms"]), reverse=True)
    budget = next(float(r["latency_ms"]) for r in rows if r["tier"] == "budget")

    names = [r["component"] for r in bars]
    vals = [float(r["latency_ms"]) for r in bars]
    cmap = {"reference": LINE, "shadow": STEEL, "fast": GREEN}
    colors = [PLASMA_INK if r["status"] == "target" else cmap.get(r["tier"], STEEL) for r in bars]

    fig, ax = plt.subplots(figsize=(7.8, 3.9))
    y = list(range(len(vals)))[::-1]
    ax.barh(y, vals, color=colors, height=0.6, zorder=3)
    ax.axvline(budget, color=PLASMA, lw=1.6, ls="--", zorder=4)
    ax.text(budget, 1.02, "50 ms shadow-lead budget", transform=ax.get_xaxis_transform(),
            fontsize=7.8, color=PLASMA_INK, ha="center", va="bottom")
    for yi, v in zip(y, vals):
        lab = (f"{v:g} ms" if v >= 1 else (f"{v*1000:g} us"))
        ax.text(v * 1.4, yi, lab, va="center", ha="left", fontsize=8.2, color=INK, fontweight="bold")

    ax.set_xscale("log")
    ax.set_xlim(2e-3, 1e4)
    ax.set_yticks(y)
    ax.set_yticklabels(names, fontsize=8.6)
    ax.set_xlabel("inference latency per call (ms, log)", fontsize=9.5, color=MUTED)
    ax.set_title("Control latency: every online call clears the shadow budget (KX-L1-A11, BR-L2-A12)",
                 fontsize=9.6, color=INK, fontweight="bold", loc="left", pad=16)
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-079_fig1_latency.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-079_fig1_latency.svg"))
    plt.close(fig)


def fig2_degree():
    rows = load("KFE-079_degree_selection.csv")
    deg = [int(r["degree"]) for r in rows]
    rmse = [float(r["heldout_rmse_Q"]) for r in rows]
    sel_i = next(i for i, r in enumerate(rows) if r["selected"] == "yes")

    fig, ax = plt.subplots(figsize=(7.0, 4.0))
    ax.plot(deg, rmse, "-o", color=STEEL, lw=2.2, markersize=7, zorder=3)
    ax.axhline(0.088, color=GREEN, lw=1.2, ls=":", zorder=2)
    ax.text(deg[-1], 0.088, "  knee, RMSE 0.088", color=GREEN, fontsize=8.0, va="bottom", ha="right")
    # circle the selected degree-three knee
    ax.scatter([deg[sel_i]], [rmse[sel_i]], s=320, facecolors="none", edgecolors=GREEN, linewidths=2.2, zorder=4)
    ax.annotate("degree three selected", xy=(deg[sel_i], rmse[sel_i]), xytext=(deg[sel_i] + 0.6, rmse[sel_i] + 0.14),
                color=GREEN, fontsize=8.6, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=GREEN, lw=1.3))
    for d, v in zip(deg, rmse):
        ax.text(d, v + 0.02, f"{v:.3f}", ha="center", fontsize=7.8, color=MUTED)

    ax.set_xticks(deg)
    ax.set_xlim(0.6, 5.4)
    ax.set_ylim(0, 0.68)
    ax.set_xlabel("polynomial degree of the ridge flux operator", fontsize=9.5, color=MUTED)
    ax.set_ylabel("held-out RMSE in Q", fontsize=9.5, color=MUTED)
    ax.set_title("Operator-order selection: degree three is the parsimonious knee (BR-L2-A12)",
                 fontsize=9.8, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-079_fig2_degree.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-079_fig2_degree.svg"))
    plt.close(fig)


def fig3_spectrum():
    rows = load("KFE-079_gk_spectrum.csv")
    ky = [float(r["ky_rho_s"]) for r in rows]
    pt = [float(r["gamma_PT_cs_a"]) for r in rows]
    nt = [float(r["gamma_NT_cs_a"]) for r in rows]
    a_i = next(i for i, r in enumerate(rows) if r["anchor"] == "yes")

    fig, ax = plt.subplots(figsize=(7.4, 4.1))
    ax.plot(ky, pt, "-o", color=LINE, lw=2.0, markersize=5, zorder=3, label="positive triangularity (reference)")
    ax.plot(ky, nt, "-o", color=STEEL, lw=2.4, markersize=5, zorder=3, label="negative triangularity (delta = -0.30)")
    ax.fill_between(ky, nt, pt, color="#eef3ec", zorder=1)
    # anchor point
    ax.scatter([ky[a_i]], [nt[a_i]], s=90, color=PLASMA_INK, zorder=5)
    ax.annotate("byte-reproduced anchor\ngamma = +0.318 c_s/a", xy=(ky[a_i], nt[a_i]),
                xytext=(ky[a_i] + 0.9, nt[a_i] - 0.12), color=PLASMA_INK, fontsize=8.2, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=PLASMA_INK, lw=1.2))
    ax.text(3.2, 0.60, "negative triangularity suppresses\nthe linear drive by 31 to 60%", color=GREEN,
            fontsize=8.4, ha="left", va="top")

    ax.set_xlim(0, 6.2)
    ax.set_ylim(0, 0.78)
    ax.set_xlabel("binormal wavenumber  k_y rho_s", fontsize=9.5, color=MUTED)
    ax.set_ylabel("linear growth rate  gamma  (c_s/a)", fontsize=9.5, color=MUTED)
    ax.set_title("Linear-gyrokinetic spectrum: the quiet-basin advantage of negative triangularity (BR-L2-A18)",
                 fontsize=9.2, color=INK, fontweight="bold", loc="left", pad=10)
    ax.legend(loc="upper right", fontsize=8.0, frameon=False)
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-079_fig3_spectrum.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-079_fig3_spectrum.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_latency()
    fig2_degree()
    fig3_spectrum()
    print("KFE-079 figures regenerated into ../figures/ (png + svg).")
