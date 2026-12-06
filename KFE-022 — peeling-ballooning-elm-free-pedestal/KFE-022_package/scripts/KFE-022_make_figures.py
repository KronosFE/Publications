#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-022 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-022_fig1_ballooning.{png,svg}   from  KFE-022_ballooning.csv
  Figure 2  KFE-022_fig2_heatloads.{png,svg}    from  KFE-022_heatloads.csv
  Figure 3  KFE-022_fig3_errorfield.{png,svg}   from  KFE-022_errorfield.csv

Brand palette only: Kronos navy, gold, plasma-pink accent. No gradients / glows / teal.
Only dependency: matplotlib.

Run:  python3 KFE-022_make_figures.py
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


def fig1_ballooning():
    rows = load("KFE-022_ballooning.csv")
    bnd = [(float(r["s"]), float(r["alpha"])) for r in rows if r["kind"] == "boundary"]
    bnd.sort()
    bs = [p[0] for p in bnd]
    ba = [p[1] for p in bnd]
    nt = [(float(r["s"]), float(r["alpha"])) for r in rows if r["kind"] == "nt_edge"][0]
    hm = [(float(r["s"]), float(r["alpha"])) for r in rows if r["kind"] == "hmode"][0]

    fig, ax = plt.subplots(figsize=(7.2, 3.9))
    # shaded first-stable region (below the boundary)
    ax.fill_between(bs, 0, ba, color=PLASMA, alpha=0.08, zorder=1)
    ax.plot(bs, ba, "-", color=STEEL, lw=2.6, zorder=3,
            label=r"ballooning boundary  $\alpha_{crit}\simeq0.6\,s$")
    # NT edge (stable, inside) and the equivalent H-mode pedestal (on the boundary)
    ax.plot([nt[0]], [nt[1]], marker="*", ms=18, color=PLASMA, zorder=5, ls="none",
            label="NT edge (stable)")
    ax.plot([hm[0]], [hm[1]], marker="s", ms=10, color=GOLD, zorder=5, ls="none",
            label="equivalent H-mode pedestal")
    # the margin arrow in the pressure-gradient direction at the edge shear
    ax.annotate("", xy=(nt[0], 0.61), xytext=(nt[0], nt[1]),
                arrowprops=dict(arrowstyle="<->", color=PLASMA, lw=1.3))
    ax.text(nt[0] + 0.04, 0.515, "1.45x inside", color="#9b2f6e", fontsize=9, fontweight="bold")
    ax.text(nt[0] - 0.03, nt[1] - 0.055, r"$\alpha_e$ 0.42, s 0.95", color=INK, fontsize=9, ha="right")
    ax.text(hm[0] + 0.03, hm[1] + 0.02, "ELM cycle originates here", color=GOLD, fontsize=8.5)
    ax.text(1.75, 0.22, "first stable region", color="#9b2f6e", fontsize=9)

    ax.set_xlim(0.2, 2.05)
    ax.set_ylim(0, 1.3)
    ax.set_xlabel(r"magnetic shear  $s$", fontsize=9.5, color=MUTED)
    ax.set_ylabel(r"normalized pressure gradient  $\alpha$", fontsize=9.5, color=MUTED)
    ax.set_title("Ballooning first-stability boundary and the NT operating point",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.legend(loc="upper left", fontsize=8.5, frameon=False)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-022_fig1_ballooning.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-022_fig1_ballooning.svg"))
    plt.close(fig)


def fig2_heatloads():
    rows = load("KFE-022_heatloads.csv")
    labels = [r["load"] for r in rows]
    vals = [float(r["value"]) for r in rows]
    colors = [PLASMA, STEEL, GOLD, "#9aa6b6"]

    def fmt(v):
        return (f"{v:g}" if v >= 100 else f"{v:.1f}")

    fig, ax = plt.subplots(figsize=(7.4, 3.9))
    ypos = list(range(len(vals)))[::-1]
    bars = ax.barh(ypos, vals, height=0.6, color=colors[:len(vals)], zorder=3)
    ax.set_xscale("log")
    ax.set_xlim(1, 3000)
    ax.set_yticks(ypos)
    ax.set_yticklabels([f"{l}" for l in labels], fontsize=9)
    for y, v in zip(ypos, vals):
        ax.text(v * 1.15, y, fmt(v) + r" MW m$^{-2}$", va="center", fontsize=9, color=INK)
    # 128x annotation between ELM and single-null
    ax.annotate("", xy=(1028, ypos[0] - 0.0), xytext=(8.0, ypos[0] - 0.0),
                arrowprops=dict(arrowstyle="<->", color="#9b2f6e", lw=1.2))
    ax.text(90, ypos[0] + 0.33, "~128x transient removed", color="#9b2f6e",
            fontsize=9, fontweight="bold", ha="center")
    ax.axvline(4.0, color="#9aa6b6", lw=1.2, ls="--", zorder=2)

    ax.set_xlabel(r"peak heat flux on the plasma-facing components  (MW m$^{-2}$, log scale)",
                  fontsize=9.5, color=MUTED)
    ax.set_title("The transient the ELM-free NT edge removes",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-022_fig2_heatloads.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-022_fig2_heatloads.svg"))
    plt.close(fig)


def fig3_errorfield():
    rows = load("KFE-022_errorfield.csv")
    thr = [(float(r["f_G"]), float(r["value"])) for r in rows
           if r["quantity"] == "penetration_threshold"]
    thr.sort()
    fg = [p[0] for p in thr]
    tv = [p[1] * 1e3 for p in thr]        # in units of 1e-3
    intr = [float(r["value"]) for r in rows if r["quantity"] == "intrinsic_error_field"][0] * 1e3

    fig, ax = plt.subplots(figsize=(7.0, 3.9))
    ax.plot(fg, tv, "-o", color=STEEL, lw=2.4, ms=6, zorder=3,
            label=r"2/1 penetration threshold $\delta B/B_T$")
    ax.axhline(intr, color=GOLD, lw=2.0, ls="--", zorder=3,
               label="intrinsic error field (<=1 mm)")
    # operating point and margin bracket at f_G = 0.30
    op = [v for f, v in zip(fg, tv) if abs(f - 0.30) < 1e-6][0]
    ax.plot([0.30], [op], "o", ms=10, color=PLASMA, zorder=5)
    ax.annotate("", xy=(0.30, op), xytext=(0.30, intr),
                arrowprops=dict(arrowstyle="<->", color=PLASMA, lw=1.3))
    ax.text(0.315, (op + intr) / 2, "2.3x margin", color="#9b2f6e", fontsize=9.5,
            fontweight="bold", va="center")
    ax.text(0.30, op + 0.06, r"$f_G$ = 0.30", color=INK, fontsize=9, ha="center")

    ax.set_xlim(0.12, 0.52)
    ax.set_ylim(0, 1.7)
    ax.set_xlabel(r"Greenwald fraction  $f_G$", fontsize=9.5, color=MUTED)
    ax.set_ylabel(r"error field  $\delta B/B_T$  ($\times10^{-3}$)", fontsize=9.5, color=MUTED)
    ax.set_title("Resonant-coil-free operation: the error-field margin",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.legend(loc="upper left", fontsize=8.5, frameon=False)
    ax.text(0.12, -0.40, "Anchors: threshold ~1e-3 at f_G 0.30, intrinsic ~4e-4, margin ~2.3x (BR-CX-33).",
            fontsize=7.6, color=MUTED, transform=ax.get_xaxis_transform())
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-022_fig3_errorfield.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-022_fig3_errorfield.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_ballooning()
    fig2_heatloads()
    fig3_errorfield()
    print("KFE-022 figures regenerated into ../figures/ (png + svg).")
