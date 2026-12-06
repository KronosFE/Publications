#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-044 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-044_fig1_seed_ladder.{png,svg}  from  KFE-044_seed_ladder.csv
  Figure 2  KFE-044_fig2_target_flux.{png,svg}  from  KFE-044_target_flux.csv
  Figure 3  KFE-044_fig3_montecarlo.{png,svg}   from  KFE-044_montecarlo.csv

Brand palette only: Kronos navy, gold, plasma-pink accent. No gradients / glows / teal.
Only dependency: matplotlib.

Run:  python3 KFE-044_make_figures.py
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
PLASMA = "#F24FAA"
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


def fig1_seed_ladder():
    # The argon-seed ladder: geometry walks the required seed down from 6.4% to ~0.5%.
    rows = load("KFE-044_seed_ladder.csv")
    labels = [r["geometry"].replace(" x ", "\n x ") for r in rows]
    vals = [float(r["seed_fraction_pct"]) for r in rows]
    tags = [r["seed_label"] for r in rows]
    gains = [r["g_stack_label"] for r in rows]
    x = list(range(len(rows)))

    fig, ax = plt.subplots(figsize=(7.4, 3.8))
    ax.bar(x, vals, width=0.6, color=[STEEL, STEEL, GOLD, PLASMA], zorder=3)
    for xi, v, t, g in zip(x, vals, tags, gains):
        ax.text(xi, v + 0.15, t, ha="center", va="bottom", fontsize=10, color=INK, fontweight="bold")
        ax.text(xi, v + 0.55, g, ha="center", va="bottom", fontsize=8.2, color=MUTED)
    ax.axhline(1.0, color=PLASMA, ls="--", lw=1.2, zorder=2)
    ax.text(len(rows) - 0.5, 1.08, "core-tolerable budget", fontsize=8.3, color=PLASMA, ha="right", va="bottom")
    ax.set_xticks(x)
    ax.set_xticklabels(["single null", "Super-X", "+ double null", "+ snowflake"],
                       fontsize=9, color=INK)
    ax.set_ylim(0, 7.6)
    ax.set_ylabel("Required argon seed to detach (%)", fontsize=9.5, color=MUTED)
    ax.set_title("The argon-seed ladder: geometry walks the required seed from 6.4% to ~0.5%",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    ax.grid(axis="y", color="#eef2f7", zorder=0)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-044_fig1_seed_ladder.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-044_fig1_seed_ladder.svg"))
    plt.close(fig)


def fig2_target_flux():
    # The attached target flux sits far above the material limit (log axis).
    rows = load("KFE-044_target_flux.csv")
    labels = ["Parallel flux q∥", "Attached (single null)", "Attached (Super-X)", "Material limit"]
    vals = [float(r["value"]) for r in rows]
    colors = [PLASMA, STEEL, GOLD, NAVY]
    y = list(range(len(rows)))[::-1]

    fig, ax = plt.subplots(figsize=(7.4, 3.5))
    for yi, v, c in zip(y, vals, colors):
        ax.barh(yi, v, height=0.56, color=c, zorder=3)
        txt = f"{v:,.0f} MW/m²" + (" (q∥)" if v == 27400 else "")
        ax.text(v * 1.15, yi, txt, va="center", ha="left", fontsize=9.5, color=INK, fontweight="bold")
    ax.axvline(10, color=NAVY, ls="--", lw=1.3, zorder=2)
    ax.set_xscale("log")
    ax.set_xlim(5, 1e5)
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=9.5, color=INK)
    ax.set_xlabel("Peak target heat load (MW/m², log scale); the 10 MW/m² engineering limit dashed",
                  fontsize=9.5, color=MUTED)
    ax.set_title("Geometric spreading lowers the attached target, but dissipation is still required",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    ax.grid(axis="x", color="#e8edf4", zorder=0)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-044_fig2_target_flux.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-044_fig2_target_flux.svg"))
    plt.close(fig)


def fig3_montecarlo():
    # Monte-Carlo closure probability at c_Ar <= 0.5% argon, by configuration.
    rows = load("KFE-044_montecarlo.csv")
    labels = ["Super-X\nalone", "Super-X\nx double null", "Super-X x double\nnull x snowflake"]
    vals = [float(r["closure_prob_pct"]) for r in rows]
    x = list(range(len(rows)))

    fig, ax = plt.subplots(figsize=(7.2, 3.8))
    ax.bar(x, vals, width=0.58, color=[STEEL, GOLD, PLASMA], zorder=3)
    for xi, v in zip(x, vals):
        ax.text(xi, v + 2, f"{v:.0f}%", ha="center", va="bottom", fontsize=11, color=INK, fontweight="bold")
    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=9, color=INK)
    ax.set_ylim(0, 105)
    ax.set_ylabel("P(required argon seed ≤ 0.5%)  (%)", fontsize=9.5, color=MUTED)
    ax.set_title("Monte-Carlo closure probability (N = 4000): only the full stack closes",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    ax.grid(axis="y", color="#eef2f7", zorder=0)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-044_fig3_montecarlo.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-044_fig3_montecarlo.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_seed_ladder()
    fig2_target_flux()
    fig3_montecarlo()
    print("KFE-044 figures regenerated into ../figures/ (png + svg).")
