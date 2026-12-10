#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-116 figure generator (Dec 2026 Edition).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-116_fig1_xsec.{png,svg}    from  KFE-116_xsec.csv
  Figure 2  KFE-116_fig2_routes.{png,svg}  from  KFE-116_routes.csv
  Figure 3  KFE-116_fig3_yield.{png,svg}   from  KFE-116_yield.csv

All inputs are established public nuclear data (ENDF/B-VIII.0, IRDFF-II, the IAEA
libraries, and the NNDC/DDEP decay evaluations) or a clearly-labelled conceptual
estimate from those public cross sections. No Kronos-specific measured yield is used.

Brand palette only: Kronos navy, steel, gold/ochre, a green for the headline value,
plasma-pink accent. No gradients / glows / teal. Only dependency: matplotlib.

Run:  python3 KFE-116_make_figures.py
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
    rows = load("KFE-116_xsec.csv")
    e = [float(r["energy_MeV"]) for r in rows]
    s = [float(r["sigma_barn"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.40, 4.30))
    ax.plot(e, s, "-o", color=STEEL, lw=2.3, ms=4.5, zorder=3,
            label="100Mo(n,2n)99Mo (ENDF/B-VIII.0, IRDFF-II)")
    # DT fusion neutron line on the peak
    ax.axvline(14.1, color=PLASMA, lw=1.4, ls="--", zorder=2)
    ax.text(14.25, 0.30, "DT fusion neutron 14.1 MeV", color=PLASMA_INK,
            fontsize=8.6, rotation=90, va="bottom", ha="left")
    # peak marker
    ax.plot([15.0], [1.52], "o", color=GREEN, ms=8, zorder=4)
    ax.text(15.3, 1.50, "peak about 1.5 b", color=GREEN, fontsize=8.8, va="center")
    # threshold marker
    ax.text(8.5, 0.10, "threshold\nabout 8.4 MeV", color=MUTED, fontsize=8.0,
            va="bottom", ha="left")
    ax.set_xlabel("neutron energy, MeV", color=INK)
    ax.set_ylabel("cross section, barn", color=INK)
    ax.set_title("A fast reaction that peaks on the DT fusion-neutron line",
                 color=INK, fontsize=12, loc="left")
    ax.set_xlim(8, 20.5)
    ax.set_ylim(0, 1.75)
    ax.legend(frameon=False, fontsize=8.6, loc="lower right")
    _frame(ax)
    _save(fig, "KFE-116_fig1_xsec")


def fig2_routes():
    rows = [r for r in load("KFE-116_routes.csv") if r["peak_sigma_mb"].strip("-").strip()]
    # the four DIRECT routes carry a production cross section; fission is a
    # yield-based incumbent reference and is annotated, not barred.
    names, vals, nca = [], [], []
    for r in rows:
        try:
            v = float(r["peak_sigma_mb"])
        except ValueError:
            continue
        names.append(r["route"])
        vals.append(v)
        nca.append(r["specific_activity"])
    colors = [GREEN if "n2n" in n else STEEL for n in names]

    fig, ax = plt.subplots(figsize=(7.52, 4.34))
    x = range(len(vals))
    ax.bar(x, vals, color=colors, width=0.60, zorder=3)
    for i, v in enumerate(vals):
        ax.text(i, v * 1.08, f"{int(v)} mb", ha="center", va="bottom",
                fontsize=8.6, color=INK, fontweight="bold")
    short = {"(n2n) fusion": "(n,2n)\nfusion", "(p2n) cyclotron": "(p,2n)\ncyclotron",
             "(gamma n) linac": "(gamma,n)\nlinac", "(n gamma) reactor": "(n,gamma)\nreactor"}
    ax.set_xticks(list(x))
    ax.set_xticklabels([short.get(n, n) for n in names], fontsize=8.4)
    ax.set_yscale("log")
    ax.set_ylabel("peak production cross section, mb (log)", color=INK)
    ax.set_title("The fusion (n,2n) route dominates the direct production channels",
                 color=INK, fontsize=11.6, loc="left")
    ax.set_ylim(80, 3000)
    ax.annotate("direct routes give carrier-added Mo-99;\nthe incumbent fission route is no-carrier-added,\nby a different (yield-based) mechanism",
                (0.98, 0.97), xycoords="axes fraction", fontsize=7.8, color=MUTED,
                va="top", ha="right")
    _frame(ax)
    _save(fig, "KFE-116_fig2_routes")


def fig3_yield():
    rows = load("KFE-116_yield.csv")
    phi = [float(r["flux_n_cm2_s"]) for r in rows]
    a = [float(r["A_sat_Ci_per_100g"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.52, 4.34))
    ax.plot(phi, a, "-o", color=STEEL, lw=2.3, ms=5, zorder=3,
            label="A = N sigma phi (public 1.5 b cross section)")
    ax.plot([1e14], [2440], "o", color=PLASMA_INK, ms=9, zorder=4)
    ax.annotate("illustrative: order 1e3 Ci / 100 g\nat flux of order 1e14",
                (1e14, 2440), xytext=(1.3e12, 7000), fontsize=8.4, color=PLASMA_INK,
                arrowprops=dict(arrowstyle="->", color=PLASMA_INK, lw=1.0))
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("fast-neutron flux at the target, n cm$^{-2}$ s$^{-1}$", color=INK)
    ax.set_ylabel("saturation activity, Ci per 100 g enriched 100Mo", color=INK)
    ax.set_title("Conceptual saturation yield (order of magnitude, from public data)",
                 color=INK, fontsize=11.6, loc="left")
    ax.set_xlim(5e11, 2e15)
    ax.set_ylim(10, 5e4)
    ax.legend(frameon=False, fontsize=8.6, loc="lower right")
    _frame(ax)
    _save(fig, "KFE-116_fig3_yield")


def main():
    os.makedirs(FIG, exist_ok=True)
    fig1_xsec()
    fig2_routes()
    fig3_yield()
    print("KFE-116: figures regenerated into", os.path.relpath(FIG))


if __name__ == "__main__":
    main()
