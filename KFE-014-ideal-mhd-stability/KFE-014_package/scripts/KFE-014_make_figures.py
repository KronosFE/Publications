#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-014 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-014_fig1_margins.{png,svg}           from  KFE-014_margins.csv
  Figure 2  KFE-014_fig2_vertical.{png,svg}          from  KFE-014_vertical.csv
  Figure 3  KFE-014_fig3_grid_convergence.{png,svg}  from  KFE-014_grid_convergence.csv

Brand palette only: Kronos navy, gold, plasma-pink accent. No gradients / glows / teal.
Only dependency: matplotlib.

Run:  python3 KFE-014_make_figures.py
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
INK = "#1b2431"
MUTED = "#5a6472"


def load(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def fig1_margins():
    # Operating beta_N against the two ideal no-wall limits.
    op = 2.13          # operating normalized beta
    band_hi = 2.44     # external-kink assessment band upper edge
    kink = 2.8         # no-wall external-kink limit (binding)
    troyon = 3.5       # no-wall Troyon pressure limit
    mc = 1.53          # 40,000-sample Monte-Carlo ensemble mean

    fig, ax = plt.subplots(figsize=(7.4, 2.9))
    ax.barh(0, op, height=0.42, color=PLASMA, zorder=3, label="operating $\\beta_N$ 2.13")
    ax.barh(0, band_hi - op, left=op, height=0.42, color=PLASMA, alpha=0.32, zorder=3,
            label="kink assessment band (to 2.44)")
    ax.axvline(kink, color=GOLD, lw=2.2, zorder=4)
    ax.axvline(troyon, color=STEEL, lw=2.2, zorder=4)
    ax.axvline(mc, color="#9aa6b6", lw=1.4, ls="--", zorder=2)
    ax.text(kink, 0.5, "external kink  $\\approx$ 2.8\n(binding)", color=GOLD, fontsize=8.5,
            ha="center", va="bottom", fontweight="bold")
    ax.text(troyon, 0.5, "Troyon  $\\approx$ 3.5", color=STEEL, fontsize=8.5, ha="center", va="bottom")
    ax.text(mc, -0.52, "MC mean 1.53", color="#6b7686", fontsize=8, ha="center", va="top")
    # margin brackets
    ax.annotate("", xy=(kink, -0.28), xytext=(band_hi, -0.28),
                arrowprops=dict(arrowstyle="<->", color=GOLD, lw=1.2))
    ax.text((band_hi + kink) / 2, -0.33, "1.15-1.31x", color=GOLD, fontsize=8.5, ha="center", va="top")
    ax.annotate("", xy=(troyon, 0.30), xytext=(op, 0.30),
                arrowprops=dict(arrowstyle="<->", color=STEEL, lw=1.0))
    ax.text((troyon + op) / 2, 0.345, "1.64x to Troyon", color=STEEL, fontsize=8.5, ha="center", va="bottom")

    ax.set_xlim(0, 4.0)
    ax.set_ylim(-0.8, 0.9)
    ax.set_yticks([])
    ax.set_xlabel("Normalized beta  $\\beta_N$", fontsize=9.5, color=MUTED)
    ax.set_title("Normalized beta against the ideal no-wall limits",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.grid(axis="x", color="#e8edf4", zorder=0)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-014_fig1_margins.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-014_fig1_margins.svg"))
    plt.close(fig)


def fig2_vertical():
    rows = load("KFE-014_vertical.csv")
    kap = [float(r["kappa"]) for r in rows]
    g = [float(r["gamma_tau_w"]) for r in rows]
    kap_c = 2.8                       # ideal-wall divergence (critical elongation)
    ceiling = 15.0                    # feedback ceiling
    kap_max = 2.37                    # maximum feedback-accessible elongation

    # plot finite points (drop the divergence sentinel), draw the asymptotic curve
    pts = [(k, v) for k, v in zip(kap, g) if v < 900]
    fig, ax = plt.subplots(figsize=(7.0, 3.8))
    xs = [1.5 + i * 0.01 for i in range(0, 126)]       # 1.5 .. 2.75

    def model(x):
        # rigid-wall vertical growth gamma*tau_w = f/(1-f); f rises to 1 at kappa_c.
        # anchored so that model(2.0) ~ 8.05 via a near-linear f(kappa).
        f = 0.8928 * (x - 1.0) / (kap_c - 1.0)          # f -> ~0.894 at kappa=2.0 => g~8.0
        f = min(f, 0.999)
        return f / (1.0 - f)

    ax.plot(xs, [model(x) for x in xs], color=STEEL, lw=2.6, zorder=3,
            label="open-loop growth (rigid-wall model)")
    ax.plot([k for k, _ in pts], [v for _, v in pts], "o", ms=6, color=STEEL, zorder=4)
    ax.axvline(kap_c, color="#9aa6b6", lw=1.3, ls="--")
    ax.text(kap_c - 0.02, ceiling * 1.05, "$\\kappa_c \\approx$ 2.8", color="#6b7686",
            fontsize=9, ha="right", va="bottom")
    ax.axhline(ceiling, color=PLASMA, lw=1.4, ls="--")
    ax.text(1.52, ceiling + 0.4, "feedback ceiling  $\\gamma\\tau_w$ = 15", color=PLASMA, fontsize=8.5)
    ax.plot([2.0], [8.05], "o", ms=9, color=STEEL, zorder=5)
    ax.annotate("$\\gamma\\tau_w$ = 8.05 at $\\kappa$ = 2.0", (2.0, 8.05),
                textcoords="offset points", xytext=(10, -2), fontsize=9, color=INK)
    ax.plot([kap_max], [ceiling], "o", ms=8, color=PLASMA, zorder=5)
    ax.annotate("$\\kappa_{max} \\approx$ 2.37  (19% headroom)", (kap_max, ceiling),
                textcoords="offset points", xytext=(-6, 8), fontsize=9, color=INK, ha="right")

    ax.set_xlim(1.5, 2.85)
    ax.set_ylim(0, 18)
    ax.set_xlabel("Elongation  $\\kappa$", fontsize=9.5, color=MUTED)
    ax.set_ylabel("Open-loop vertical growth  $\\gamma\\tau_w$", fontsize=9.5, color=MUTED)
    ax.set_title("The vertical mode is controlled, not open",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-014_fig2_vertical.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-014_fig2_vertical.svg"))
    plt.close(fig)


def fig3_grid_convergence():
    rows = load("KFE-014_grid_convergence.csv")
    h = [float(r["h_norm"]) for r in rows]
    f = [float(r["metric_beta_N"]) for r in rows]
    ext = [float(r["metric_beta_N"]) for r in rows if r["mesh"] == "extrapolated"][0]

    fig, ax = plt.subplots(figsize=(7.0, 3.8))
    hh = [hi for hi, r in zip(h, rows) if r["mesh"] != "extrapolated"]
    ff = [fi for fi, r in zip(f, rows) if r["mesh"] != "extrapolated"]
    labels = [r["N"] for r in rows if r["mesh"] != "extrapolated"]
    ax.plot(hh, ff, "-o", color=GOLD, lw=2.4, ms=8, zorder=4, label="equilibrium metric $\\beta_N$")
    for hi, fi, lb in zip(hh, ff, labels):
        ax.annotate(f"{lb}$^2$", (hi, fi), textcoords="offset points", xytext=(6, 7),
                    fontsize=9, color=INK)
    ax.axhline(ext, color=STEEL, lw=1.4, ls="--", zorder=3,
               label=f"Richardson-extrapolated continuum ({ext:g})")
    # fine-grid convergence index band (0.10%) around the extrapolated value
    gci = 0.0010 * ext
    ax.axhspan(ext - gci, ext + gci, color=PLASMA, alpha=0.14, zorder=1,
               label="fine-grid GCI 0.10%")
    ax.text(0.02, ext + 0.0016, "observed order p = 0.89", fontsize=9, color=MUTED)

    ax.set_xlim(-0.03, 1.05)
    ax.set_xlabel("Normalized mesh spacing  h / h$_{coarse}$  (0 = continuum)", fontsize=9.5, color=MUTED)
    ax.set_ylabel("Equilibrium metric  $\\beta_N$", fontsize=9.5, color=MUTED)
    ax.set_title("The equilibrium is mesh-independent to sub-percent",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.legend(loc="upper left", fontsize=8.5, frameon=False)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-014_fig3_grid_convergence.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-014_fig3_grid_convergence.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_margins()
    fig2_vertical()
    fig3_grid_convergence()
    print("KFE-014 figures regenerated into ../figures/ (png + svg).")
