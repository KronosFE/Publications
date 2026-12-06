#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-018 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-018_fig1_current_balance.{png,svg}   from  KFE-018_current_balance.csv
  Figure 2  KFE-018_fig2_bootstrap_profile.{png,svg} from  KFE-018_bootstrap_profile.csv
  Figure 3  KFE-018_fig3_power_vs_fbs.{png,svg}      from  KFE-018_power_sensitivity.csv

Brand palette only: Kronos navy, gold, plasma-pink accent. No gradients / glows / teal.
Only dependency: matplotlib.

Run:  python3 KFE-018_make_figures.py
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


def fig1_current_balance():
    # Stacked horizontal bar: bootstrap (1.50 MA) + driven (8.16 MA) = 9.66 MA.
    rows = {r["component"]: r for r in load("KFE-018_current_balance.csv")}
    bs = float(rows["bootstrap"]["current_MA"])
    cd = float(rows["driven"]["current_MA"])
    tot = float(rows["total"]["current_MA"])

    fig, ax = plt.subplots(figsize=(7.4, 2.6))
    ax.barh(0, bs, height=0.5, color=PLASMA, zorder=3)
    ax.barh(0, cd, left=bs, height=0.5, color=STEEL, zorder=3)
    ax.text(bs / 2, 0, "bootstrap\n1.50 MA", color="#fff", fontsize=9, ha="center", va="center",
            fontweight="bold")
    ax.text(bs + cd / 2, 0, "external drive  8.16 MA  (84.5%)", color="#fff", fontsize=10,
            ha="center", va="center", fontweight="bold")
    ax.annotate("", xy=(0, 0.45), xytext=(tot, 0.45),
                arrowprops=dict(arrowstyle="<->", color=MUTED, lw=1.0))
    ax.text(tot / 2, 0.52, "total plasma current  9.66 MA", color=INK, fontsize=9.5,
            ha="center", va="bottom")
    ax.text(bs, -0.42, "f_bs = 0.155", color=PLASMA, fontsize=8.5, ha="center", va="top",
            fontweight="bold")

    ax.set_xlim(0, 10.2)
    ax.set_ylim(-0.7, 0.8)
    ax.set_yticks([])
    ax.set_xlabel("Toroidal plasma current  (MA)", fontsize=9.5, color=MUTED)
    ax.set_title("Steady-state current balance: current-drive-dominated",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.grid(axis="x", color="#e8edf4", zorder=0)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-018_fig1_current_balance.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-018_fig1_current_balance.svg"))
    plt.close(fig)


def fig2_bootstrap_profile():
    rows = load("KFE-018_bootstrap_profile.csv")
    r = [float(x["r_over_a"]) for x in rows]
    jn = [float(x["j_neo_MA_m2"]) for x in rows]
    js = [float(x["j_sauter_MA_m2"]) for x in rows]
    ratio = [float(x["neo_over_sauter"]) for x in rows]

    fig, ax = plt.subplots(figsize=(7.0, 3.8))
    ax.plot(r, js, "-s", color=GOLD, lw=2.2, ms=8, zorder=3, label="Sauter closure")
    ax.plot(r, jn, "-o", color=STEEL, lw=2.4, ms=8, zorder=4, label="NEO drift-kinetic")
    for ri, ni, rt in zip(r, jn, ratio):
        ax.annotate(f"NEO/Sauter {rt:.3f}", (ri, ni), textcoords="offset points",
                    xytext=(6, -14), fontsize=8.5, color=PLASMA, fontweight="bold")
    ax.set_xlim(0.45, 0.78)
    ax.set_ylim(0, 0.8)
    ax.set_xlabel("Normalised radius  r / a", fontsize=9.5, color=MUTED)
    ax.set_ylabel("Bootstrap current density  j$_\\parallel$/B$_{unit}$  (MA m$^{-2}$)",
                  fontsize=9.5, color=MUTED)
    ax.set_title("First-principles bootstrap: NEO below Sauter in the banana regime",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.legend(loc="upper left", fontsize=9, frameon=False)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-018_fig2_bootstrap_profile.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-018_fig2_bootstrap_profile.svg"))
    plt.close(fig)


def fig3_power_vs_fbs():
    rows = load("KFE-018_power_sensitivity.csv")
    f = [float(x["f_bs"]) for x in rows]
    p = [float(x["P_CD_MW"]) for x in rows]

    fig, ax = plt.subplots(figsize=(7.0, 3.8))
    # the two plausible bootstrap-fraction bands
    ax.axvspan(0.075, 0.087, color="#9aa6b6", alpha=0.18, zorder=1)
    ax.axvspan(0.164, 0.282, color=PLASMA, alpha=0.12, zorder=1)
    ax.text(0.081, 134, "crude-NEO\nlow band", color="#6b7686", fontsize=8, ha="center", va="bottom")
    ax.text(0.223, 134, "peaked-pressure band", color=PLASMA, fontsize=8, ha="center", va="bottom")
    # monotone guide through the three stated anchors
    ax.plot(f, p, "-", color=STEEL, lw=2.4, zorder=3)
    ax.plot(f, p, "o", color=STEEL, ms=7, zorder=4)
    # frozen operating point highlighted
    ax.plot([0.155], [118.5], "o", ms=11, color=PLASMA, zorder=5)
    ax.annotate("frozen point\nf_bs 0.155, 118.5 MW", (0.155, 118.5),
                textcoords="offset points", xytext=(12, 6), fontsize=9, color=INK)
    ax.annotate("130 MW", (0.075, 130), textcoords="offset points", xytext=(6, 6),
                fontsize=8.5, color=MUTED)
    ax.annotate("101 MW", (0.282, 100.7), textcoords="offset points", xytext=(-6, -14),
                fontsize=8.5, color=MUTED, ha="right")
    # the -15%/+10% band around the frozen value (P_CD scales as 1 - f_bs)
    ax.axhspan(100.7, 130, color="#e8edf4", alpha=0.5, zorder=0)

    ax.set_xlim(0.04, 0.31)
    ax.set_ylim(95, 142)
    ax.set_xlabel("Bootstrap fraction  f$_{bs}$", fontsize=9.5, color=MUTED)
    ax.set_ylabel("Required non-inductive drive power  (MW)", fontsize=9.5, color=MUTED)
    ax.set_title("A bounded drive bill: \u221215% to +10% across the whole range",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-018_fig3_power_vs_fbs.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-018_fig3_power_vs_fbs.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_current_balance()
    fig2_bootstrap_profile()
    fig3_power_vs_fbs()
    print("KFE-018 figures regenerated into ../figures/ (png + svg).")
