#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-017 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-017_fig1_orbit_scales.{png,svg}      from  KFE-017_orbit_scales.csv
  Figure 2  KFE-017_fig2_confined_methods.{png,svg}  from  KFE-017_methods.csv
  Figure 3  KFE-017_fig3_loss_vs_ripple.{png,svg}    from  KFE-017_ripple.csv

Brand palette only: Kronos navy, gold, plasma-pink accent. No gradients / glows / teal.
Only dependency: matplotlib.

Run:  python3 KFE-017_make_figures.py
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
GREY = "#9aa6b6"


def load(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def fig1_orbit_scales():
    # Fast-alpha orbit-width hierarchy against the minor radius.
    rows = load("KFE-017_orbit_scales.csv")
    order = ["rho_L", "Delta_b", "w_p", "a"]
    labels = {
        "rho_L": "Larmor radius  $\\rho_L$",
        "Delta_b": "banana width  $\\Delta_b$",
        "w_p": "potato width  $w_p$",
        "a": "minor radius  $a$",
    }
    colors = {"rho_L": STEEL, "Delta_b": PLASMA, "w_p": GOLD, "a": NAVY}
    by = {r["symbol"]: r for r in rows}

    fig, ax = plt.subplots(figsize=(7.4, 3.3))
    ypos = list(range(len(order)))[::-1]
    for y, sym in zip(ypos, order):
        v = float(by[sym]["value_cm"])
        frac = by[sym]["normalized_to_a"]
        ax.barh(y, v, height=0.52, color=colors[sym], zorder=3)
        tag = f"{v:.2f} cm" if sym == "rho_L" else f"{v:.1f} cm"
        extra = "" if sym == "a" else f"   ({frac}a)"
        ax.text(v + 0.8, y, tag + extra, va="center", ha="left", fontsize=9.5, color=INK)
    ax.axvline(48.0, color=NAVY, lw=1.2, ls="--", zorder=2)
    ax.set_yticks(ypos)
    ax.set_yticklabels([labels[s] for s in order], fontsize=10, color=INK)
    ax.set_xlim(0, 58)
    ax.set_xlabel("Radial excursion (cm)", fontsize=9.5, color=MUTED)
    ax.set_title("Fast-alpha orbit-width hierarchy (3.5 MeV, $B_0$ 8.0 T)",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.grid(axis="x", color="#e8edf4", zorder=0)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-017_fig1_orbit_scales.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-017_fig1_orbit_scales.svg"))
    plt.close(fig)


def fig2_confined_methods():
    # Alpha loss fraction across methods, log axis (the arbitration).
    rows = load("KFE-017_methods.csv")
    disp = {
        "analytic shell (refuted)": ("analytic shell (refuted)", GREY),
        "ASCOT5 prompt (A)": ("ASCOT5 prompt (A)", PLASMA),
        "ASCOT5 collisional (B)": ("ASCOT5 collisional (B)", STEEL),
        "GPU follower (ripple)": ("GPU follower (ripple)", GOLD),
    }
    bars = [r for r in rows if r["method"] in disp]
    fig, ax = plt.subplots(figsize=(7.4, 3.5))
    ypos = list(range(len(bars)))[::-1]
    for y, r in zip(ypos, bars):
        lab, col = disp[r["method"]]
        v = float(r["loss_pct"])
        ax.barh(y, v, height=0.55, color=col, zorder=3)
        ax.text(v * 1.18, y, f"{v:g}%", va="center", ha="left", fontsize=9.5, color=INK)
    ax.axvline(1.0, color=NAVY, lw=1.3, ls="--", zorder=4)
    ax.text(1.15, 0.5, "1% upper bound\n(0 of 300 calibration)", color=NAVY,
            fontsize=8.5, ha="left", va="center")
    ax.set_xscale("log")
    ax.set_xlim(0.008, 8)
    ax.set_ylim(-0.6, 3.6)
    ax.set_yticks(ypos)
    ax.set_yticklabels([disp[r["method"]][0] for r in bars], fontsize=10, color=INK)
    ax.set_xlabel("Alpha loss fraction (%, log scale)", fontsize=9.5, color=MUTED)
    ax.set_title("The arbitration: full orbits refute the shell estimate",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.grid(axis="x", color="#e8edf4", which="both", zorder=0)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-017_fig2_confined_methods.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-017_fig2_confined_methods.svg"))
    plt.close(fig)


def fig3_loss_vs_ripple():
    rows = load("KFE-017_ripple.csv")
    rip = [float(r["ripple_pct"]) for r in rows]
    loss = [float(r["loss_pct"]) for r in rows]
    peak = [float(r["peak_wall_load_kwm"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.0, 3.8))
    ax.plot(rip, loss, "-o", color=PLASMA, lw=2.6, ms=8, zorder=4, label="alpha loss fraction")
    off = {0.0: (6, 9), 1.0: (2, -15), 1.5: (8, 9)}
    for x, y in zip(rip, loss):
        ax.annotate(f"{y:g}%", (x, y), textcoords="offset points", xytext=off.get(x, (6, 9)),
                    fontsize=9, color=INK)
    ax.set_xlim(-0.1, 1.7)
    ax.set_ylim(0, 0.05)
    ax.set_xlabel("Toroidal-field ripple amplitude  $\\delta_{rip}$ (%)", fontsize=9.5, color=MUTED)
    ax.set_ylabel("Alpha loss fraction (%)", fontsize=9.5, color=PLASMA)
    ax.tick_params(axis="y", colors=PLASMA)
    ax.axhline(1.0, color=GREY, lw=1.0, ls=":", zorder=1)  # far above frame; reference only

    ax2 = ax.twinx()
    ax2.plot(rip, peak, "--s", color=STEEL, lw=2.0, ms=7, zorder=3, label="peak wall load")
    ax2.set_ylim(0, 3)
    ax2.set_ylabel("Peak first-wall load (kW/m$^2$)", fontsize=9.5, color=STEEL)
    ax2.tick_params(axis="y", colors=STEEL)
    ax2.text(1.45, 0.72, "peaking factor ~1.4", color=STEEL, fontsize=8.5, ha="right", va="top")

    ax.set_title("Ripple keeps the loss sub-percent", fontsize=11, color=INK,
                 fontweight="bold", loc="left", pad=10)
    for s in ("top",):
        ax.spines[s].set_visible(False)
        ax2.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(axis="x", colors=MUTED)
    ax.grid(axis="y", color="#e8edf4", zorder=0)
    lines, labels = ax.get_legend_handles_labels()
    l2, lab2 = ax2.get_legend_handles_labels()
    ax.legend(lines + l2, labels + lab2, loc="upper center", fontsize=8.5, frameon=False, ncol=2)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-017_fig3_loss_vs_ripple.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-017_fig3_loss_vs_ripple.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_orbit_scales()
    fig2_confined_methods()
    fig3_loss_vs_ripple()
    print("KFE-017 figures regenerated into ../figures/ (png + svg).")
