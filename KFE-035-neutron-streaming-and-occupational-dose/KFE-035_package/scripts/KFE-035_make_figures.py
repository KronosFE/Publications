#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-035 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-035_fig1_tbr.{png,svg}          from  KFE-035_tbr.csv
  Figure 2  KFE-035_fig2_streaming.{png,svg}    from  KFE-035_streaming.csv
  Figure 3  KFE-035_fig3_activation.{png,svg}   from  KFE-035_activation.csv

Brand palette only: Kronos navy, gold, plasma-pink accent. No gradients / glows / teal.
Only dependency: matplotlib.

Run:  python3 KFE-035_make_figures.py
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


def fig1_tbr():
    rows = load("KFE-035_tbr.csv")
    results = [r for r in rows if r["kind"] in ("result", "arbiter")]
    floor = float([r for r in rows if r["label"] == "design floor"][0]["value"])
    selfsuff = float([r for r in rows if r["label"] == "self-sufficiency"][0]["value"])
    # order bottom-to-top as shown in the paper
    order = ["CAD-faithful DAGMC", "frozen recipe", "with ports double-null",
             "with ports single-null", "realistic arbiter"]
    results.sort(key=lambda r: order.index(r["label"]))
    labels = [r["label"] for r in results]
    vals = [float(r["value"]) for r in results]
    colors = []
    for r in results:
        if r["label"] == "with ports single-null":
            colors.append(PLASMA)
        elif r["label"] == "with ports double-null":
            colors.append(GOLD)
        else:
            colors.append(STEEL)

    fig, ax = plt.subplots(figsize=(7.4, 3.9))
    ypos = list(range(len(vals)))[::-1]
    alphas = [0.5 if l == "realistic arbiter" else 1.0 for l in labels]
    for y, v, c, a in zip(ypos, vals, colors, alphas):
        ax.barh(y, v - 0.95, left=0.95, height=0.6, color=c, alpha=a, zorder=3)
    ax.set_xlim(0.95, 1.25)
    ax.set_yticks(ypos)
    ax.set_yticklabels(labels, fontsize=9)
    for y, v in zip(ypos, vals):
        tag = f"{v:g}"
        if abs(v - 1.014) < 1e-9:
            tag = "1.014 +/- 0.004"
        if abs(v - 1.17) < 1e-9:
            tag = "~1.17"
        ax.text(v + 0.004, y, tag, va="center", fontsize=9.5, color=INK, fontweight="bold")
    ax.axvline(floor, color="#9aa6b6", lw=1.3, ls="--", zorder=2)
    ax.text(floor + 0.002, ypos[-1] + 0.55, f"{floor:g} floor", color="#6b7686", fontsize=8.5, rotation=90, va="bottom")
    ax.axvline(selfsuff, color="#9aa6b6", lw=1.1, ls=":", zorder=2)
    ax.text(selfsuff + 0.002, ypos[-1] + 0.55, f"{selfsuff:g} self-sufficiency", color="#6b7686", fontsize=8.5, rotation=90, va="bottom")

    ax.set_xlabel("net tritium breeding ratio", fontsize=9.5, color=MUTED)
    ax.set_title("Net tritium breeding ratio across geometric fidelity",
                 fontsize=11.5, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-035_fig1_tbr.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-035_fig1_tbr.svg"))
    plt.close(fig)


def fig2_streaming():
    rows = load("KFE-035_streaming.csv")
    r = [float(x["L_over_a"]) for x in rows]
    los = [float(x["T_LOS"]) for x in rows]
    straight = [float(x["T_straight"]) for x in rows]
    dogleg = [float(x["T_dogleg"]) for x in rows]

    fig, ax = plt.subplots(figsize=(7.2, 4.0))
    ax.plot(r, straight, "-", color=GOLD, lw=2.4, zorder=4, label="straight duct (with wall floor)")
    ax.plot(r, los, "--", color=STEEL, lw=2.0, zorder=3, label=r"line of sight  $a^2/L^2$")
    ax.plot(r, dogleg, "-", color=PLASMA, lw=2.6, zorder=4, label=r"dog-leg  $\alpha^2 a^2/L^2$")
    # tungsten-plug anchor marker on the widest straight duct (schematic placement)
    ax.plot([10], [straight[5] * 0.15], "*", ms=17, color=PLASMA, zorder=6)
    ax.text(10.6, straight[5] * 0.15, "W plug 0.15x (6.5x)", color="#9b2f6e", fontsize=9, fontweight="bold", va="center")
    ax.annotate("", xy=(10, dogleg[5]), xytext=(10, straight[5]),
                arrowprops=dict(arrowstyle="<->", color="#9b2f6e", lw=1.1))
    ax.text(11, straight[5] * 0.33, "> 2 decades", color="#9b2f6e", fontsize=8.5)

    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlim(1, 30)
    ax.set_ylim(1e-5, 1)
    ax.set_xlabel("duct aspect ratio  L/a", fontsize=9.5, color=MUTED)
    ax.set_ylabel("transmission  T", fontsize=9.5, color=MUTED)
    ax.set_title("Duct-streaming transmission versus aspect ratio",
                 fontsize=11.5, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.legend(loc="upper right", fontsize=8.5, frameon=False)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-035_fig2_streaming.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-035_fig2_streaming.svg"))
    plt.close(fig)


def fig3_activation():
    rows = load("KFE-035_activation.csv")
    fw = [(float(x["t_days"]), float(x["activity_Bqkg"])) for x in rows if x["zone"] == "first wall"]
    bz = [(float(x["t_days"]), float(x["activity_Bqkg"])) for x in rows if x["zone"] == "breeder zone"]
    fw.sort(); bz.sort()

    fig, ax = plt.subplots(figsize=(7.2, 4.0))
    ax.plot([p[0] for p in fw], [p[1] for p in fw], "-", color=STEEL, lw=2.4, marker="o", ms=4, zorder=4, label="first wall")
    ax.plot([p[0] for p in bz], [p[1] for p in bz], "--", color=GOLD, lw=2.2, marker="s", ms=4, zorder=4, label="breeder zone")
    # highlight the one-year first-wall point
    ax.plot([365], [7.13e13], "*", ms=16, color=PLASMA, zorder=6)
    ax.text(365, 7.13e13 * 2.0, "7.13e13 at 1 y", color="#9b2f6e", fontsize=8.5, ha="center")
    # Class-C banner
    ax.text(0.02, 0.07, "10 CFR 61 Class-C index <= 2.6e-3 in both zones at all times  (LLW, not GTCC)",
            transform=ax.transAxes, fontsize=8.6, color="#9b2f6e", fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.4", fc="#fdeef7", ec=PLASMA, lw=1.2))

    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlim(5e-4, 1e5)
    ax.set_ylim(1e6, 1e15)
    ax.set_xlabel("cooling time  (days; leftmost = shutdown)", fontsize=9.5, color=MUTED)
    ax.set_ylabel(r"specific activity  (Bq kg$^{-1}$)", fontsize=9.5, color=MUTED)
    ax.set_title("Specific activity versus cooling time",
                 fontsize=11.5, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.legend(loc="upper right", fontsize=8.5, frameon=False)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-035_fig3_activation.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-035_fig3_activation.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_tbr()
    fig2_streaming()
    fig3_activation()
    print("KFE-035 figures regenerated into ../figures/ (png + svg).")
