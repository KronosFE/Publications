#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-054 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-054_fig1_formation.{png,svg}  from  KFE-054_family.csv
  Figure 2  KFE-054_fig2_omega.{png,svg}      from  KFE-054_omega.csv
  Figure 3  KFE-054_fig3_swelling.{png,svg}   from  KFE-054_swelling.csv

Brand palette only: Kronos navy, gold/ochre, plasma-pink accent, a green for the
selected / good value. No gradients / glows / teal. Only dependency: matplotlib.

Run:  python3 KFE-054_make_figures.py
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
GREEN = "#2f7a44"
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


def _short(comp):
    return comp.replace(" equiatomic", "")


def fig1_formation():
    rows = load("KFE-054_family.csv")
    names = [_short(r["composition"]) for r in rows]
    vals = [float(r["dHf_eV_atom"]) for r in rows]
    colors = []
    for r in rows:
        if r["flagship"] == "yes":
            colors.append(GREEN)
        elif r["palette"] == "Ta-free":
            colors.append(GOLD)
        else:
            colors.append(STEEL)

    fig, ax = plt.subplots(figsize=(7.6, 4.2))
    y = list(range(len(vals)))[::-1]
    # near-neutral band |dHf| < 0.025
    ax.axvspan(-0.025, 0.025, color="#eef3ec", zorder=0)
    ax.axvline(0.0, color="#c9d2e0", lw=1.0, zorder=1)
    ax.barh(y, vals, color=colors, height=0.6, zorder=3)
    for yi, v, r in zip(y, vals, rows):
        off = 0.0012 if v >= 0 else -0.0012
        ha = "left" if v >= 0 else "right"
        c = GREEN if r["flagship"] == "yes" else (GOLD if r["palette"] == "Ta-free" else STEEL)
        ax.text(v + off, yi, ("%+.3f" % v), va="center", ha=ha, fontsize=8.2, color=c, fontweight="bold")

    ax.set_yticks(y)
    ax.set_yticklabels(names, fontsize=8.6)
    ax.set_xlim(-0.03, 0.035)
    ax.set_xlabel("DFT formation energy (eV / atom)", fontsize=9.5, color=MUTED)
    ax.set_title("A near-neutral refractory HEA family (BR-L2-A35, A32, A34, A31, A37a-c)",
                 fontsize=10.2, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    ax.text(0.015, 0.97, "shaded: near-neutral band\n|dHf| < 0.025 eV/atom\ngreen flagship, navy Ta-bearing,\nochre Ta-free",
            transform=ax.transAxes, fontsize=7.4, color=MUTED, va="top", ha="left")
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-054_fig1_formation.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-054_fig1_formation.svg"))
    plt.close(fig)


def fig2_omega():
    rows = load("KFE-054_omega.csv")
    names = [r["member"] for r in rows]
    vals = [float(r["Omega"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.6, 3.6))
    y = list(range(len(vals)))[::-1]
    colors = [GREEN if r["flagship"] == "yes" else STEEL for r in rows]
    ax.barh(y, vals, color=colors, height=0.6, zorder=3, log=True)
    for yi, v, r in zip(y, vals, rows):
        c = GREEN if r["flagship"] == "yes" else STEEL
        ax.text(v * 1.12, yi, "%d" % int(v), va="center", fontsize=8.6, color=c, fontweight="bold")

    # single-phase threshold Omega = 1.1
    ax.axvline(1.1, color=LINE, lw=1.4, ls="--", zorder=2)
    ax.text(1.25, -0.6, "single-phase threshold Omega = 1.1", fontsize=7.8, color=MUTED, va="center")

    ax.set_yticks(y)
    ax.set_yticklabels(names, fontsize=8.6)
    ax.set_xscale("log")
    ax.set_xlim(1.0, 400)
    ax.set_xlabel("entropy-stabilization ratio Omega = Tm dSmix / |dHf|  (log), at Tm 2,777 K", fontsize=9.5, color=MUTED)
    ax.set_title("Entropy-stabilized by one to two orders of magnitude (BR-L2-A35)",
                 fontsize=10.2, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-054_fig2_omega.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-054_fig2_omega.svg"))
    plt.close(fig)


def fig3_swelling():
    rows = [r for r in load("KFE-054_swelling.csv") if r["rbar_nm"]]
    names = [r["material"] for r in rows]
    vals = [float(r["swelling_pct"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.6, 3.4))
    y = list(range(len(vals)))[::-1]
    colors = [GREEN if r["selected"] == "yes" else STEEL for r in rows]
    ax.barh(y, vals, color=colors, height=0.52, zorder=3, log=True)
    for yi, v in zip(y, vals):
        ax.text(v * 1.15, yi, "%.3f%%" % v, va="center", fontsize=8.6, color=INK, fontweight="bold")

    # 1 to 5 percent plasma-facing swelling limit band
    ax.axvspan(1.0, 5.0, color="#fdeef7", zorder=0)
    ax.text(1.05, max(y) + 0.1, "1 to 5% plasma-facing swelling limit", fontsize=7.8, color=PLASMA_INK, va="center")

    ax.set_yticks(y)
    ax.set_yticklabels(names, fontsize=8.6)
    ax.set_xscale("log")
    ax.set_xlim(0.005, 10)
    ax.set_xlabel("volumetric swelling (%, log) at 226 appm He per fpy", fontsize=9.5, color=MUTED)
    ax.set_title("Helium-bubble swelling far below the limit (BR-L2-A26)",
                 fontsize=10.2, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-054_fig3_swelling.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-054_fig3_swelling.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_formation()
    fig2_omega()
    fig3_swelling()
    print("KFE-054 figures regenerated into ../figures/ (png + svg).")
