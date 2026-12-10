#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-052 figure generator (Dec 2026 Edition, v2).

Regenerates the four package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-052_fig1_particle_balance.{png,svg}  from  KFE-052_particle_balance.csv
  Figure 2  KFE-052_fig2_density_ceiling.{png,svg}   from  KFE-052_density_ceiling.csv
  Figure 3  KFE-052_fig3_ash_exhaust.{png,svg}       from  KFE-052_ash_exhaust.csv
  Figure 4  KFE-052_fig4_peaking_gain.{png,svg}      from  KFE-052_peaking_gain.csv

Brand palette only: Kronos navy, gold, plasma-pink accent. No gradients / glows / teal.
Only dependency: matplotlib.

Run:  python3 KFE-052_make_figures.py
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


def fig1_particle_balance():
    # The source-to-exhaust particle rates on a log axis: burn, ash, prompt loss.
    rows = load("KFE-052_particle_balance.csv")
    labels = [r["label"] for r in rows]
    vals = [float(r["rate_per_s"]) for r in rows]
    tags = [r["rate_label"] for r in rows]
    colors = [STEEL, GOLD, PLASMA]
    y = list(range(len(rows)))[::-1]

    fig, ax = plt.subplots(figsize=(7.4, 3.3))
    for yi, v, c, t in zip(y, vals, colors, tags):
        ax.barh(yi, v, height=0.56, color=c, zorder=3)
        ax.text(v * 1.6, yi, t, va="center", ha="left", fontsize=10, color=INK, fontweight="bold")
    ax.set_xscale("log")
    ax.set_xlim(1e15, 1e21)
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=9.5, color=INK)
    ax.set_xlabel("Rate (particles per second, log scale)", fontsize=9.5, color=MUTED)
    ax.set_title("The closed particle balance: ash is made at essentially the full production rate",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    ax.grid(axis="x", color="#e8edf4", zorder=0)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-052_fig1_particle_balance.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-052_fig1_particle_balance.svg"))
    plt.close(fig)


def fig2_density_ceiling():
    # The neutron wall load binds before the gas limit: design band vs gas reach.
    rows = [r for r in load("KFE-052_density_ceiling.csv") if float(r["neutron_load_pct"]) > 0]
    labels = [f"f$_G$ = {r['f_G']}\n{r['config']}" for r in rows]
    vals = [float(r["neutron_load_pct"]) for r in rows]
    x = list(range(len(rows)))

    fig, ax = plt.subplots(figsize=(7.2, 3.8))
    ax.bar(x, vals, width=0.52, color=[STEEL, PLASMA], zorder=3)
    for xi, v in zip(x, vals):
        ax.text(xi, v + 2, f"{v:.0f}%", ha="center", va="bottom", fontsize=12, color=INK, fontweight="bold")
    ax.annotate("+38% neutron load", xy=(1, 138), xytext=(0.5, 150),
                fontsize=9.2, color=PLASMA, ha="center",
                arrowprops=dict(arrowstyle="->", color=PLASMA, lw=1.2))
    ax.axhline(100, color=STEEL, ls="--", lw=1.1, zorder=2)
    ax.text(len(rows) - 0.5, 103, "design-band reference", fontsize=8.3, color=STEEL, ha="right", va="bottom")
    ax.set_xticks(x)
    ax.set_xticklabels(["0.36  design band", "0.45  gas limit"], fontsize=9.3, color=INK)
    ax.set_ylim(0, 165)
    ax.set_ylabel("First-wall neutron load (% of design band)", fontsize=9.5, color=MUTED)
    ax.set_title("The density ceiling is the neutron budget, not the Greenwald gas limit",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    ax.grid(axis="y", color="#eef2f7", zorder=0)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-052_fig2_density_ceiling.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-052_fig2_density_ceiling.svg"))
    plt.close(fig)


def fig3_ash_exhaust():
    # The exhaust relation f_He = 0.575 tau_He; the 5% tolerance caps tau_He at ~8.7 s.
    rows = load("KFE-052_ash_exhaust.csv")
    tau = [float(r["tau_He_s"]) for r in rows]
    fhe = [float(r["f_He_pct"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.2, 3.8))
    ax.plot(tau, fhe, color=STEEL, lw=2.2, marker="o", ms=4, zorder=3)
    # the 5% ash tolerance point at tau_He ~ 8.7 s
    ax.axhline(5.0, color=PLASMA, ls="--", lw=1.2, zorder=2)
    ax.axvline(8.7, color=PLASMA, ls=":", lw=1.2, zorder=2)
    ax.plot([8.7], [5.0], marker="o", ms=9, color=PLASMA, zorder=4)
    ax.annotate("5% ash tolerance\n$\\tau_{He}$ $\\leq$ 8.7 s  (19% power penalty)",
                xy=(8.7, 5.0), xytext=(9.4, 2.3), fontsize=9.2, color=PLASMA, ha="left",
                arrowprops=dict(arrowstyle="->", color=PLASMA, lw=1.2))
    ax.set_xlim(0, 18)
    ax.set_ylim(0, 11)
    ax.set_xlabel("Effective helium confinement time $\\tau_{He}$ (s)", fontsize=9.5, color=MUTED)
    ax.set_ylabel("Steady helium-ash fraction f$_{He}$ (%)", fontsize=9.5, color=MUTED)
    ax.set_title("Helium-ash steady state: a 5% ash tolerance caps $\\tau_{He}$ at about 8.7 s",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    ax.grid(color="#eef2f7", zorder=0)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-052_fig3_ash_exhaust.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-052_fig3_ash_exhaust.svg"))
    plt.close(fig)


def fig4_peaking_gain():
    # The pellet payoff g(p) = p^2 / (2p - 1) at fixed volume-average density.
    rows = load("KFE-052_peaking_gain.csv")
    p = [float(r["p"]) for r in rows]
    g = [float(r["gain"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.2, 3.8))
    ax.plot(p, g, color=STEEL, lw=2.2, marker="o", ms=5, zorder=3)
    for pi, gi, r in zip(p, g, rows):
        if r["marker"] in ("p2", "p3", "flat"):
            ax.plot([pi], [gi], marker="o", ms=9, color=PLASMA if r["marker"] != "flat" else GOLD, zorder=4)
            ax.text(pi, gi + 0.06, r["gain_label"], ha="center", va="bottom",
                    fontsize=10, color=INK, fontweight="bold")
    ax.set_xlim(0.9, 3.2)
    ax.set_ylim(0.9, 2.0)
    ax.set_xlabel("Core density peaking factor  p = n$_0$ / $\\langle$n$\\rangle$", fontsize=9.5, color=MUTED)
    ax.set_ylabel("Fusion-rate gain  g(p) = p$^2$/(2p-1)", fontsize=9.5, color=MUTED)
    ax.set_title("What pellets buy: core peaking gain at fixed volume-average density (the wall load rises with the fusion rate)",
                 fontsize=10.6, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    ax.grid(color="#eef2f7", zorder=0)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-052_fig4_peaking_gain.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-052_fig4_peaking_gain.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_particle_balance()
    fig2_density_ceiling()
    fig3_ash_exhaust()
    fig4_peaking_gain()
    print("KFE-052 figures regenerated into ../figures/ (png + svg).")
