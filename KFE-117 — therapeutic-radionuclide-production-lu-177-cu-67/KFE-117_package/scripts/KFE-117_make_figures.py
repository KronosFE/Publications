#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-117 figure generator (Dec 2026 Edition).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-117_fig1_cu67_xsec.{png,svg}    from  KFE-117_xsec.csv
  Figure 2  KFE-117_fig2_lu177_routes.{png,svg} from  KFE-117_routes.csv
  Figure 3  KFE-117_fig3_cu67_yield.{png,svg}   from  KFE-117_yield.csv

All inputs are established public nuclear data (ENDF/B-VIII.0, IRDFF-II, the IAEA
libraries, and the NNDC/DDEP decay evaluations) or a clearly-labelled conceptual
estimate from those public cross sections. No Kronos-specific measured yield is used.

Brand palette only: Kronos navy, steel, gold/ochre, a green for the headline value,
plasma-pink accent. No gradients / glows / teal. Only dependency: matplotlib.

Run:  python3 KFE-117_make_figures.py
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


def fig1_cu67_xsec():
    rows = load("KFE-117_xsec.csv")
    e = [float(r["energy_MeV"]) for r in rows]
    s = [float(r["sigma_mb"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.70, 4.44))
    ax.plot(e, s, "-o", color=STEEL, lw=2.3, ms=4.3, zorder=3,
            label="67Zn(n,p)67Cu cross section")
    # DT fusion neutron line on the plateau; rotated label kept low to clear the peak marker
    ax.axvline(14.1, color=PLASMA, lw=1.4, ls="--", zorder=2)
    ax.text(14.4, 4.5, "DT fusion neutron 14.1 MeV", color=PLASMA_INK,
            fontsize=8.3, rotation=90, va="bottom", ha="left")
    # plateau / 14.1 MeV marker, annotated up and to the left to avoid the DT label
    ax.plot([14.1], [47.0], "o", color=GREEN, ms=8, zorder=4)
    ax.annotate("about 44 mb on the DT line", (14.1, 43.9), xytext=(8.0, 55.5),
                fontsize=8.8, color=GREEN, va="center", ha="left",
                arrowprops=dict(arrowstyle="->", color=GREEN, lw=1.0))
    # fission-spectrum average: a low horizontal reference the reactor spectrum sees
    ax.axhline(0.94, color=GOLD, lw=1.5, ls=(0, (5, 3)), zorder=2)
    ax.text(0.3, 2.3, "fission-spectrum average about 0.9 mb", color=GOLD,
            fontsize=8.4, va="bottom", ha="left")
    ax.set_xlabel("neutron energy, MeV", color=INK)
    ax.set_ylabel("cross section, mb", color=INK)
    ax.set_title("A fast threshold reaction the DT neutron drives directly",
                 color=INK, fontsize=12, loc="left")
    ax.set_xlim(0, 20.5)
    ax.set_ylim(0, 60)
    ax.legend(frameon=False, fontsize=8.5, loc="lower right")
    _frame(ax)
    _save(fig, "KFE-117_fig1_cu67_xsec")


def fig2_lu177_routes():
    rows = [r for r in load("KFE-117_routes.csv")
            if r["isotope"] == "Lu-177" and r["sigma_kind"] == "thermal-capture"]
    labels = {"direct": "direct\n176Lu(n,gamma)177Lu",
              "indirect": "indirect\n176Yb(n,gamma)177Yb -> 177Lu"}
    names = [labels[r["route"]] for r in rows]
    vals = [float(r["sigma"]) for r in rows]
    sa = [r["specific_activity"] for r in rows]
    colors = [GREEN if r["route"] == "direct" else STEEL for r in rows]

    fig, ax = plt.subplots(figsize=(7.64, 4.52))
    x = range(len(vals))
    ax.bar(x, vals, color=colors, width=0.52, zorder=3)
    # value label directly above each bar (the specific-activity class is stated in
    # the two notes below, so it is not repeated on the bars)
    for i, (v, cls) in enumerate(zip(vals, sa)):
        vtxt = f"{v:.0f} b" if v >= 10 else f"{v:.1f} b"
        ax.text(i, v * 1.6, vtxt, ha="center", va="bottom",
                fontsize=11.5, color=(GREEN if cls == "carrier-added" else STEEL),
                fontweight="bold")
    ax.set_xticks(list(x))
    ax.set_xticklabels(names, fontsize=8.8)
    ax.set_yscale("log")
    ax.set_ylabel("thermal capture cross section, barn (log)", color=INK)
    ax.set_title("Two thermal routes to Lu-177: cross section versus specific activity",
                 color=INK, fontsize=11.4, loc="left")
    ax.set_ylim(1, 90000)
    ax.set_xlim(-0.6, 1.6)
    # the two descriptive notes live in the empty space above the small (indirect) bar,
    # well separated from each other and from the bars
    ax.text(0.5, 0.56, "Direct  176Lu(n,gamma)177Lu  (about 2090 b)\n"
            "large cross section but carrier-added (low specific\n"
            "activity); co-produces long-lived 177mLu (160.4 d)",
            transform=ax.transAxes, fontsize=8.1, color=MUTED, va="top", ha="left")
    ax.text(0.5, 0.30, "Indirect  176Yb(n,gamma)177Yb -> 177Lu  (about 2.4 b)\n"
            "small cross section (needs very high thermal flux and\n"
            "Lu/Yb separation) but no-carrier-added, high activity",
            transform=ax.transAxes, fontsize=8.1, color=MUTED, va="top", ha="left")
    _frame(ax)
    _save(fig, "KFE-117_fig2_lu177_routes")


def fig3_cu67_yield():
    rows = load("KFE-117_yield.csv")
    phi = [float(r["flux_n_cm2_s"]) for r in rows]
    a = [float(r["A_sat_Ci_per_100g"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.52, 4.42))
    ax.plot(phi, a, "-o", color=STEEL, lw=2.3, ms=5, zorder=3,
            label="A = N sigma phi (public 44 mb ENDF/B-VIII.0 cross section)")
    ax.plot([1e14], [122], "o", color=PLASMA_INK, ms=9, zorder=4)
    ax.annotate("illustrative: order 100 Ci / 100 g\nat a fast flux of order 1e14",
                (1e14, 122), xytext=(1.2e12, 420), fontsize=8.4, color=PLASMA_INK,
                arrowprops=dict(arrowstyle="->", color=PLASMA_INK, lw=1.0))
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("fast-neutron flux at the target, n cm$^{-2}$ s$^{-1}$", color=INK)
    ax.set_ylabel("saturation activity, Ci per 100 g enriched 67Zn", color=INK)
    ax.set_title("Conceptual Cu-67 saturation yield (order of magnitude, from public data)",
                 color=INK, fontsize=11.2, loc="left")
    ax.set_xlim(5e11, 2e15)
    ax.set_ylim(0.5, 3000)
    ax.legend(frameon=False, fontsize=8.6, loc="lower right")
    _frame(ax)
    _save(fig, "KFE-117_fig3_cu67_yield")


def main():
    os.makedirs(FIG, exist_ok=True)
    fig1_cu67_xsec()
    fig2_lu177_routes()
    fig3_cu67_yield()
    print("KFE-117: figures regenerated into", os.path.relpath(FIG))


if __name__ == "__main__":
    main()
