#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-068 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-068_fig1_ledger.{png,svg}       from  KFE-068_ledger.csv
  Figure 2  KFE-068_fig2_synchrotron.{png,svg}  from  KFE-068_synchrotron.csv
  Figure 3  KFE-068_fig3_sobol.{png,svg}        from  KFE-068_sensitivity.csv

Brand palette only: Kronos navy, gold/ochre, plasma-pink accent, a green for the
good / adopted value. No gradients / glows / teal. Only dependency: matplotlib.

Run:  python3 KFE-068_make_figures.py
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
STEEL2 = "#4f6f93"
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


def fig1_ledger():
    """Two panels: the plasma power balance (MW) and the plant electrical ledger (MWe)."""
    fig, (axL, axR) = plt.subplots(1, 2, figsize=(7.8, 4.0))

    # ---- (a) plasma power balance ----
    labels = ["charged\nproducts", "neutrons\nP_n", "brems\nP_br", "synchrotron\nP_syn (AFJ)"]
    vals = [4064.6, 233.95, 743.1, 1803.0]
    cols = [GREEN, PLASMA_INK, STEEL2, STEEL]
    x = range(len(vals))
    axL.bar(x, vals, color=cols, width=0.68, zorder=3)
    for xi, v in zip(x, vals):
        axL.text(xi, v + 60, "%.1f" % v if v < 1000 else "%.0f" % v,
                 ha="center", fontsize=8.2, color=INK, fontweight="bold")
    axL.set_xticks(list(x))
    axL.set_xticklabels(labels, fontsize=7.8)
    axL.set_ylim(0, 4600)
    axL.set_ylabel("power (MW)", fontsize=9.2, color=MUTED)
    axL.set_title("(a) plasma power balance\nP_fus 4298.5 MW, f_rad 0.592", fontsize=9.3,
                  color=INK, fontweight="bold", loc="left")
    _frame(axL)

    # ---- (b) plant electrical ledger ----
    # stacked gross (DEC + thermal) vs recirc, with net annotated
    gross_dec, gross_th = 3522.0 * 0.541, 3522.0 * 0.459
    axR.bar([0], [gross_dec], color=GREEN, width=0.6, zorder=3, label="directly converted 54.1%")
    axR.bar([0], [gross_th], bottom=[gross_dec], color=STEEL2, width=0.6, zorder=3, label="thermal 45.9%")
    axR.bar([1], [2672.0], color=GOLD, width=0.6, zorder=3, label="recirculated drive")
    axR.text(0, 3522.0 + 80, "3522.0", ha="center", fontsize=8.4, color=INK, fontweight="bold")
    axR.text(1, 2672.0 - 150, "2672.0", ha="center", fontsize=8.4, color="#ffffff", fontweight="bold")
    axR.annotate("", xy=(1.45, 3522.0), xytext=(1.45, 2672.0),
                 arrowprops=dict(arrowstyle="<->", color=PLASMA_INK, lw=1.5))
    axR.plot([1.3, 1.45], [3522.0, 3522.0], color=PLASMA_INK, lw=0.8)
    axR.plot([1.3, 1.45], [2672.0, 2672.0], color=PLASMA_INK, lw=0.8)
    axR.text(1.5, (3522.0 + 2672.0) / 2, "net\n+850.0\nMWe", fontsize=8.0,
             color=PLASMA_INK, fontweight="bold", va="center", ha="left")
    axR.axhline(3522.0, color=LINE, lw=1.0, ls=":", zorder=1)
    axR.set_xlim(-0.6, 2.0)
    axR.set_xticks([0, 1])
    axR.set_xticklabels(["gross output\n3522.0 MWe", "recirc. drive\n2672.0 MWe"], fontsize=7.8)
    axR.set_ylim(0, 4600)
    axR.set_ylabel("power (MWe)", fontsize=9.2, color=MUTED)
    axR.set_title("(b) plant electrical ledger\nf_rec 0.759 = 1/Q_E, Q_E 1.318", fontsize=9.3,
                  color=INK, fontweight="bold", loc="left")
    axR.legend(fontsize=7.0, loc="upper center", frameon=False, ncol=1,
               handlelength=1.1, handletextpad=0.5)
    _frame(axR)

    fig.suptitle("The recirculation-resolved power ledger (BU-L1-A1)",
                 fontsize=10.6, color=INK, fontweight="bold", x=0.02, ha="left")
    fig.tight_layout(rect=[0, 0, 1, 0.96])
    fig.savefig(os.path.join(FIG, "KFE-068_fig1_ledger.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-068_fig1_ledger.svg"))
    plt.close(fig)


def fig2_synchrotron():
    rows = load("KFE-068_synchrotron.csv")
    names = {"optically thin (no reflection)": "optically thin\n(no reflection)",
             "AFJ reflective cavity": "AFJ reflective\ncavity (adopted)",
             "Trubnikov reflective": "Trubnikov\nreflective"}
    labels, vals, cols = [], [], []
    for r in rows:
        labels.append(names.get(r["model"], r["model"]))
        vals.append(float(r["Q_E"]))
        cols.append(GREEN if "AFJ" in r["model"] else (STEEL2 if "Trubnikov" in r["model"] else GOLD))

    fig, ax = plt.subplots(figsize=(7.8, 3.6))
    x = range(len(vals))
    ax.bar(x, vals, color=cols, width=0.62, zorder=3)
    for xi, v in zip(x, vals):
        ax.text(xi, v + 0.07, "%.2f" % v, ha="center", fontsize=10.0, color=INK, fontweight="bold")
    ax.axhline(1.0, color=PLASMA, lw=1.6, ls="--", zorder=4)
    ax.text(-0.44, 1.14, "Q_E = 1 breakeven", ha="left",
            fontsize=8.0, color=PLASMA_INK, va="bottom", fontweight="bold")
    ax.set_xticks(list(x))
    ax.set_xticklabels(labels, fontsize=8.6)
    ax.set_ylim(0, 5.2)
    ax.set_ylabel("engineering gain Q_E", fontsize=9.3, color=MUTED)
    ax.set_title("The synchrotron closure decides the gain (AG-DR-01)",
                 fontsize=10.6, color=INK, fontweight="bold", loc="left", pad=22)
    ax.text(0.0, 1.015, "every plasma parameter held fixed; net gain also requires first-wall reflectivity R_wall >= 0.83",
            transform=ax.transAxes, fontsize=7.6, color=MUTED, ha="left")
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-068_fig2_synchrotron.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-068_fig2_synchrotron.svg"))
    plt.close(fig)


def fig3_sobol():
    rows = load("KFE-068_sensitivity.csv")
    labels = ["%s\n(%s)" % (r["driver"], r["index_type"]) for r in rows]
    vals = [float(r["value"]) for r in rows]
    colors = [NAVY, STEEL]

    fig, ax = plt.subplots(figsize=(7.8, 3.0))
    y = list(range(len(vals)))[::-1]
    ax.barh(y, vals, color=colors, height=0.5, zorder=3)
    for yi, v in zip(y, vals):
        ax.text(v + 0.012, yi, "%.2f" % v, va="center", fontsize=9.4, color=INK, fontweight="bold")
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=8.2)
    ax.set_xlim(0, 1.0)
    ax.set_xlabel("Sobol sensitivity index", fontsize=9.3, color=MUTED)
    ax.set_title("The carried-open plug gate leads the variance budget (Saltelli-Sobol, HX-05)",
                 fontsize=9.6, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-068_fig3_sobol.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-068_fig3_sobol.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_ledger()
    fig2_synchrotron()
    fig3_sobol()
    print("KFE-068 figures regenerated into ../figures/ (png + svg).")
