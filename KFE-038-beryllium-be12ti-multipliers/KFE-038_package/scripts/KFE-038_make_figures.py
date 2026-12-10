#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-038 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-038_fig1_ranking.{png,svg}      from  KFE-038_ranking.csv
  Figure 2  KFE-038_fig2_ladder.{png,svg}       from  KFE-038_ladder.csv
  Figure 3  KFE-038_fig3_activation.{png,svg}   from  KFE-038_activation.csv

Brand palette only: Kronos navy, gold, plasma-pink accent. No gradients / glows / teal.
Only dependency: matplotlib.

Run:  python3 KFE-038_make_figures.py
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


def fig1_ranking():
    rows = load("KFE-038_ranking.csv")
    labels = [r["multiplier"] for r in rows]
    vals = [float(r["net_tbr"]) for r in rows]
    errs = [float(r["err"]) for r in rows]
    closes = [r["closes"] == "yes" for r in rows]
    # beryllium (best) = plasma accent; the other closer = steel; the three failers = gold-warn
    colors = []
    for i, (v, c) in enumerate(zip(vals, closes)):
        colors.append(PLASMA if (c and i == 0) else (STEEL if c else GOLD))

    fig, ax = plt.subplots(figsize=(7.4, 3.9))
    x = list(range(len(vals)))
    ax.bar(x, vals, width=0.62, color=colors, yerr=errs, capsize=3,
           error_kw={"ecolor": MUTED, "elinewidth": 1}, zorder=3)
    for xi, v in zip(x, vals):
        ax.text(xi, v + 0.012, f"{v:.3f}", ha="center", va="bottom",
                fontsize=9.5, color=INK, fontweight="bold")
    # break-even and self-sufficiency gate
    ax.axhline(1.0, color=LINE, lw=1.2, ls="--", zorder=2)
    ax.text(len(vals) - 0.5, 1.004, "break-even (unity)", ha="right", va="bottom",
            fontsize=8.2, color=MUTED)
    ax.axhline(1.05, color=PLASMA, lw=1.3, ls=(0, (4, 3)), zorder=2)
    ax.text(0.0, 1.055, "self-sufficiency gate 1.05", ha="left", va="bottom",
            fontsize=8.4, color=PLASMA_INK)

    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=8.8)
    ax.set_ylim(0.70, 1.13)
    ax.set_ylabel("net tritium breeding ratio", fontsize=9.5, color=MUTED)
    ax.set_title("Beryllium is the best multiplier (net TBR by material, FENDL-3.2)",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    ax.text(0, -0.26, "Only the breeder-zone multiplier material is changed between cases (BR-L2-A7).",
            fontsize=7.4, color=MUTED, transform=ax.get_xaxis_transform())
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-038_fig1_ranking.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-038_fig1_ranking.svg"))
    plt.close(fig)


def fig2_ladder():
    rows = load("KFE-038_ladder.csv")
    recipes = [r for r in rows if r["kind"] == "recipe"]
    bands = {r["step"]: float(r["tbr"]) for r in rows if r["kind"] == "band"}
    labels = [r["step"] for r in recipes]
    vals = [float(r["tbr"]) for r in recipes]
    # as-drawn (consumer) = gold-warn; intermediate levers = steel; canonical anchor = plasma accent
    colors = [GOLD, STEEL, STEEL, PLASMA]

    gate = bands.get("self-sufficiency gate", 1.05)
    ceiling = bands.get("design ceiling", 1.42)

    fig, ax = plt.subplots(figsize=(7.4, 4.0))
    x = list(range(len(vals)))
    ax.bar(x, vals, width=0.6, color=colors[:len(vals)], zorder=3)
    for xi, v in zip(x, vals):
        ax.text(xi, v + 0.015, f"{v:.3f}".rstrip("0").rstrip("."), ha="center", va="bottom",
                fontsize=9.5, color=INK, fontweight="bold")
    # self-sufficiency gate line + design ceiling line
    ax.axhline(gate, color=PLASMA, lw=1.4, ls="--", zorder=2)
    ax.text(0.0, gate + 0.01, f"self-sufficiency gate {gate:g}", ha="left", va="bottom",
            fontsize=8.4, color=PLASMA_INK)
    ax.axhline(ceiling, color=MUTED, lw=1.3, ls=(0, (4, 3)), zorder=2)
    ax.text(len(vals) - 0.5, ceiling + 0.008, f"design ceiling {ceiling:g} (1.475 optimum refused)",
            ha="right", va="bottom", fontsize=8.0, color=MUTED)
    ax.axhline(1.0, color=LINE, lw=1.0, ls=":", zorder=1)

    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=8.3, rotation=10, ha="right")
    ax.set_ylim(0.0, 1.55)
    ax.set_ylabel("net tritium breeding ratio", fontsize=9.5, color=MUTED)
    ax.set_title("The beryllium multiplier lifts the breeding ladder (BR-L2-A7u)",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    ax.text(0, -0.36, "From an as-drawn 0.742 deficit to the canonical 1.189, above the 1.05 gate and below the 1.42 ceiling.",
            fontsize=7.4, color=MUTED, transform=ax.get_xaxis_transform())
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-038_fig2_ladder.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-038_fig2_ladder.svg"))
    plt.close(fig)


def fig3_activation():
    rows = load("KFE-038_activation.csv")
    # log-x floor so the shutdown point (t=0) is visible before the 1 s point
    T0 = 0.1

    def tx(r):
        t = float(r["t_seconds"])
        return T0 if t <= 0 else t

    act = [(tx(r), float(r["specific_activity_Bq_kg"]), r["cooling_time"])
           for r in rows if r["specific_activity_Bq_kg"]]
    heat = [(tx(r), float(r["decay_heat_W_kg"]), r["cooling_time"])
            for r in rows if r["decay_heat_W_kg"]]

    fig, ax = plt.subplots(figsize=(7.3, 4.0))
    ax.set_xscale("log")
    ax.set_yscale("log")
    # specific activity (primary, navy/steel) with the prompt step marked in plasma
    axs = [a[0] for a in act]
    ays = [a[1] for a in act]
    ax.plot(axs, ays, "-o", color=STEEL, lw=2.4, ms=6, zorder=4, label="specific activity (Bq/kg)")
    # emphasise the prompt 39% collapse between shutdown and 1 s
    ax.plot(axs[:2], ays[:2], "-", color=PLASMA, lw=3.0, zorder=5)
    ax.annotate("39% shed in the first second\n(prompt 8Be / 6He decay)",
                xy=(1, 1.12e14), xytext=(6, 2.0e12), fontsize=8.0, color=PLASMA_INK,
                arrowprops=dict(arrowstyle="->", color=PLASMA_INK, lw=1.1))
    for t, v, lab in act:
        ax.text(t, v * 1.5, lab, fontsize=7.6, color=MUTED, ha="center")

    ax.set_ylim(1e11, 5e14)
    ax.set_xlim(0.05, 6e9)
    ax.set_xticks([0.1, 1, 86400, 3.156e7, 3.156e9])
    ax.set_xticklabels(["shutdown", "1 s", "1 d", "1 y", "100 y"], fontsize=8.4)
    ax.set_ylabel("breeder-zone specific activity (Bq/kg)", fontsize=9.3, color=MUTED)
    ax.set_xlabel("cooling time", fontsize=9.5, color=MUTED)
    ax.set_title("Activation is prompt-decay dominated and stays below Class C (BR-L2-A7)",
                 fontsize=10.6, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)

    # decay heat on a twin axis (gold)
    ax2 = ax.twinx()
    ax2.set_yscale("log")
    hxs = [h[0] for h in heat]
    hys = [h[1] for h in heat]
    ax2.plot(hxs, hys, "--s", color=GOLD, lw=1.8, ms=5, zorder=3, label="decay heat (W/kg)")
    ax2.set_ylim(1e-4, 1e2)
    ax2.set_ylabel("decay heat (W/kg)", fontsize=9.3, color=GOLD)
    ax2.tick_params(axis="y", colors=GOLD)
    ax2.spines["top"].set_visible(False)

    l1, lab1 = ax.get_legend_handles_labels()
    l2, lab2 = ax2.get_legend_handles_labels()
    ax.legend(l1 + l2, lab1 + lab2, loc="upper right", fontsize=8.0, frameon=False)

    ax.text(0.0, -0.24, "Largest Class-C index is the ceramic breeder at 9.4e-3, two orders below the boundary; no greater-than-Class-C waste.",
            fontsize=7.4, color=MUTED, transform=ax.transAxes)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-038_fig3_activation.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-038_fig3_activation.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_ranking()
    fig2_ladder()
    fig3_activation()
    print("KFE-038 figures regenerated into ../figures/ (png + svg).")
