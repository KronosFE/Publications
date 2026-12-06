#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-084 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-084_fig1_budget.{png,svg}     from  KFE-084_budget.csv
  Figure 2  KFE-084_fig2_coverage.{png,svg}   from  KFE-084_coverage.csv
  Figure 3  KFE-084_fig3_quorum.{png,svg}     from  KFE-084_quorum.csv

Brand palette only: Kronos navy/steel, gold/ochre, plasma-pink accent, a green for
the demonstrated / accepted value. No gradients / glows / teal. Only dependency:
matplotlib.

Run:  python3 KFE-084_make_figures.py
"""
import csv, os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Emit text as <text> elements (not per-glyph path transforms) so the SVG stays
# compact, the labels remain selectable, and the output is stable across runs.
plt.rcParams["svg.fonttype"] = "none"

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


def fig1_budget():
    rows = load("KFE-084_budget.csv")
    labels, p5, mean, p95, anchor, units = [], [], [], [], [], []
    for r in rows:
        labels.append(f"{r['quantity']} ({r['unit']})" if r["unit"] != "-" else r["quantity"])
        p5.append(float(r["P5"])); mean.append(float(r["mean"])); p95.append(float(r["P95"]))
        anchor.append(float(r["anchor"]) if r["anchor"] else None)
        units.append(r["unit"])

    fig, ax = plt.subplots(figsize=(7.8, 4.0))
    y = list(range(len(rows)))[::-1]
    for yi, lo, mu, hi, an in zip(y, p5, mean, p95, anchor):
        span = hi - lo
        # draw the P5-P95 band as a bar, normalised to its own span (0..1)
        ax.plot([0, 1], [yi, yi], color="#c9d2e0", lw=9, solid_capstyle="round", zorder=2)
        ax.plot([0, 1], [yi, yi], color=STEEL, lw=2.2, zorder=3)
        mpos = (mu - lo) / span
        ax.scatter([mpos], [yi], s=80, color=STEEL, zorder=5, label=None)
        if an is not None:
            apos = (an - lo) / span
            ax.scatter([apos], [yi], s=130, marker="D", facecolors=GOLD, edgecolors="#8a6a1e",
                       linewidths=0.8, zorder=6)
        # end labels: P5 (left), P95 (right); mean and anchor values near their marks
        ax.text(-0.02, yi, f"{lo:g}", va="center", ha="right", fontsize=8.0, color=MUTED)
        ax.text(1.02, yi, f"{hi:g}", va="center", ha="left", fontsize=8.0, color=MUTED)
        ax.text(mpos, yi + 0.26, f"mean {mu:g}", va="bottom", ha="center", fontsize=7.6, color=STEEL)
        if an is not None:
            ax.text(apos, yi - 0.30, f"anchor {an:g}", va="top", ha="center", fontsize=7.6, color="#8a6a1e")

    ax.set_xlim(-0.14, 1.14)
    ax.set_ylim(-0.7, len(rows) - 0.1)
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=8.8)
    ax.set_xticks([])
    ax.set_xlabel("each figure of merit normalised to its own P5 to P95 band", fontsize=9.2, color=MUTED)
    ax.set_title("Calibrated uncertainty budget: anchors inside their bands (KX-L1-A5)",
                 fontsize=9.3, color=INK, fontweight="bold", loc="left", pad=16)
    # legend proxies
    ax.scatter([], [], s=80, color=STEEL, label="mean")
    ax.scatter([], [], s=130, marker="D", facecolors=GOLD, edgecolors="#8a6a1e", label="frozen anchor")
    ax.legend(loc="lower right", fontsize=8.0, frameon=False, ncol=2)
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-084_fig1_budget.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-084_fig1_budget.svg"))
    plt.close(fig)


def fig2_coverage():
    rows = load("KFE-084_coverage.csv")
    nom = [float(r["nominal"]) for r in rows]
    conf = [float(r["conformal_norm"]) for r in rows]
    gauss = [float(r["naive_gaussian"]) for r in rows]

    fig, ax = plt.subplots(figsize=(6.6, 4.2))
    # ideal diagonal
    ax.plot([0.68, 1.0], [0.68, 1.0], color=LINE, lw=1.4, ls="--", zorder=2, label="ideal (nominal = empirical)")
    # +/- 3% acceptance band around the diagonal
    ax.fill_between([0.68, 1.0], [0.65, 0.97], [0.71, 1.03], color="#eef3ec", zorder=1,
                    label="+/- 3% acceptance band")
    ax.plot(nom, conf, "-o", color=GREEN, lw=2.2, markersize=6, zorder=4,
            label="normalised split-conformal")
    ax.plot(nom, gauss, "-s", color=PLASMA_INK, lw=2.0, markersize=5, zorder=3,
            label="naive Gaussian interval")
    ax.text(0.705, 0.74, "conformal tracks nominal\nmax deviation 1.0%", color=GREEN,
            fontsize=8.2, ha="left", va="top")
    ax.text(0.90, 0.86, "Gaussian under-covers\nin the right tail", color=PLASMA_INK,
            fontsize=8.0, ha="left", va="top")

    ax.set_xlim(0.68, 1.0)
    ax.set_ylim(0.66, 1.0)
    ax.set_xlabel("nominal coverage  1 - alpha", fontsize=9.5, color=MUTED)
    ax.set_ylabel("empirical coverage", fontsize=9.5, color=MUTED)
    ax.set_title("Conformal coverage tracks nominal; Gaussian does not (KFE-CF-SH-073)",
                 fontsize=8.8, color=INK, fontweight="bold", loc="left", pad=10)
    ax.legend(loc="lower right", fontsize=7.8, frameon=False)
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-084_fig2_coverage.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-084_fig2_coverage.svg"))
    plt.close(fig)


def fig3_quorum():
    rows = load("KFE-084_quorum.csv")
    cov = [float(r["coverage"]) for r in rows]
    sh = [float(r["single_healthy"]) for r in rows]
    sf = [float(r["single_fooled"]) for r in rows]
    qc = [float(r["quorum_clean"]) for r in rows]
    qx = [float(r["quorum_corrupted"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.2, 4.2))
    ax.plot(cov, sf, "-o", color=PLASMA_INK, lw=2.4, markersize=5, zorder=4,
            label="single fooled detector (trusts the corrupted channel)")
    ax.plot(cov, sh, "--", color=LINE, lw=1.8, zorder=2, label="single healthy detector")
    ax.plot(cov, qx, "-o", color=STEEL, lw=2.4, markersize=5, zorder=4,
            label="majority quorum, carrying the corrupted channel")
    ax.plot(cov, qc, ":", color=GREEN, lw=2.0, zorder=3, label="majority quorum, uncorrupted")

    # anchor annotations
    ax.annotate("0.45 vs 0.19 at 20% coverage", xy=(0.20, 0.45), xytext=(0.40, 0.49),
                color=PLASMA_INK, fontsize=8.0, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=PLASMA_INK, lw=1.1))
    ax.annotate("0.36 vs 0.32 at half coverage", xy=(0.50, 0.36), xytext=(0.52, 0.20),
                color=STEEL, fontsize=8.0, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=STEEL, lw=1.1))

    ax.set_xlim(0.08, 1.0)
    ax.set_ylim(0.08, 0.74)
    ax.set_xlabel("coverage (fraction of queries acted on)", fontsize=9.5, color=MUTED)
    ax.set_ylabel("selective risk on the acted queries", fontsize=9.5, color=MUTED)
    ax.set_title("A majority quorum is robust to one fooled detector (KFE-CF-SH-027)",
                 fontsize=9.6, color=INK, fontweight="bold", loc="left", pad=10)
    ax.legend(loc="upper left", fontsize=7.6, frameon=False)
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-084_fig3_quorum.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-084_fig3_quorum.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_budget()
    fig2_coverage()
    fig3_quorum()
    print("KFE-084 figures regenerated into ../figures/ (png + svg).")
