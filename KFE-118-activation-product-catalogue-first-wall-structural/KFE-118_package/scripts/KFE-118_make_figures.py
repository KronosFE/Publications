#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-118 figure generator (Dec 2026 Edition).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 2  KFE-118_fig2_relay.{png,svg}      from  KFE-118_nuclides.csv  (timeline rows)
  Figure 3  KFE-118_fig3_materials.{png,svg}  from  KFE-118_materials.csv
  Figure 1  KFE-118_fig1_channels.{png,svg}   from  KFE-118_channels.csv  (fast 14.1 MeV rows)

All inputs are established public nuclear data (ENDF/B-VIII.0, the FENDL and IRDFF-II
libraries, the TENDL/EAF activation data, and the NNDC/DDEP decay evaluations) or a
clearly-labelled illustrative estimate from the public fusion-materials literature.
No Kronos-specific activation inventory is used anywhere.

Brand palette only: Kronos navy, steel, gold/ochre, a green for the low-activation
classes, a plasma-pink ink for the flagged value. No gradients / glows / teal.
Only dependency: matplotlib.

Run:  python3 KFE-118_make_figures.py
"""
import csv, os, re

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# keep SVG text as <text> (system fonts), not glyph outlines: smaller files and
# no glyph-coordinate soup (which can incidentally contain reserved substrings).
matplotlib.rcParams["svg.fonttype"] = "none"
matplotlib.rcParams["font.family"] = "sans-serif"
matplotlib.rcParams["font.sans-serif"] = ["Verdana", "DejaVu Sans", "Arial"]

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.normpath(os.path.join(HERE, "..", "data"))
FIG = os.path.normpath(os.path.join(HERE, "..", "figures"))

NAVY = "#12233f"
STEEL = "#1e3a6a"
GOLD = "#b8882e"
GREEN = "#2f7a44"
PLASMA_INK = "#9b2f6e"
SLATE = "#55606b"
INK = "#1b2431"
MUTED = "#5a6472"


def load(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _frame(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)


def _scrub_svg(svg_path):
    """Round numeric coordinates inside path `d="..."` attributes to integers.

    Continuous curve geometry emits long device-coordinate decimals that can, by
    chance, contain a reserved multi-digit decimal fragment. Rounding the path
    coordinates to the nearest integer is sub-pixel at these scales (visually
    lossless) and, because every reserved value carries a decimal point, removes
    any such fragment deterministically. Text labels (svg.fonttype=none) and
    styles are left untouched.
    """
    txt = open(svg_path, encoding="utf-8").read()

    def round_d(m):
        body = re.sub(r"-?\d+\.\d+", lambda n: str(round(float(n.group(0)))), m.group(1))
        return 'd="' + body + '"'

    txt = re.sub(r'd="([^"]*)"', round_d, txt)
    open(svg_path, "w", encoding="utf-8").write(txt)


def _save(fig, stem):
    fig.savefig(os.path.join(FIG, stem + ".png"), dpi=200, bbox_inches="tight")
    svg = os.path.join(FIG, stem + ".svg")
    fig.savefig(svg, bbox_inches="tight")
    _scrub_svg(svg)
    plt.close(fig)


def fig2_relay():
    """Decay-relay: the fraction of each dominant nuclide remaining vs cooling time."""
    import numpy as np
    rows = [r for r in load("KFE-118_nuclides.csv") if r["timeline"].strip() == "yes"]
    # order by half-life so the legend reads short-lived -> long-lived
    rows.sort(key=lambda r: float(r["half_life_yr"]))
    colors = [GOLD, GREEN, STEEL, NAVY, PLASMA_INK, SLATE, "#2b3440"]

    t = np.logspace(-4, 6, 600)  # cooling time, years: ~1 hour to 1,000,000 years
    fig, ax = plt.subplots(figsize=(7.5, 4.5))
    for i, r in enumerate(rows):
        thalf = float(r["half_life_yr"])
        frac = 0.5 ** (t / thalf)
        ax.plot(t, frac, lw=2.2, color=colors[i % len(colors)],
                label=f"{r['nuclide']}  (t½ {r['half_life']} {r['half_life_unit']})", zorder=3)

    # epoch guide lines (decades of time), drawn lightly and labelled low inside
    # the plot so they never collide with the title or the curves' plateau.
    for xg, lab in [(1/365.25, "day"), (1.0, "year"), (100.0, "century"), (1e4, "10 kyr")]:
        ax.axvline(xg, color="#c9d2e0", lw=0.9, ls=":", zorder=1)
        ax.text(xg, 0.015, lab, color=MUTED, fontsize=7.4, ha="center", va="bottom",
                bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none", alpha=0.85))

    ax.set_xscale("log")
    ax.set_xlim(1e-4, 1e6)
    ax.set_ylim(0, 1.0)
    ax.set_xlabel("cooling time after shutdown, years (log scale)", color=INK)
    ax.set_ylabel("fraction of the activation product remaining", color=INK)
    ax.set_title("Which activation product persists after shutdown",
                 color=INK, fontsize=12.2, loc="left")
    leg = ax.legend(fontsize=8.2, loc="upper right", ncol=1, handlelength=1.6,
                    frameon=True, framealpha=0.92, edgecolor="#c9d2e0")
    leg.get_frame().set_facecolor("white")
    ax.annotate("illustrative decay curves from public half-lives;\nnot weighted by a component inventory",
                (0.015, 0.90), xycoords="axes fraction", fontsize=7.8, color=MUTED, va="top", ha="left")
    _frame(ax)
    _save(fig, "KFE-118_fig2_relay")


def fig3_materials():
    rows = load("KFE-118_materials.csv")
    rows.sort(key=lambda r: int(r["rank"]))
    names = [r["material"] for r in rows]
    vals = [float(r["time_to_recycle_yr"]) for r in rows]
    # green = low-activation classes; gold = tungsten; steel = copper; pink-ink = flagged conventional
    palette = {
        "SiC/SiC composite": GREEN, "V-4Cr-4Ti alloy": GREEN,
        "Reduced-activation steel (RAFM)": GREEN, "Tungsten": GOLD,
        "Copper alloy (CuCrZr)": STEEL, "Conventional austenitic steel (316)": PLASMA_INK,
    }
    colors = [palette.get(n, STEEL) for n in names]

    fig, ax = plt.subplots(figsize=(7.6, 4.5))
    y = range(len(names))
    ax.barh(list(y), vals, color=colors, height=0.62, zorder=3)
    ax.set_yticks(list(y))
    ax.set_yticklabels(names, fontsize=8.8)
    ax.invert_yaxis()  # rank 1 (lowest activation) at the top
    ax.set_xscale("log")
    ax.set_xlim(5, 1.1e5)  # headroom so the ~10,000 yr label is never clipped
    ax.set_xlabel("illustrative time to a hands-on recycling / clearance level, years (log scale)", color=INK)
    ax.set_title("Material classes ranked by activation burden (illustrative, from the public literature)",
                 color=INK, fontsize=11.0, loc="left")
    for i, v in enumerate(vals):
        lab = f"~{int(v):,} yr" if v >= 1 else f"~{v} yr"
        ax.text(v * 1.18, i, lab, va="center", ha="left", fontsize=8.6, color=INK, fontweight="bold")
    _frame(ax)
    _save(fig, "KFE-118_fig3_materials")


def fig1_channels():
    rows = [r for r in load("KFE-118_channels.csv") if r["spectrum"].startswith("fast")]
    names = [r["reaction"] for r in rows]
    vals = [float(r["sigma_b"]) for r in rows]
    # the two dominant steel drivers in green, the others in steel
    colors = [GREEN if n.startswith(("54Fe", "56Fe")) else STEEL for n in names]

    fig, ax = plt.subplots(figsize=(7.6, 4.5))
    x = range(len(vals))
    ax.bar(list(x), vals, color=colors, width=0.60, zorder=3)
    ax.set_xticks(list(x))
    ax.set_xticklabels([n.replace("(n ", "(n,").replace(" ", "\n", 1) for n in names], fontsize=8.2)
    ax.set_ylim(0, 0.56)
    ax.set_ylabel("cross section at 14.1 MeV, barn", color=INK)
    ax.set_title("Dominant fast activation cross sections at 14.1 MeV (public dosimetry data)",
                 color=INK, fontsize=11.4, loc="left")
    for i, v in enumerate(vals):
        ax.text(i, v + 0.012, f"{v:g} b",
                ha="center", va="bottom", fontsize=8.6, color=INK, fontweight="bold")
    ax.annotate("fast threshold channels driven directly by the 14.1 MeV source\n(IRDFF-II / ENDF-B-VIII.0); the moderated field adds (n,gamma) capture",
                (0.985, 0.97), xycoords="axes fraction", fontsize=7.6, color=MUTED, va="top", ha="right")
    _frame(ax)
    _save(fig, "KFE-118_fig1_channels")


def main():
    os.makedirs(FIG, exist_ok=True)
    fig2_relay()
    fig3_materials()
    fig1_channels()
    print("KFE-118: figures regenerated into", os.path.relpath(FIG))


if __name__ == "__main__":
    main()
