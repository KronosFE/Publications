#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-043 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-043_fig1_r2s_workflow.{png,svg}  schematic of the R2S pipeline
  Figure 2  KFE-043_fig2_decay_heat.{png,svg}    from  KFE-043_activation.csv
  Figure 3  KFE-043_fig3_wdr.{png,svg}           from  KFE-043_wdr.csv

Brand palette only: Kronos navy, gold, plasma-pink accent. No gradients / glows / teal.
Only dependency: matplotlib.

Run:  python3 KFE-043_make_figures.py
"""
import csv, os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.normpath(os.path.join(HERE, "..", "data"))
FIG = os.path.normpath(os.path.join(HERE, "..", "figures"))

NAVY = "#12233f"
STEEL = "#1e3a6a"
GOLD = "#b8882e"
PLASMA = "#F24FAA"
PINKDK = "#9b2f6e"
INK = "#1b2431"
MUTED = "#5a6472"
PANEL = "#eef2f8"
HOTPANEL = "#fdeef7"


def load(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def fig1_r2s_workflow():
    fig, ax = plt.subplots(figsize=(7.8, 3.2))
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 40)
    ax.axis("off")
    stages = [
        ("STEP 1\nCAD to DAGMC\nto OpenMC", PANEL, INK),
        ("ALARA activation\nper zone,\nper cooling time", PANEL, INK),
        ("decay-photon\nsource q(E, t)", PANEL, INK),
        ("STEP 2\nphoton transport\nto dose field", HOTPANEL, PINKDK),
    ]
    xs = [3, 27, 51, 75]
    w, h, y = 22, 16, 20
    for (label, face, txt), x in zip(stages, xs):
        box = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.4,rounding_size=1.2",
                             linewidth=1.1, edgecolor="#c9d2e0" if face == PANEL else PLASMA,
                             facecolor=face, zorder=2)
        ax.add_patch(box)
        ax.text(x + w / 2, y + h / 2, label, ha="center", va="center",
                fontsize=8.6, color=txt, fontweight="bold", zorder=3)
    for x in xs[:-1]:
        ax.add_patch(FancyArrowPatch((x + w, y + h / 2), (x + w + 2.0, y + h / 2),
                     arrowstyle="-|>", mutation_scale=12, color=MUTED, lw=1.2, zorder=2))
    # downstream outputs from the ALARA inventory
    for cx, label in ((27 + w / 2 - 10, "decay heat\n56.0 to 1.22 W/kg"),
                      (27 + w / 2 + 10, "waste class\nWDR at or below 2.6e-3")):
        box = FancyBboxPatch((cx - 9, 2), 18, 9, boxstyle="round,pad=0.3,rounding_size=1.0",
                             linewidth=1.0, edgecolor="#c9d2e0", facecolor="#ffffff", zorder=2)
        ax.add_patch(box)
        ax.text(cx, 6.5, label, ha="center", va="center", fontsize=7.6, color=INK, zorder=3)
        ax.add_patch(FancyArrowPatch((27 + w / 2, y), (cx, 11), arrowstyle="-|>",
                     mutation_scale=9, color=GOLD, lw=1.1, zorder=1))
    ax.text(50, 38, "The rigorous-two-step (R2S) shutdown-dose workflow",
            ha="center", fontsize=11.0, color=INK, fontweight="bold")
    ax.text(88, 6.5, "live surrogate\ngated to within 5%\nof reference",
            ha="center", va="center", fontsize=7.6, color=PINKDK, style="italic")
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-043_fig1_r2s_workflow.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-043_fig1_r2s_workflow.svg"))
    plt.close(fig)


def fig2_decay_heat():
    rows = load("KFE-043_activation.csv")
    order = ["shutdown", "1 year", "100 years"]
    xidx = {k: i for i, k in enumerate(order)}
    series = {}
    for r in rows:
        series.setdefault(r["zone"], {})[r["cooling_time"]] = float(r["decay_heat_W_per_kg"])

    fig, ax = plt.subplots(figsize=(7.4, 4.3))
    styles = {"first wall": (PLASMA, "-", "o"), "breeder zone": (STEEL, "--", "s")}
    for zone, (col, ls, mk) in styles.items():
        xs = [xidx[k] for k in order]
        ys = [series[zone][k] for k in order]
        ax.plot(xs, ys, ls=ls, color=col, lw=2.0, marker=mk, ms=6, zorder=3, label=zone)
        for x, y in zip(xs, ys):
            ax.annotate(f"{y:g}", (x, y), textcoords="offset points", xytext=(0, 9),
                        ha="center", fontsize=8.6, color=col, fontweight="bold")
    ax.set_yscale("log")
    ax.set_ylim(1e-9, 1e3)
    ax.set_xticks(list(xidx.values()))
    ax.set_xticklabels(order, fontsize=9)
    ax.set_ylabel("decay heat (W/kg)", fontsize=9.5, color=MUTED)
    ax.set_title("Post-shutdown decay heat: many orders over a century",
                 fontsize=11.3, color=INK, fontweight="bold", loc="left", pad=10)
    ax.grid(axis="y", color="#c9d2e0", ls=":", lw=0.8, zorder=0)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.legend(frameon=False, fontsize=9, loc="upper right")
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-043_fig2_decay_heat.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-043_fig2_decay_heat.svg"))
    plt.close(fig)


def fig3_wdr():
    rows = [r for r in load("KFE-043_wdr.csv") if r["kind"] == "zone"]
    bound = 1.0
    labels = [r["zone"] for r in rows]
    vals = [float(r["wdr_index"]) for r in rows]
    cols = [PLASMA if r["zone"] == "first wall" else STEEL for r in rows]

    fig, ax = plt.subplots(figsize=(7.4, 3.0))
    y = list(range(len(rows)))[::-1]
    ax.barh(y, vals, height=0.5, color=cols, zorder=3, left=1e-6)
    for yy, v, col in zip(y, vals, cols):
        ax.text(v * 1.4, yy, f"{v:g}", va="center", fontsize=9.5, color=col, fontweight="bold")
    ax.axvline(bound, color="#c0453f", lw=1.6, ls="--", zorder=4)
    ax.text(bound, len(rows) - 0.4, "Class-C boundary (index 1)",
            color="#c0453f", fontsize=8.6, ha="right", va="bottom")
    ax.set_xscale("log")
    ax.set_xlim(1e-6, 3e0)
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=9.5)
    ax.set_xlabel("Class-C waste-disposal-rating index (10 CFR 61.55)", fontsize=9.5, color=MUTED)
    ax.set_title("The waste verdict: far inside Class-C in every zone",
                 fontsize=11.3, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-043_fig3_wdr.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-043_fig3_wdr.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_r2s_workflow()
    fig2_decay_heat()
    fig3_wdr()
    print("KFE-043 figures regenerated into ../figures/ (png + svg).")
