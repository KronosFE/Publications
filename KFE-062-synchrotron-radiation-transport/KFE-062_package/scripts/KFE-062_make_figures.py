#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-062 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-062_fig1_maxqe.{png,svg}        from  KFE-062_maxqe.csv
  Figure 2  KFE-062_fig2_syncmodels.{png,svg}   from  KFE-062_sync_models.csv
  Figure 3  KFE-062_fig3_reflectivity.{png,svg} from  KFE-062_reflectivity.csv

Brand palette only: Kronos navy, gold/ochre, plasma-pink accent, a green for the
selected / good value. No gradients / glows / teal. Only dependency: matplotlib.

Run:  python3 KFE-062_make_figures.py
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


def fig1_maxqe():
    rows = load("KFE-062_maxqe.csv")
    te = [float(r["T_e_keV"]) for r in rows]
    qe = [float(r["Q_E"]) for r in rows]
    design = next(r for r in rows if r["point"] == "design")
    td, qd = float(design["T_e_keV"]), float(design["Q_E"])

    fig, ax = plt.subplots(figsize=(7.6, 4.3))
    # engineering breakeven
    ax.axhspan(0.80, 1.0, color="#fdeef7", zorder=0)
    ax.axhline(1.0, color=PLASMA, lw=1.4, ls="--", zorder=1)
    ax.text(79.4, 1.006, "Q_E = 1 engineering breakeven", fontsize=7.8, color=PLASMA_INK, va="bottom")
    # concave guide through the three anchors (quadratic fit)
    import numpy as _np
    cfit = _np.polyfit(te, qe, 2)
    xs = _np.linspace(min(te) - 2, max(te) + 2, 200)
    ax.plot(xs, _np.polyval(cfit, xs), "-", color=STEEL, lw=1.8, zorder=2)
    for r in rows:
        x, y = float(r["T_e_keV"]), float(r["Q_E"])
        col = GREEN if r["point"] == "design" else (STEEL if y >= 1 else PLASMA)
        ax.plot([x], [y], "o", ms=8 if r["point"] == "design" else 6, color=col,
                mec="#12233f", mew=0.8, zorder=4)
        ax.annotate("%.3f" % y, xy=(x, y), xytext=(0, 9), textcoords="offset points",
                    ha="center", fontsize=8.6, color=col, fontweight="bold")
    ax.annotate("T_e* %.2f keV" % td, xy=(td, qd), xytext=(0, 22), textcoords="offset points",
                ha="center", fontsize=8.2, color=GREEN, fontweight="bold")
    ax.set_xlim(78, 101)
    ax.set_ylim(0.80, 1.40)
    ax.set_xlabel("central-cell electron temperature T_e (keV)", fontsize=9.5, color=MUTED)
    ax.set_ylabel("engineering gain Q_E", fontsize=9.5, color=MUTED)
    ax.set_title("The maximum-Q_E temperature is pinned by the radiation balance (KX-L1-A3-BU)",
                 fontsize=10.2, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    ax.text(0.99, 0.05, "f_rad 0.447 / 0.592 / 0.778 across the window",
            transform=ax.transAxes, fontsize=7.4, color=MUTED, ha="right")
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-062_fig1_maxqe.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-062_fig1_maxqe.svg"))
    plt.close(fig)


def fig2_syncmodels():
    rows = load("KFE-062_sync_models.csv")
    order = ["synchrotron_trubnikov", "synchrotron_afj", "synchrotron_optically_thin"]
    labels = {"synchrotron_trubnikov": "Trubnikov",
              "synchrotron_afj": "AFJ (used)",
              "synchrotron_optically_thin": "optically thin"}
    vals = {r["term_model"]: float(r["power_MW"]) for r in rows}
    y = list(range(len(order)))[::-1]
    colors = {"synchrotron_trubnikov": "#8ba6c8", "synchrotron_afj": PLASMA,
              "synchrotron_optically_thin": "#d8b26a"}

    fig, ax = plt.subplots(figsize=(7.6, 3.4))
    for yi, key in zip(y, order):
        ax.barh(yi, vals[key], color=colors[key], height=0.56, zorder=3,
                edgecolor="#8a6a1e" if key == "synchrotron_optically_thin" else "none",
                linewidth=1.0)
        ax.text(vals[key] * 1.12, yi, "%s MW" % format(int(round(vals[key])), ","),
                va="center", fontsize=9.0, color=INK, fontweight="bold")
    # reference lines
    ax.axvline(4298.5, color=GOLD, lw=1.4, ls="--", zorder=4)
    ax.text(4298.5 * 1.05, 1.9, "P_fus 4298.5 MW", fontsize=7.8, color="#8a6a1e", va="center", rotation=90)
    ax.axvline(743.10, color="#b87fae", lw=1.2, ls=":", zorder=4)
    ax.set_yticks(y)
    ax.set_yticklabels([labels[k] for k in order], fontsize=9.0)
    ax.set_xscale("log")
    ax.set_xlim(500, 150000)
    ax.set_xlabel("reabsorbed synchrotron loss (MW, logarithmic)", fontsize=9.5, color=MUTED)
    ax.set_title("The model-form spread: optically thin / AFJ ~ 37x (KX-L1-A3-BU)",
                 fontsize=10.2, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-062_fig2_syncmodels.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-062_fig2_syncmodels.svg"))
    plt.close(fig)


def fig3_reflectivity():
    rows = load("KFE-062_reflectivity.csv")
    R = [float(r["R_wall"]) for r in rows]
    P = [float(r["P_sync_MW"]) for r in rows]
    pairs = sorted(zip(R, P))
    R = [a for a, _ in pairs]
    P = [b for _, b in pairs]

    fig, ax = plt.subplots(figsize=(7.6, 4.1))
    # floor band R < 0.83
    ax.axvspan(0.68, 0.83, color="#fdeef7", zorder=0)
    ax.axvline(0.83, color=PLASMA, lw=1.5, ls="--", zorder=2)
    ax.text(0.832, max(P) * 0.96, "floor R_wall ~ 0.83\nQ_E < 1 below", fontsize=7.8,
            color=PLASMA_INK, va="top")
    ax.plot(R, P, "-", color=STEEL, lw=2.2, zorder=3)
    for r in rows:
        if r["kind"] in ("design", "floor") or abs(float(r["R_wall"]) - 0.90) < 1e-9:
            x, y = float(r["R_wall"]), float(r["P_sync_MW"])
            col = GREEN if r["kind"] == "design" else PLASMA_INK
            ax.plot([x], [y], "o", ms=6.5, color=col, mec="#12233f", mew=0.7, zorder=4)
            tag = "design ~ 1803 MW" if r["kind"] == "design" else ("1904 MW" if abs(x - 0.90) < 1e-9 else "")
            if tag:
                ax.annotate(tag, xy=(x, y), xytext=(0, 10), textcoords="offset points",
                            ha="center", fontsize=8.0, color=col, fontweight="bold")
    ax.set_xlim(0.68, 0.96)
    ax.set_xlabel("first-wall power reflectivity R_wall", fontsize=9.5, color=MUTED)
    ax.set_ylabel("reabsorbed synchrotron loss (MW)", fontsize=9.5, color=MUTED)
    ax.set_title("The wall-reflectivity gate: loss ~ sqrt(1 - R_wall) (AG-DR-01)",
                 fontsize=10.2, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-062_fig3_reflectivity.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-062_fig3_reflectivity.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_maxqe()
    fig2_syncmodels()
    fig3_reflectivity()
    print("KFE-062 figures regenerated into ../figures/ (png + svg).")
