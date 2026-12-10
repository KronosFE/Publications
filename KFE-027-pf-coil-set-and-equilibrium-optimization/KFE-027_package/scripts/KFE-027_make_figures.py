#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-027 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-027_fig1_boundary.{png,svg}   from  KFE-027_boundary.csv
  Figure 2  KFE-027_fig2_beta.{png,svg}       from  KFE-027_beta_margins.csv
  Figure 3  KFE-027_fig3_magnets.{png,svg}    from  KFE-027_magnets.csv

Brand palette only: Kronos navy, gold, plasma-pink accent. No gradients / glows / teal.
Only dependency: matplotlib.

Run:  python3 KFE-027_make_figures.py
"""
import csv, math, os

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


def miller(R0, a, kappa, delta, n=240):
    """Miller-parametrized boundary: R(theta), Z(theta)."""
    th = [2.0 * math.pi * i / n for i in range(n + 1)]
    R = [R0 + a * math.cos(t + math.asin(delta) * math.sin(t)) for t in th]
    Z = [kappa * a * math.sin(t) for t in th]
    return R, Z


def fig1_boundary():
    rows = load("KFE-027_boundary.csv")
    params = {r["curve"]: r for r in rows}
    tg = params["target"]
    sp = params["separatrix"]
    R0t, at, kt, dt = float(tg["R0"]), float(tg["a"]), float(tg["kappa"]), float(tg["delta"])
    R0s, as_, ks, ds = float(sp["R0"]), float(sp["a"]), float(sp["kappa"]), float(sp["delta"])
    nctrl = int(tg["n_control"])

    Rt, Zt = miller(R0t, at, kt, dt)
    Rs, Zs = miller(R0s, as_, ks, ds)
    # sixteen isoflux control points sampled on the target boundary
    thc = [2.0 * math.pi * i / nctrl for i in range(nctrl)]
    Rc = [R0t + at * math.cos(t + math.asin(dt) * math.sin(t)) for t in thc]
    Zc = [kt * at * math.sin(t) for t in thc]

    fig, ax = plt.subplots(figsize=(6.6, 4.4))
    ax.plot(Rt, Zt, "--", color=GOLD, lw=2.2, zorder=3, label="target boundary  δ = −0.30")
    ax.plot(Rs, Zs, "-", color=PLASMA, lw=2.6, zorder=4, label="converged separatrix  δ = −0.334")
    ax.plot(Rc, Zc, "o", ms=6, color=PLASMA, mec="white", mew=0.6, zorder=5,
            label="16 isoflux control points")
    ax.plot([R0s], [0.0], "+", color=STEEL, ms=11, mew=2, zorder=6)
    ax.text(R0s + 0.03, 0.05, "magnetic axis", color=INK, fontsize=8.5)
    # axis of symmetry
    ax.axvline(0.0, color=GREY, lw=1.0, ls=":", zorder=1)
    # schematic coil markers (eight-coil PF set + CS positions, up-down symmetric)
    coils = [(0.55, 1.50), (0.55, -1.50), (1.60, 1.40), (1.60, -1.40),
             (2.30, 0.80), (2.30, -0.80), (2.50, 0.00)]
    for (cr, cz) in coils:
        ax.add_patch(plt.Rectangle((cr - 0.04, cz - 0.05), 0.08, 0.10,
                                   color=STEEL, zorder=3))
    ax.add_patch(plt.Rectangle((0.22, -1.0), 0.06, 2.0, color=GOLD, zorder=2))
    ax.text(0.30, 1.14, "CS", color=GOLD, fontsize=8.5)
    ax.text(2.44, 0.10, "P4", color=STEEL, fontsize=8)
    ax.text(0.47, 1.60, "P1", color=STEEL, fontsize=8)

    ax.set_xlim(-0.1, 2.75)
    ax.set_ylim(-1.75, 1.75)
    ax.set_aspect("equal", adjustable="box")
    ax.set_xlabel("R (m)", fontsize=9.5, color=MUTED)
    ax.set_ylabel("Z (m)", fontsize=9.5, color=MUTED)
    ax.set_title("Inverse-isoflux boundary control",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.legend(loc="upper right", fontsize=8, frameon=False)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-027_fig1_boundary.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-027_fig1_boundary.svg"))
    plt.close(fig)


def fig2_beta():
    rows = load("KFE-027_beta_margins.csv")
    anchors = [(r["case"], float(r["beta_N"])) for r in rows if r["kind"] == "anchor"]
    limits = [(r["case"], float(r["beta_N"])) for r in rows if r["kind"] == "limit"]

    fig, ax = plt.subplots(figsize=(7.2, 3.7))
    labels = [a[0] for a in anchors]
    vals = [a[1] for a in anchors]
    colors = [STEEL, PLASMA, STEEL]
    alphas = [1.0, 1.0, 0.55]
    ypos = list(range(len(vals)))[::-1]
    for y, v, c, al in zip(ypos, vals, colors, alphas):
        ax.barh(y, v, height=0.55, color=c, alpha=al, zorder=3)
        ax.text(v + 0.05, y, f"β_N = {v:.2f}", va="center", fontsize=9.5, color=INK)
    ax.set_yticks(ypos)
    ax.set_yticklabels(labels, fontsize=9)
    # limit lines
    lstyle = {"no-wall kink limit": ("--", "#6b7686"),
              "no-wall Troyon limit": ("--", GREY)}
    for name, val in limits:
        ls, col = lstyle.get(name, ("--", GREY))
        ax.axvline(val, color=col, lw=1.4, ls=ls, zorder=2)
        tag = "no-wall kink g 2.8" if "kink" in name else "no-wall Troyon g 3.5"
        ax.text(val, len(vals) - 0.35, tag, rotation=90, va="top", ha="right",
                fontsize=8, color=col)

    ax.set_xlim(0, 4.0)
    ax.set_xlabel("normalized beta  β_N", fontsize=9.5, color=MUTED)
    ax.set_title("Normalized-beta margins: the external kink binds first",
                 fontsize=10.5, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.text(0.0, -0.9, "2-D equilibrium 2.13 (1.64x below Troyon); native 2.44 binds at 1.15x to g 2.8. BR-L2-A19.",
            fontsize=7.4, color=MUTED, transform=ax.get_xaxis_transform())
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-027_fig2_beta.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-027_fig2_beta.svg"))
    plt.close(fig)


def fig3_magnets():
    rows = load("KFE-027_magnets.csv")
    labels = [r["system"] for r in rows]
    vals = [float(r["peak_field_T"]) for r in rows]
    colors = [PLASMA, STEEL, GOLD]

    fig, ax = plt.subplots(figsize=(6.8, 3.9))
    xpos = list(range(len(vals)))
    ax.bar(xpos, vals, width=0.58, color=colors[:len(vals)], zorder=3)
    for x, v in zip(xpos, vals):
        ax.text(x, v + 0.5, f"{v:g} T", ha="center", fontsize=10, color=INK, fontweight="bold")
    ax.set_xticks(xpos)
    ax.set_xticklabels(labels, fontsize=9)
    ax.set_ylim(0, 30)
    ax.set_ylabel("peak field (T)", fontsize=9.5, color=MUTED)
    ax.set_title("Three distinct magnet systems, kept separate",
                 fontsize=10.5, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.text(0.0, -0.17, "PF vertical field (this paper) vs the toroidal-field centrepost and the burner plug coil (distinct devices). BR-L1-A12.",
            fontsize=7.6, color=MUTED, transform=ax.transAxes)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-027_fig3_magnets.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-027_fig3_magnets.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_boundary()
    fig2_beta()
    fig3_magnets()
    print("KFE-027 figures regenerated into ../figures/ (png + svg).")
