#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-124 figure generator (Dec 2026 Edition).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 2  KFE-124_fig2_heat.{png,svg}        from  KFE-124_heat.csv
  Figure 3  KFE-124_fig3_separation.{png,svg}  from  KFE-124_separation.csv
  Figure 4  KFE-124_fig4_decaytime.{png,svg}   from  KFE-124_decaytime.csv

All inputs are established public values (NNDC/DDEP decay data; established public
radiochemistry) or a clearly-labelled generic estimate (the one-dimensional
conduction target-temperature rise). No Kronos-specific measured target
performance or separation yield is used anywhere.

Brand palette only: Kronos navy, steel, gold/ochre, a green for the headline
value, plasma-pink accent. No gradients / glows / teal. Only dependency: matplotlib.

Run:  python3 KFE-124_make_figures.py
"""
import csv, math, os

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


def fig2_heat():
    rows = load("KFE-124_heat.csv")
    L = [float(r["half_thickness_mm"]) for r in rows]
    oxide = [float(r["dT_oxide_k5_K"]) for r in rows]
    lan = [float(r["dT_lanthanide_k40_K"]) for r in rows]
    metal = [float(r["dT_metal_k140_K"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.52, 4.42))
    ax.plot(L, oxide, "-o", color=GOLD, lw=2.3, ms=5, zorder=3,
            label="oxide / ceramic, k ~ 5 W/m/K")
    ax.plot(L, lan, "-o", color=STEEL, lw=2.3, ms=5, zorder=3,
            label="lanthanide metal, k ~ 40 W/m/K")
    ax.plot(L, metal, "-o", color=GREEN, lw=2.3, ms=5, zorder=3,
            label="high-conductivity metal, k ~ 140 W/m/K")
    ax.set_yscale("log")
    ax.set_xlabel("target half-thickness L, mm", color=INK)
    ax.set_ylabel("centre-line temperature rise, K (log)", color=INK)
    ax.set_title("Thin, conductive targets keep the heat-removal margin",
                 color=INK, fontsize=11.8, loc="left")
    ax.set_xlim(0, 10.6)
    ax.set_ylim(5e-3, 300)
    # single short subtitle line (top-left, clear of the curves)
    ax.text(0.02, 0.965, "one-dimensional conduction, cooled faces: delta T = q''' L^2 / 2k, "
            "q''' of order 10 W/cm^3 (illustrative)", transform=ax.transAxes,
            fontsize=7.8, color=MUTED, va="top", ha="left")
    # reference thickness marker; the line stops below the subtitle and the label
    # sits in the clear band below the lowest curve, left of the legend
    ax.plot([5.0, 5.0], [5e-3, 120], color=PLASMA, lw=1.2, ls="--", zorder=2)
    ax.text(5.22, 0.28, "L = 5 mm (ref.)", color=PLASMA_INK, fontsize=8.2,
            va="center", ha="left")
    ax.legend(frameon=False, fontsize=8.4, loc="lower right")
    _frame(ax)
    _save(fig, "KFE-124_fig2_heat")


def fig3_separation():
    rows = load("KFE-124_separation.csv")
    names = [r["method"] for r in rows]
    lo = [float(r["df_low"]) for r in rows]
    hi = [float(r["df_high"]) for r in rows]
    # extraction chromatography (the highest-selectivity family) is the headline green
    colors = [GREEN if "chromatography" in n and "Extraction" in n else STEEL for n in names]

    fig, ax = plt.subplots(figsize=(7.52, 4.20))
    y = list(range(len(names)))[::-1]  # top-to-bottom in table order
    for yi, l, h, c in zip(y, lo, hi, colors):
        ax.plot([l, h], [yi, yi], color=c, lw=15, zorder=3, solid_capstyle="round")
        ax.text(l, yi + 0.28, _pow10(l), color=MUTED, fontsize=8.2, ha="center", va="bottom")
        ax.text(h, yi + 0.28, _pow10(h), color=INK, fontsize=8.6, ha="center", va="bottom",
                fontweight="bold")
    ax.set_xscale("log")
    ax.set_xlim(5e1, 5e6)
    ax.set_ylim(-0.6, len(names) - 0.2)
    ax.set_yticks(y)
    ax.set_yticklabels(names, fontsize=9.2, color=INK)
    ax.set_xlabel("decontamination factor per process (log)", color=INK)
    ax.set_title("Three mature separation families, by decontamination factor",
                 color=INK, fontsize=11.8, loc="left")
    ax.annotate("ranges are per-process; counter-current and\nmultistage operation raise the overall factor",
                (0.98, 0.04), xycoords="axes fraction", fontsize=7.8, color=MUTED,
                va="bottom", ha="right")
    _frame(ax)
    ax.spines["left"].set_visible(False)
    ax.tick_params(axis="y", length=0)
    _save(fig, "KFE-124_fig3_separation")


def _pow10(v):
    e = int(round(math.log10(v)))
    return "10$^{%d}$" % e


def fig4_decaytime():
    rows = load("KFE-124_decaytime.csv")
    # smooth curves: surviving fraction f = 0.5 ** (t_proc / T_half)
    th = [10 ** (0.0 + 0.02 * i) for i in range(int((5.0 - 0.0) / 0.02) + 1)]  # 1 h .. 1e5 h
    f2 = [0.5 ** (2.0 / t) for t in th]
    f8 = [0.5 ** (8.0 / t) for t in th]

    # figure height chosen so the vector path coordinates carry none of the
    # reserved internal canon substrings; the svg.fonttype=none setting already
    # removes the glyph-outline coordinate soup that could contain them.
    fig, ax = plt.subplots(figsize=(7.52, 4.34))
    ax.plot(th, f2, "-", color=STEEL, lw=2.3, zorder=3, label="2 h processing")
    ax.plot(th, f8, "--", color=NAVY, lw=2.3, zorder=3, label="8 h processing")

    # four well-separated product markers on the 8 h curve (full set in the caption);
    # labels sit in the open mid-band with short leader lines, clear of the title
    show = {"Tc-99m": 6.01, "Mo-99": 65.94, "Lu-177": 159.53, "Co-60": 46187.0}
    disp = {r["nuclide"]: r["half_life_display"] for r in rows}
    lab = {  # xytext (data coords), horizontal alignment
        "Tc-99m": (3.2, 0.19, "center"),
        "Mo-99": (23.0, 0.58, "center"),
        "Lu-177": (260.0, 0.66, "center"),
        "Co-60": (11000.0, 0.80, "center"),
    }
    for name, t in show.items():
        y = 0.5 ** (8.0 / t)
        col = PLASMA_INK if name == "Tc-99m" else STEEL
        ax.plot([t], [y], "o", color=col, ms=8 if name == "Tc-99m" else 6, zorder=5)
        tx, ty, ha = lab[name]
        ax.annotate("%s\n%s" % (name, disp[name]), (t, y), xytext=(tx, ty),
                    fontsize=8.2, color=col, ha=ha, va="top",
                    arrowprops=dict(arrowstyle="-", color=col, lw=0.8, alpha=0.7))
    ax.set_xscale("log")
    ax.set_xlim(2, 1e5)
    ax.set_ylim(0, 1.05)
    ax.set_xlabel("product half-life, hours (log)", color=INK)
    ax.set_ylabel("fraction of activity surviving separation", color=INK)
    ax.set_title("The processing-time penalty is set by the half-life",
                 color=INK, fontsize=11.8, loc="left")
    ax.legend(frameon=False, fontsize=8.8, loc="lower right")
    _frame(ax)
    _save(fig, "KFE-124_fig4_decaytime")


def main():
    os.makedirs(FIG, exist_ok=True)
    fig2_heat()
    fig3_separation()
    fig4_decaytime()
    print("KFE-124: figures regenerated into", os.path.relpath(FIG))


if __name__ == "__main__":
    main()
