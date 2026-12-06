#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-034 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-034_fig1_spread.{png,svg}    from  KFE-034_channels.csv
  Figure 2  KFE-034_fig2_plane.{png,svg}     from  KFE-034_plane.csv   (schematic sensitivities)
  Figure 3  KFE-034_fig3_bands.{png,svg}     from  KFE-034_bands.csv

Brand palette only: Kronos navy, gold, plasma-pink accent. No gradients / glows / teal.
Only dependency: matplotlib.

Run:  python3 KFE-034_make_figures.py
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


def fig1_spread():
    rows = load("KFE-034_channels.csv")
    labels = [r["channel"] for r in rows]
    devs = [abs(float(r["deviation_pct"])) for r in rows]
    cls = [r["class"] for r in rows]
    color = {"load-bearing": PLASMA, "structural": STEEL, "trace": MUTED}
    colors = [color.get(c, GOLD) for c in cls]

    fig, ax = plt.subplots(figsize=(7.4, 3.9))
    ypos = list(range(len(devs)))[::-1]
    ax.barh(ypos, devs, height=0.62, color=colors, zorder=3)
    ax.set_xlim(0, 80)
    ax.set_yticks(ypos)
    ax.set_yticklabels(labels, fontsize=9)
    for y, v, c in zip(ypos, devs, cls):
        tag = "  load-bearing" if c == "load-bearing" else ("  structural" if c == "structural" else "  trace (~1 mb)")
        ax.text(v + 1.2, y, f"{v:g}%{tag}", va="center", fontsize=9, color=INK,
                fontweight="bold" if c == "load-bearing" else "normal")
    # light-channel band 55-66
    ax.axvspan(55, 66, color=PLASMA, alpha=0.08, zorder=1)
    ax.axvline(15.5, color="#9aa6b6", lw=1.2, ls="--", zorder=2)
    ax.text(15.5, ypos[0] + 0.5, "structural ~15%", color="#6b7686", fontsize=8.5, ha="center")

    ax.set_xlabel("absolute TALYS-vs-ENDF/B-VIII.0 model-form deviation at 14.06 MeV  (%)",
                  fontsize=9.3, color=MUTED)
    ax.set_title("Channel-resolved model-form spread (gate BR-L2-A28)",
                 fontsize=11.5, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-034_fig1_spread.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-034_fig1_spread.svg"))
    plt.close(fig)


def fig2_plane():
    rows = load("KFE-034_plane.csv")
    gcolor = {"standard": GOLD, "model-risk": PLASMA, "structural": STEEL}
    gmark = {"standard": "D", "model-risk": "*", "structural": "o"}

    fig, ax = plt.subplots(figsize=(7.2, 4.0))
    # iso-contribution hyperbolae |S|*spread = const
    import numpy as np
    xs = np.linspace(1.5, 80, 200)
    for const in (6, 18, 50):
        ax.plot(xs, const / xs, color="#c9d2e0", lw=1.0, ls=(0, (4, 3)), zorder=1)
    ax.text(72, 50 / 72 + 0.02, "iso-contribution |S|·Δ", color="#9aa6b6", fontsize=8, ha="right")

    place = {
        "standard":   dict(ha="left",   dx=2.5, dy=0.0,  va="center", bold=False),
        "model-risk": dict(ha="center", dx=0.0, dy=0.05, va="bottom", bold=True),
        "structural": dict(ha="left",   dx=2.5, dy=0.0,  va="center", bold=False),
    }
    for r in rows:
        g = r["group"]
        x = float(r["spread_pct"])
        y = float(r["sensitivity"])
        ms = 20 if g == "model-risk" else (11 if g == "standard" else 9)
        ax.plot([x], [y], gmark.get(g, "o"), ms=ms, color=gcolor.get(g, MUTED), zorder=5)
        p = place.get(g, place["model-risk"])
        ax.text(x + p["dx"], y + p["dy"], r["channel"], fontsize=8.6, color=INK,
                ha=p["ha"], va=p["va"], fontweight="bold" if p["bold"] else "normal")

    ax.set_xlim(0, 80)
    ax.set_ylim(0, 1.0)
    ax.set_xlabel("model-form spread  Δ  (%)", fontsize=9.5, color=MUTED)
    ax.set_ylabel("representative TBR sensitivity  |S|", fontsize=9.5, color=MUTED)
    ax.set_title("Where the error bar lives: the sensitivity × spread plane (schematic)",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    fig.tight_layout(rect=(0, 0.10, 1, 1))
    fig.text(0.5, 0.050, "Spreads are frozen gate values (BR-L2-A28). Li-6(n,t) sensitivity 0.86 is the standard anchor;",
             ha="center", fontsize=7.4, color=MUTED)
    fig.text(0.5, 0.020, "the other sensitivities are representative (schematic), consistent with published DEMO S/U.",
             ha="center", fontsize=7.4, color=MUTED)
    fig.savefig(os.path.join(FIG, "KFE-034_fig2_plane.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-034_fig2_plane.svg"))
    plt.close(fig)


def fig3_bands():
    rows = load("KFE-034_bands.csv")
    labels = [r["source"] for r in rows]
    vals = [float(r["spread_pct"]) for r in rows]
    kind = [r["kind"] for r in rows]
    kcolor = {"code-path": STEEL, "evaluated": GOLD, "model-form": PLASMA}
    colors = [kcolor.get(k, MUTED) for k in kind]

    fig, ax = plt.subplots(figsize=(7.2, 3.9))
    ypos = list(range(len(vals)))[::-1]
    ax.barh(ypos, vals, height=0.56, color=colors, zorder=3)
    ax.set_xscale("log")
    ax.set_xlim(0.1, 100)
    ax.set_yticks(ypos)
    ax.set_yticklabels(["code path\n(cross-library)", "evaluated\ncovariance", "model-form\n(no-evaluation)"], fontsize=9)
    tags = ["0.3%", "~3%", "55-66%"]
    for y, v, t in zip(ypos, vals, tags):
        ax.text(v * 1.2, y, t, va="center", fontsize=10, color=INK, fontweight="bold")
    # two-orders bracket between code path and model-form
    ax.annotate("", xy=(60, ypos[2]), xytext=(0.3, ypos[0]),
                arrowprops=dict(arrowstyle="<->", color="#9b2f6e", lw=1.2,
                                connectionstyle="arc3,rad=0.14"))
    ax.text(4.2, ypos[1] + 0.52, "two orders of magnitude separate the code path from the data",
            color="#9b2f6e", fontsize=8.6, fontweight="bold", ha="center")

    ax.set_xlabel("fractional tolerance on the TBR by source  (%, log scale)", fontsize=9.3, color=MUTED)
    ax.set_title("The band is a property of the data, not the code path (gate BR-L2-A28)",
                 fontsize=10.8, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-034_fig3_bands.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-034_fig3_bands.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_spread()
    fig2_plane()
    fig3_bands()
    print("KFE-034 figures regenerated into ../figures/ (png + svg).")
