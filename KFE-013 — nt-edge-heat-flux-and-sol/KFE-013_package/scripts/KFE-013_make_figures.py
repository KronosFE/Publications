#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-013 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-013_fig1_exhaust_ladder.{png,svg}   from  KFE-013_exhaust.csv
  Figure 2  KFE-013_fig2_uedge_detachment.{png,svg} from  KFE-013_uedge_scan.csv
  Figure 3  KFE-013_fig3_seeding_ladder.{png,svg}   from  KFE-013_seeding_ladder.csv

Brand palette only: Kronos navy, gold, plasma-pink accent. No gradients / glows / teal.
Only dependency: matplotlib.

Run:  python3 KFE-013_make_figures.py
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


def fig1_exhaust_ladder():
    # The unmitigated attached exhaust sits far above the material limit (log axis).
    rows = load("KFE-013_exhaust.csv")
    labels = [r["label"] for r in rows]
    vals = [float(r["value"]) for r in rows]
    colors = [PLASMA, STEEL, GOLD, NAVY]
    y = list(range(len(rows)))[::-1]

    fig, ax = plt.subplots(figsize=(7.4, 3.5))
    for yi, v, c in zip(y, vals, colors):
        ax.barh(yi, v, height=0.56, color=c, zorder=3)
        ax.text(v * 1.15, yi, f"{v:,.0f}" + (" MW/m²" if v != 27400 else " MW/m² (q∥)"),
                va="center", ha="left", fontsize=9.5, color=INK, fontweight="bold")
    ax.axvline(10, color=NAVY, ls="--", lw=1.3, zorder=2)
    ax.set_xscale("log")
    ax.set_xlim(5, 1e5)
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=9.5, color=INK)
    ax.set_xlabel("Heat load (MW/m², log scale); the 10 MW/m² steady material limit dashed",
                  fontsize=9.5, color=MUTED)
    ax.set_title("The attached exhaust is far above the material limit: dissipation is mandatory",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    ax.grid(axis="x", color="#e8edf4", zorder=0)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-013_fig1_exhaust_ladder.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-013_fig1_exhaust_ladder.svg"))
    plt.close(fig)


def fig2_uedge_detachment():
    rows = load("KFE-013_uedge_scan.csv")
    nu = [float(r["n_e_u_m3"]) for r in rows]
    tet = [float(r["T_e_t_eV"]) for r in rows]
    comp = [float(r["n_t_over_n_u"]) for r in rows]
    states = [r["state"] for r in rows]

    fig, ax = plt.subplots(figsize=(7.2, 3.8))
    ax.plot(nu, tet, "-o", color=GOLD, lw=2.4, ms=8, zorder=4, label="target T$_{e,t}$")
    ax.axhline(5, color=PLASMA, ls="--", lw=1.3, zorder=2)
    ax.text(nu[0], 5.5, "5 eV detachment threshold", fontsize=8.5, color=PLASMA, va="bottom")
    for x, y, s in zip(nu, tet, states):
        ax.annotate(f"{y:g} eV\n{s}", (x, y), textcoords="offset points", xytext=(6, 10),
                    fontsize=8.3, color=INK)
    ax.set_xlabel("Upstream separatrix density  n$_{e,u}$  (m$^{-3}$)", fontsize=9.5, color=MUTED)
    ax.set_ylabel("Target electron temperature  T$_{e,t}$  (eV)", fontsize=9.5, color=MUTED)
    ax.set_title("Converged UEDGE density scan: the target collapses into detachment",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    ax.grid(color="#eef2f7", zorder=0)
    ax2 = ax.twinx()
    ax2.plot(nu, comp, "-s", color=STEEL, lw=1.6, ms=6, alpha=0.8, zorder=3,
             label="compression n$_t$/n$_u$")
    ax2.set_ylabel("Divertor/upstream compression  n$_t$/n$_u$", fontsize=9.5, color=STEEL)
    ax2.tick_params(colors=STEEL)
    ax2.spines["top"].set_visible(False)
    ax.annotate("n$_t$/n$_u$ = 31 at onset\n(1-D arbiter ~27)", (nu[-1], comp[-1]),
                xycoords=ax2.get_xaxis_transform(), textcoords="offset points",
                xytext=(-30, -42), fontsize=8.3, color=STEEL)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-013_fig2_uedge_detachment.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-013_fig2_uedge_detachment.svg"))
    plt.close(fig)


def fig3_seeding_ladder():
    rows = [r for r in load("KFE-013_seeding_ladder.csv") if r["seed_fraction_pct"] != "0.0"]
    labels = [r["geometry"] for r in rows]
    vals = [float(r["seed_fraction_pct"]) for r in rows]
    tags = [r["seed_label"] for r in rows]
    x = list(range(len(rows)))

    fig, ax = plt.subplots(figsize=(7.2, 3.6))
    bars = ax.bar(x, vals, width=0.6, color=[STEEL, STEEL, GOLD, PLASMA], zorder=3)
    for xi, v, t in zip(x, vals, tags):
        ax.text(xi, v + 0.15, t, ha="center", va="bottom", fontsize=9.5, color=INK, fontweight="bold")
    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=8.6, color=INK, rotation=12, ha="right")
    ax.set_ylim(0, 7.4)
    ax.set_ylabel("Seed fraction required to detach (%)", fontsize=9.5, color=MUTED)
    ax.set_title("Divertor geometry walks the required seed fraction down from 6.4% to ~0.5%",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    ax.grid(axis="y", color="#eef2f7", zorder=0)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-013_fig3_seeding_ladder.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-013_fig3_seeding_ladder.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_exhaust_ladder()
    fig2_uedge_detachment()
    fig3_seeding_ladder()
    print("KFE-013 figures regenerated into ../figures/ (png + svg).")
