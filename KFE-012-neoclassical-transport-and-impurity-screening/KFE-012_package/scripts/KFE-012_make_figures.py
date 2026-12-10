#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-012 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-012_fig1_bootstrap_ratio.{png,svg}  from  KFE-012_neo_bootstrap.csv
  Figure 2  KFE-012_fig2_model_bracket.{png,svg}    from  KFE-012_model_bracket.csv
  Figure 3  KFE-012_fig3_impurity_headroom.{png,svg} from KFE-012_impurity_cooling.csv

Brand palette only: Kronos navy, gold, plasma-pink accent. No gradients / glows / teal.
Only dependency: matplotlib.

Run:  python3 KFE-012_make_figures.py
"""
import csv, os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.normpath(os.path.join(HERE, "..", "data"))
FIG = os.path.normpath(os.path.join(HERE, "..", "figures"))

NAVY = "#12233f"
STEEL = "#1e3a6a"
GOLD = "#b8882e"
PLASMA = "#F24FAA"
GREEN = "#2f7a44"
INK = "#1b2431"
MUTED = "#5a6472"


def load(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _frame(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)


def fig1_bootstrap_ratio():
    rows = load("KFE-012_neo_bootstrap.csv")
    x = [float(r["r_a"]) for r in rows]
    ratio = [float(r["neo_to_sauter"]) for r in rows]
    labels = [f"r/a {r['r_a']}" for r in rows]

    fig, ax = plt.subplots(figsize=(7.0, 3.8))
    xs = list(range(len(rows)))
    ax.bar(xs, ratio, width=0.44, color=GOLD, zorder=3)
    for xi, rt in zip(xs, ratio):
        ax.text(xi, rt + 0.006, f"{rt:.3f}", ha="center", va="bottom",
                fontsize=10.5, color=INK, fontweight="bold")
    ax.plot(xs, ratio, marker="o", ms=7, color="#9b6a12", lw=1.4, ls="--", zorder=4)
    ax.axhline(1.0, color=STEEL, ls=":", lw=1.2, zorder=1)
    ax.text(len(xs) - 1, 1.004, "Sauter = 1.00 (analytic fit)", ha="right", va="bottom",
            fontsize=8.5, color=MUTED)
    ax.axhline(0.83, color=PLASMA, ls="--", lw=1.4, zorder=1)
    ax.text(0, 0.834, "register anchor ~0.83", ha="left", va="bottom", fontsize=8.5, color=PLASMA)
    ax.set_xticks(xs)
    ax.set_xticklabels(labels, fontsize=10, color=INK)
    ax.set_ylim(0.70, 1.02)
    ax.set_ylabel("NEO bootstrap / Sauter", fontsize=9.5, color=MUTED)
    ax.set_title("The bootstrap current climbs toward unity as collisionality rises",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    ax.grid(axis="y", color="#e8edf4", zorder=0)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-012_fig1_bootstrap_ratio.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-012_fig1_bootstrap_ratio.svg"))
    plt.close(fig)


def fig2_model_bracket():
    rows = load("KFE-012_model_bracket.csv")
    labels = [r["model"] for r in rows]
    vals = [float(r["j_bootstrap_code"]) * 1e2 for r in rows]  # code units x10^-2
    y = list(range(len(rows)))[::-1]
    colors = [GOLD if r["model"].startswith("NEO") else STEEL for r in rows]

    fig, ax = plt.subplots(figsize=(7.2, 3.6))
    for yi, v, c in zip(y, vals, colors):
        ax.barh(yi, v, height=0.56, color=c, alpha=1.0 if c == GOLD else 0.6, zorder=3)
        ax.text(v + 0.015, yi, f"{v:.3f}", va="center", ha="left", fontsize=10,
                color=INK, fontweight="bold")
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=9.5, color=INK)
    ax.set_xlim(0, 1.45)
    ax.set_xlabel(r"Parallel bootstrap current at r/a = 0.6 (code units $j_\parallel/B_{unit}$, $\times10^{-2}$)",
                  fontsize=9.5, color=MUTED)
    ax.set_title("NEO lands inside the factor-2.5 model spread and pins the number",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    ax.grid(axis="x", color="#e8edf4", zorder=0)
    ax.legend(handles=[Patch(facecolor=GOLD, label="NEO (drift-kinetic, first principles)"),
                       Patch(facecolor=STEEL, alpha=0.6, label="analytic model")],
              loc="lower right", fontsize=8.5, frameon=False)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-012_fig2_model_bracket.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-012_fig2_model_bracket.svg"))
    plt.close(fig)


def fig3_impurity_headroom():
    rows = {r["species"]: r for r in load("KFE-012_impurity_cooling.csv")}
    w = rows["tungsten"]
    slope = float(w["sensitivity_MW_per_ppm"])      # 0.19 MW/ppm
    ceil = float(w["tolerable_ppm"])                # 3 ppm
    addon = float(w["addon_MW_at_ceiling"])         # ~0.6 MW

    xs = [i * 0.1 for i in range(0, 51)]            # 0..5 ppm
    ys = [slope * x for x in xs]
    fig, ax = plt.subplots(figsize=(7.0, 3.8))
    ax.plot(xs, ys, color=GOLD, lw=2.6, label="tungsten: 0.19 MW / ppm")
    ax.axvline(ceil, color=PLASMA, ls="--", lw=1.4)
    ax.plot([ceil], [slope * ceil], marker="o", ms=8, color=GOLD, zorder=5)
    ax.annotate(f"ceiling {ceil:g} ppm\n~{addon:g} MW add-on", (ceil, slope * ceil),
                textcoords="offset points", xytext=(10, -6), fontsize=9, color=INK)
    ax.fill_between([0, ceil], [0, 0], [slope * ceil, slope * ceil], color="#f1ecf6", zorder=0)
    ax.text(ceil / 2, slope * ceil * 0.5, "screening-held\nresidue", ha="center", va="center",
            fontsize=8.5, color=MUTED)
    ax.set_xlim(0, 5)
    ax.set_ylim(0, 1.0)
    ax.set_xlabel("Core tungsten concentration (ppm)", fontsize=9.5, color=MUTED)
    ax.set_ylabel("Impurity radiated-power add-on (MW)", fontsize=9.5, color=MUTED)
    ax.set_title("The radiative budget sets a few-ppm tungsten ceiling (ADAS, 15 keV)",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    ax.grid(color="#e8edf4", zorder=0)
    ax.legend(loc="upper left", fontsize=8.5, frameon=False)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-012_fig3_impurity_headroom.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-012_fig3_impurity_headroom.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_bootstrap_ratio()
    fig2_model_bracket()
    fig3_impurity_headroom()
    print("KFE-012 figures regenerated into ../figures/ (png + svg).")
