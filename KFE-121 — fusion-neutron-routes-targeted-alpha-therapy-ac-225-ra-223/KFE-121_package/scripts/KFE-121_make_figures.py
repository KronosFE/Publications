#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-121 figure generator (Dec 2026 Edition).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-121_fig1_xsec.{png,svg}    from  KFE-121_xsec.csv
  Figure 2  KFE-121_fig2_branch.{png,svg}  from  KFE-121_branch.csv + KFE-121_xsec.csv
  Figure 3  KFE-121_fig3_yield.{png,svg}   from  KFE-121_yield.csv

All inputs are established public nuclear data (the ENDF/B, TENDL-2021 and JENDL-4.0
evaluated libraries and the NNDC/DDEP decay evaluations) or a clearly-labelled
conceptual estimate from those public cross sections. No Kronos-specific measured
yield is used.

Brand palette only: Kronos navy, steel, gold/ochre, a green for the headline value,
plasma-pink accent. No gradients / glows / teal. Only dependency: matplotlib.

Run:  python3 KFE-121_make_figures.py
"""
import csv, os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# keep SVG text as <text> (system fonts), not glyph outlines: smaller files and
# no glyph-coordinate soup (which can incidentally contain reserved substrings).
matplotlib.rcParams["svg.fonttype"] = "none"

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


def _save(fig, stem):
    fig.savefig(os.path.join(FIG, stem + ".png"), dpi=200, bbox_inches="tight")
    fig.savefig(os.path.join(FIG, stem + ".svg"), bbox_inches="tight")
    plt.close(fig)


def fig1_xsec():
    rows = load("KFE-121_xsec.csv")
    e = [float(r["energy_MeV"]) for r in rows]
    s = [float(r["sigma_barn"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.40, 4.30))
    ax.plot(e, s, "-o", color=STEEL, lw=2.3, ms=4.5, zorder=3,
            label="226Ra(n,2n)225Ra (TENDL-2021, JENDL-4.0)")
    # DT fusion neutron line in the strong part of the curve
    ax.axvline(14.1, color=PLASMA, lw=1.4, ls="--", zorder=2)
    ax.text(14.33, 0.42, "DT fusion neutron 14.1 MeV", color=PLASMA_INK,
            fontsize=8.6, rotation=90, va="bottom", ha="left")
    # (n,3n) opening
    ax.axvline(11.4, color=LINE, lw=1.1, ls=":", zorder=2)
    ax.text(11.25, 0.30, "(n,3n) opens\nabout 11.4 MeV", color=MUTED, fontsize=7.6,
            rotation=90, va="bottom", ha="right")
    # peak marker
    ax.plot([11.0], [2.05], "o", color=GREEN, ms=8, zorder=4)
    ax.text(10.6, 2.16, "broad maximum, order 2 b", color=GREEN, fontsize=8.8,
            va="bottom", ha="left")
    # threshold marker
    ax.text(6.55, 0.12, "threshold\nabout 6.4 MeV", color=MUTED, fontsize=8.0,
            va="bottom", ha="left")
    ax.set_xlabel("neutron energy, MeV", color=INK)
    ax.set_ylabel("cross section, barn", color=INK)
    ax.set_title("A fast reaction well above threshold at the DT fusion-neutron line",
                 color=INK, fontsize=12, loc="left")
    ax.set_xlim(5.5, 20.8)
    ax.set_ylim(0, 2.55)
    ax.legend(frameon=False, fontsize=8.6, loc="upper right")
    _frame(ax)
    _save(fig, "KFE-121_fig1_xsec")


def fig2_branch():
    # (n,gamma) 1/v trend across the full spectrum, and the (n,2n) excitation
    # function: on one 226Ra feedstock the neutron spectrum decides the product.
    br = load("KFE-121_branch.csv")
    eg = [float(r["energy_MeV"]) for r in br]
    sg = [float(r["sigma_ngamma_barn"]) for r in br]
    xs = load("KFE-121_xsec.csv")
    # plot the (n,2n) curve only where it is above threshold (positive on a log axis)
    en = [float(r["energy_MeV"]) for r in xs if float(r["sigma_barn"]) > 0]
    sn = [float(r["sigma_barn"]) for r in xs if float(r["sigma_barn"]) > 0]

    fig, ax = plt.subplots(figsize=(7.52, 4.42))
    ax.plot(eg, sg, "-o", color=STEEL, lw=2.1, ms=4.0, zorder=3,
            label="226Ra(n,γ)227Ra capture (1/v trend from 12.8 b)")
    ax.plot(en, sn, "-o", color=GREEN, lw=2.3, ms=4.0, zorder=3,
            label="226Ra(n,2n)225Ra (threshold about 6.4 MeV)")
    # thermal reactor region
    ax.axvspan(1e-8, 1e-6, color="#eef2f8", zorder=0)
    ax.text(3e-8, 2.0e-3, "thermal reactor\nregion", color=MUTED, fontsize=7.8,
            ha="center", va="center")
    # DT line, labelled horizontally in the clear band below the (n,2n) tail
    ax.axvline(14.1, color=PLASMA, lw=1.4, ls="--", zorder=2)
    ax.text(12.5, 7e-3, "14.1 MeV\nDT source", color=PLASMA_INK, fontsize=8.2,
            ha="right", va="center")
    # branch annotations
    ax.annotate("capture branch:\n227Ra → 227Ac → 227Th → 223Ra",
                (2.5e-8, 12.8), xytext=(2e-7, 0.9), fontsize=8.0, color=STEEL,
                va="center", ha="left",
                arrowprops=dict(arrowstyle="->", color=STEEL, lw=0.9))
    ax.annotate("(n,2n) branch:\n225Ra → 225Ac",
                (11.0, 2.05), xytext=(0.02, 3.3), fontsize=8.0, color=GREEN,
                va="center", ha="left",
                arrowprops=dict(arrowstyle="->", color=GREEN, lw=0.9))
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("neutron energy, MeV (log)", color=INK)
    ax.set_ylabel("cross section, barn (log)", color=INK)
    ax.set_title("One feedstock, two alpha emitters: the spectrum chooses the product",
                 color=INK, fontsize=11.6, loc="left")
    ax.set_xlim(1e-8, 30)
    ax.set_ylim(3e-4, 30)
    ax.legend(frameon=False, fontsize=8.2, loc="upper center")
    _frame(ax)
    _save(fig, "KFE-121_fig2_branch")


def fig3_yield():
    rows = load("KFE-121_yield.csv")
    phi = [float(r["flux_n_cm2_s"]) for r in rows]
    a = [float(r["A_sat_GBq_per_g"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.52, 4.34))
    ax.plot(phi, a, "-o", color=STEEL, lw=2.3, ms=5, zorder=3,
            label="A = N sigma phi (public sigma about 1.5 b)")
    ax.plot([1e14], [400], "o", color=PLASMA_INK, ms=9, zorder=4)
    ax.annotate("illustrative: order 400 GBq / g\n(about 11 Ci) at flux of order 1e14",
                (1e14, 400), xytext=(1.3e12, 1500), fontsize=8.4, color=PLASMA_INK,
                arrowprops=dict(arrowstyle="->", color=PLASMA_INK, lw=1.0))
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("fast-neutron flux at the target, n cm$^{-2}$ s$^{-1}$", color=INK)
    ax.set_ylabel("225Ra saturation activity, GBq per g of 226Ra", color=INK)
    ax.set_title("Conceptual saturation yield (order of magnitude, from public data)",
                 color=INK, fontsize=11.6, loc="left")
    ax.set_xlim(5e11, 2e15)
    ax.set_ylim(2, 8e3)
    ax.legend(frameon=False, fontsize=8.6, loc="lower right")
    _frame(ax)
    _save(fig, "KFE-121_fig3_yield")


def main():
    os.makedirs(FIG, exist_ok=True)
    fig1_xsec()
    fig2_branch()
    fig3_yield()
    print("KFE-121: figures regenerated into", os.path.relpath(FIG))


if __name__ == "__main__":
    main()
