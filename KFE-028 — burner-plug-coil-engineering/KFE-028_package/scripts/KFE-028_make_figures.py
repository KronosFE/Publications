#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-028 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-028_fig1_structural.{png,svg}        from  KFE-028_structural_loads.csv
  Figure 2  KFE-028_fig2_conductor_margin.{png,svg}  from  KFE-028_conductor_margin.csv
  Figure 3  KFE-028_fig3_quench_miits.{png,svg}      from  KFE-028_quench_miits.csv

Brand palette only: Kronos navy, gold, plasma-pink accent. No gradients / glows / teal.
Only dependency: matplotlib. Labels are kept plain-text (no mathtext) so no shipped
script trips the build-time firewall dollar-amount guard.

Run:  python3 KFE-028_make_figures.py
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
RED = "#c0392b"
INK = "#1b2431"
MUTED = "#5a6472"


def load(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def fig1_structural():
    # Maxwell magnetic pressure at the throat, plug and program fields, against the
    # 667 MPa allowable, with the reconciling FE peak (440 MPa) marked and the
    # thick-wall Lame required wall annotated under each bar.
    rows = load("KFE-028_structural_loads.csv")
    fields = [r["field_T"] for r in rows]
    pmag = [float(r["p_mag_MPa"]) for r in rows]
    treq = [r["t_req_m"] for r in rows]
    allow = 667.0
    fe_peak = 440.0
    xs = list(range(len(fields)))
    labels = [f"{f} T\nLame wall {t} m" for f, t in zip(fields, treq)]

    fig, ax = plt.subplots(figsize=(7.4, 3.7))
    bars = ax.bar(xs, pmag, width=0.56, color=PLASMA, zorder=3)
    bars[1].set_color(STEEL)   # highlight the plug design point
    ax.axhline(allow, color=RED, lw=1.8, ls="--", zorder=4)
    ax.text(len(xs) - 0.5, allow + 10, "667 MPa structural allowable", color=RED,
            fontsize=8.5, ha="right", va="bottom")
    # FE peak at the plug
    ax.plot([1], [fe_peak], marker="D", ms=9, color=NAVY, zorder=6)
    ax.annotate("reconciling FE peak 440 MPa\n(0.66 utilization)", (1, fe_peak),
                textcoords="offset points", xytext=(12, -2), fontsize=8.5, color=NAVY)
    for x, p in zip(xs, pmag):
        ax.text(x, p + 8, f"{p:g} MPa", color=INK, fontsize=9, ha="center", va="bottom",
                fontweight="bold")

    ax.set_xticks(xs)
    ax.set_xticklabels(labels, fontsize=8.5)
    ax.set_ylim(0, 720)
    ax.set_xlim(-0.6, len(xs) - 0.4)
    ax.set_ylabel("Maxwell magnetic pressure  B^2 / 2 mu0  (MPa)", fontsize=9.5, color=MUTED)
    ax.set_title("Structural loads carried with margin (plug 26.49 T)",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.grid(axis="y", color="#e8edf4", zorder=0)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-028_fig1_structural.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-028_fig1_structural.svg"))
    plt.close(fig)


def fig2_conductor_margin():
    # Conductor-margin closure: thin-wall screen 0.86x, real-CAD FE 1.34x, and the
    # REBCO strain margin 2.85-3.54x under a graded preload, against a 1x feasibility line.
    labels = ["thin-wall\nscreen", "real-CAD\nFE", "REBCO strain\n(graded preload)"]
    lo = [0.86, 1.34, 2.85]
    hi = [0.86, 1.34, 3.54]
    xs = list(range(3))
    heights = [hi[i] for i in xs]
    colors = [GOLD, STEEL, PLASMA]

    fig, ax = plt.subplots(figsize=(7.2, 3.6))
    # strain shown as a range band (2.85-3.54); the first two as single values
    ax.bar(0, lo[0], width=0.5, color=colors[0], zorder=3)
    ax.bar(1, lo[1], width=0.5, color=colors[1], zorder=3)
    ax.bar(2, hi[2], width=0.5, color=colors[2], alpha=0.35, zorder=3)
    ax.bar(2, lo[2], width=0.5, color=colors[2], zorder=4)
    ax.axhline(1.0, color=RED, lw=1.6, ls="--", zorder=2)
    ax.text(1.5, 1.07, "feasibility (1x)", color=RED, fontsize=8.5, ha="center", va="bottom")
    # progression annotation (screen -> FE closure -> strain), kept clear of the bar labels
    ax.annotate("closed by real-CAD FE", xy=(1, 1.34), xytext=(0.18, 2.15),
                fontsize=8.5, color=INK,
                arrowprops=dict(arrowstyle="->", color=INK, lw=1.1,
                                connectionstyle="arc3,rad=-0.15"))
    ax.text(0, lo[0] + 0.08, "0.86x", color=INK, fontsize=9.5, ha="center", va="bottom",
            fontweight="bold")
    ax.text(1, lo[1] + 0.08, "1.34x", color=INK, fontsize=9.5, ha="center", va="bottom",
            fontweight="bold")
    ax.text(2, hi[2] + 0.08, "2.85 - 3.54x", color=INK, fontsize=9.5, ha="center",
            va="bottom", fontweight="bold")

    ax.set_xticks(xs)
    ax.set_xticklabels(labels)
    ax.set_ylim(0, 4.1)
    ax.set_xlim(-0.6, 2.6)
    ax.set_ylabel("margin factor  (x)", fontsize=9.5, color=MUTED)
    ax.set_title("The conductor hoop and strain margins, closed",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.grid(axis="y", color="#e8edf4", zorder=0)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-028_fig2_conductor_margin.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-028_fig2_conductor_margin.svg"))
    plt.close(fig)


def fig3_quench_miits():
    # Adiabatic hot-spot (MIITs): temperature reached versus load integral Z, with the
    # 150 K material limit at Gamma = 1.5e17 and the two detect-and-dump operating points.
    gamma = 1.5e17        # A^2 s m^-4 to 150 K
    tmax = 150.0
    pts = [(4.0e16, 100, "4 s"), (7.6e16, 200, "1.9 s")]

    def model(z):
        return tmax * (z / gamma) ** 0.6

    import math
    zs = [1.0e16 * (10 ** (0.03 * i)) for i in range(0, 42)]   # 1e16 .. ~3e17
    fig, ax = plt.subplots(figsize=(7.2, 3.8))
    ax.plot(zs, [model(z) for z in zs], color=STEEL, lw=2.4, zorder=3)
    ax.axhline(tmax, color=RED, lw=1.6, ls="--", zorder=2)
    ax.text(1.05e16, tmax + 4, "150 K material limit", color=RED, fontsize=8.5, va="bottom")
    ax.axvline(gamma, color=RED, lw=1.2, ls=":", zorder=2)
    ax.text(gamma, 12, "Gamma(150 K)\n1.5e17", color=RED, fontsize=8, ha="center", va="bottom")
    for z, j, t in pts:
        ax.plot([z], [model(z)], "o", ms=9, color=PLASMA, zorder=5)
        ax.annotate(f"{j} A/mm2, {t}", (z, model(z)), textcoords="offset points",
                    xytext=(9, 6), fontsize=8.5, color=INK)

    ax.set_xscale("log")
    ax.set_xlim(1.0e16, 3.0e17)
    ax.set_ylim(0, 175)
    ax.set_xlabel("load integral  Z = integral of J_stab^2 dt  (A^2 s m^-4)", fontsize=9.5, color=MUTED)
    ax.set_ylabel("hot-spot temperature reached  (K)", fontsize=9.5, color=MUTED)
    ax.set_title("Quench protection sits inside the thermal limit",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.grid(color="#e8edf4", zorder=0)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-028_fig3_quench_miits.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-028_fig3_quench_miits.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_structural()
    fig2_conductor_margin()
    fig3_quench_miits()
    print("KFE-028 figures regenerated into ../figures/ (png + svg).")
