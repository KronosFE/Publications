#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-037 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-037_fig1_dpa.{png,svg}       from  KFE-037_dpa.csv
  Figure 2  KFE-037_fig2_hedpa.{png,svg}     from  KFE-037_hedpa.csv
  Figure 3  KFE-037_fig3_ranking.{png,svg}   from  KFE-037_channels.csv

Brand palette only: Kronos navy, gold, plasma-pink accent. No gradients / glows / teal.
Only dependency: matplotlib.

Run:  python3 KFE-037_make_figures.py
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
WASH = "#f1ecf6"


def load(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def fig1_dpa():
    rows = load("KFE-037_dpa.csv")
    fpy = [float(r["fpy"]) for r in rows]
    bare = [float(r["bare_dpa"]) for r in rows]
    struct = [float(r["struct_dpa"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.4, 4.0))
    # replacement-class band 20-30 dpa
    ax.axhspan(20, 30, color=WASH, zorder=0)
    ax.text(3.95, 29.0, "replacement-class band (20-30 dpa)", ha="right", va="top",
            fontsize=8.2, color=MUTED)
    ax.plot(fpy, bare, "--", color=GOLD, lw=2.4, zorder=3, label="bare wall  18.85 dpa fpy$^{-1}$")
    ax.plot(fpy, struct, "-", color=STEEL, lw=2.8, zorder=4, label="structure  9.78 dpa fpy$^{-1}$ (design)")
    ax.plot(2.0, 19.56, "o", color=PLASMA, ms=9, zorder=5)
    ax.annotate("~20 dpa at ~2 fpy", (2.0, 19.56), textcoords="offset points",
                xytext=(8, -14), color="#9b2f6e", fontsize=9, fontweight="bold")
    ax.set_xlim(0, 4)
    ax.set_ylim(0, 40)
    ax.set_xlabel("full-power-years (fpy)", fontsize=9.5, color=MUTED)
    ax.set_ylabel("displacement damage  (dpa)", fontsize=9.5, color=MUTED)
    ax.set_title("First-wall displacement-damage accumulation",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.legend(loc="upper left", fontsize=8.6, frameon=False)
    ax.text(0.0, -0.22, "The structural rate reaches the replacement-class band in about two full-power-years; displacement embrittlement binds (gate BR-L2-A24).",
            fontsize=7.4, color=MUTED, transform=ax.get_xaxis_transform())
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-037_fig1_dpa.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-037_fig1_dpa.svg"))
    plt.close(fig)


def fig2_hedpa():
    rows = load("KFE-037_hedpa.csv")
    labels = [r["spectrum"] for r in rows]
    vals = [float(r["he_per_dpa_appm"]) for r in rows]
    cmap = [GREY, "#2f558f", GOLD]
    cols = [cmap[i] for i in range(len(vals))]

    fig, ax = plt.subplots(figsize=(7.4, 3.9))
    ypos = list(range(len(vals)))
    ax.barh(ypos, vals, height=0.6, color=cols, zorder=3)
    ax.set_xscale("log")
    ax.set_xlim(0.05, 100)
    ax.set_yticks(ypos)
    ax.set_yticklabels(labels, fontsize=8.8)
    for y, v in zip(ypos, vals):
        ax.text(v * 1.25, y, f"{v:g} appm dpa" + r"$^{-1}$", va="center", fontsize=9, color=INK)
    # 40x margin bracket between fast fission (0.3) and fusion (12)
    ax.annotate("", xy=(12, 1.5), xytext=(0.3, 1.5),
                arrowprops=dict(arrowstyle="<->", color="#9b2f6e", lw=1.1))
    ax.text(1.9, 1.72, "~40x fast fission", color="#9b2f6e", fontsize=9,
            fontweight="bold", ha="center")
    ax.set_xlabel("helium-to-displacement ratio  (appm dpa$^{-1}$, log scale)", fontsize=9.5, color=MUTED)
    ax.set_title("Helium-to-displacement ratio by neutron spectrum",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-037_fig2_hedpa.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-037_fig2_hedpa.svg"))
    plt.close(fig)


def fig3_ranking():
    rows = load("KFE-037_channels.csv")
    labels, vals, req = [], [], []
    for r in rows:
        labels.append(r["channel"])
        f = r.get("fraction_of_limit", "").strip()
        if f:
            vals.append(float(f)); req.append(False)
        else:
            vals.append(1.0); req.append(True)  # permeation: a requirement, drawn faded to the limit
    cmap = [STEEL, GREY, GREY, GOLD]
    cols = [cmap[i] for i in range(len(vals))]

    fig, ax = plt.subplots(figsize=(7.4, 3.9))
    ypos = list(range(len(vals)))[::-1]
    for y, v, c, rq in zip(ypos, vals, cols, req):
        ax.barh(y, v, height=0.58, color=c, zorder=3, alpha=0.45 if rq else 1.0)
    ax.axvline(1.0, color=PLASMA, lw=1.8, ls="--", zorder=4)
    ax.text(1.0, len(vals) - 0.2, "admissible-limit line = 1", color="#9b2f6e",
            fontsize=8.6, ha="right", va="bottom", fontweight="bold")
    ax.set_xlim(0, 1.15)
    ax.set_yticks(ypos)
    ax.set_yticklabels([l for l in labels], fontsize=8.6)
    notes = ["binds", "< 0.03 of limit", "small fraction of thickness", "boundary condition, not a clock"]
    for y, v, n, rq in zip(ypos, vals, notes, req):
        ax.text((v if not rq else 1.0) + 0.02, y, n, va="center", fontsize=8.4,
                color="#9b2f6e" if (v >= 1.0 and not rq) else MUTED)
    ax.set_xlabel("fraction of the admissible limit reached at ~2 fpy", fontsize=9.5, color=MUTED)
    ax.set_title("The binding life-limiter",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.text(0.0, -0.24, "Displacement embrittlement binds; swelling, erosion and permeation are quantified and subdominant (gates BR-L2-A24 to A27).",
            fontsize=7.4, color=MUTED, transform=ax.get_xaxis_transform())
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-037_fig3_ranking.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-037_fig3_ranking.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_dpa()
    fig2_hedpa()
    fig3_ranking()
    print("KFE-037 figures regenerated into ../figures/ (png + svg).")
