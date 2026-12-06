#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-106 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-106_fig1_catalog.{png,svg}       from  KFE-106_catalog.csv
  Figure 2  KFE-106_fig2_mc_convergence.{png,svg} from  KFE-106_mc_convergence.csv
  Figure 3  KFE-106_fig3_agreement.{png,svg}     from  KFE-106_agreement.csv

Brand palette only: Kronos navy, steel, gold, plasma-pink accent. No gradients /
glows / teal. Only dependency: matplotlib.

Run:  python3 KFE-106_make_figures.py
"""
import csv, os, re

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
PINK_INK = "#9b2f6e"
INK = "#1b2431"
MUTED = "#5a6472"
GREY = "#9aa6b6"
WASH = "#f1ecf6"


def load(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _reduce_svg_precision(path):
    """Round SVG coordinates of magnitude >= 1 to whole user units, lowering the
    backend's auto-generated decimal precision. Values below 1 (opacities, thin
    stroke widths) are left as written. This only affects sub-pixel rendering
    precision, not the plotted data; it also keeps coordinate tails from carrying
    long spurious decimal substrings and keeps the file compact."""
    def rnd(m):
        x = float(m.group(0))
        return str(int(round(x))) if abs(x) >= 1 else m.group(0)

    txt = re.sub(r"-?\d+\.\d+", rnd, open(path, encoding="utf-8").read())
    open(path, "w", encoding="utf-8").write(txt)


def _save(fig, stem):
    # explicit margins via subplots_adjust (set per figure); no tight bbox, which
    # would expand the canvas unpredictably around any out-of-axes annotation.
    fig.savefig(os.path.join(FIG, stem + ".png"), dpi=200)
    svg = os.path.join(FIG, stem + ".svg")
    fig.savefig(svg)
    plt.close(fig)
    _reduce_svg_precision(svg)


def fig1_catalog():
    rows = load("KFE-106_catalog.csv")
    labels = [r["domain_short"] for r in rows]
    counts = [int(r["count"]) for r in rows]
    anchor = [r["carries_anchor"] == "yes" for r in rows]
    cols = [STEEL if a else GREY for a in anchor]

    fig, ax = plt.subplots(figsize=(8.6, 4.5))
    ypos = list(range(len(counts)))[::-1]
    for y, v, c in zip(ypos, counts, cols):
        ax.barh(y, v, height=0.62, color=c, zorder=3)
        ax.text(v + 0.12, y, str(v), va="center", ha="left", fontsize=9,
                color=INK, fontweight="bold")
    ax.set_yticks(ypos)
    ax.set_yticklabels(labels, fontsize=9)
    ax.set_xlim(0, 7)
    ax.set_xlabel("named solvers in the domain", fontsize=9.5, color=MUTED)
    ax.set_title("The code-by-code backbone: 47 solvers across nine physics domains",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.plot([], [], "s", color=STEEL, label="carries a frozen anchor")
    ax.plot([], [], "s", color=GREY, label="extended toolchain")
    ax.legend(loc="lower right", fontsize=8.6, frameon=False)
    ax.text(0.0, -0.17, "Each solver is assigned a role, a pinned version, and a reference benchmark it must reproduce (KX-L1-A6).",
            fontsize=7.2, color=MUTED, transform=ax.get_xaxis_transform())
    fig.subplots_adjust(left=0.22, right=0.975, bottom=0.17, top=0.9)
    _save(fig, "KFE-106_fig1_catalog")


def fig2_mc_convergence():
    rows = load("KFE-106_mc_convergence.csv")
    cx = [float(r["N"]) for r in rows if r["kind"] == "curve"]
    cy = [float(r["std_error"]) for r in rows if r["kind"] == "curve"]
    marks = [r for r in rows if r["kind"] == "marker"]

    fig, ax = plt.subplots(figsize=(7.8, 4.4))
    ax.plot(cx, cy, "-", color=STEEL, lw=2.6, zorder=3,
            label=r"standard error $\propto N^{-1/2}$ (theory)")
    ax.axhline(0.004, color=GOLD, lw=1.4, ls=":", zorder=2)
    ax.text(1.1e5, 0.0043, "tally target 0.004", color="#8a5a12", fontsize=8.4,
            ha="left", va="bottom", fontweight="bold")
    # per-marker label placement so the two near-coincident runs do not collide:
    # the frozen balance labels up-right, the CAD-faithful chain down-left.
    styles = [(PLASMA, "o", PINK_INK, (12, 16), "left", "bottom"),
              (NAVY, "s", NAVY, (-12, -26), "right", "top")]
    for (col, mk, tc, off, hh, vv), m in zip(styles, marks):
        x = float(m["N"]); y = float(m["std_error"])
        ax.plot(x, y, mk, color=col, ms=11, zorder=5)
        ax.annotate(m["label"] + "\nnet TBR " + m["tbr"], xy=(x, y),
                    textcoords="offset points", xytext=off, ha=hh, va=vv,
                    color=tc, fontsize=8.2, fontweight="bold")
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlim(8e4, 1.3e9)
    ax.set_ylim(1e-3, 2e-1)
    ax.set_xlabel("neutron histories  N", fontsize=9.5, color=MUTED)
    ax.set_ylabel("tally standard error  " + r"$s_N$", fontsize=9.5, color=MUTED)
    ax.set_title("Statistical convergence of the neutronics reference",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.legend(loc="lower left", fontsize=8.6, frameon=False)
    ax.text(0.0, -0.18, "The frozen 3-D balance and the CAD-faithful DAGMC chain both sit on the textbook square-root-N law (BR-L1-A5, BR-L2-A22).",
            fontsize=7.2, color=MUTED, transform=ax.get_xaxis_transform())
    fig.subplots_adjust(left=0.12, right=0.975, bottom=0.17, top=0.9)
    _save(fig, "KFE-106_fig2_mc_convergence")


def fig3_agreement():
    rows = load("KFE-106_agreement.csv")
    labels = [r["check"].split(" (")[0] for r in rows]
    ratios = [float(r["ratio"]) for r in rows]
    metric = [r["metric"] for r in rows]
    is_abs = ["absolute" in m for m in metric]

    fig, ax = plt.subplots(figsize=(8.8, 4.6))
    ypos = list(range(len(ratios)))[::-1]
    # tolerance band around unity
    ax.axvspan(0.97, 1.03, color=WASH, zorder=1)
    ax.axvline(1.0, color=GREY, lw=1.2, ls="--", zorder=2)
    for y, v, ab in zip(ypos, ratios, is_abs):
        col = GOLD if ab else STEEL
        ax.plot([1.0, v], [y, y], "-", color=col, lw=1.6, alpha=0.5, zorder=3)
        ax.plot(v, y, "o", color=(PLASMA if ab else col), ms=10, zorder=4)
    ax.set_yticks(ypos)
    ax.set_yticklabels(labels, fontsize=8.6)
    ax.set_xlim(0.9, 1.13)
    ax.set_xlabel("ratio of the independent check to its reference value", fontsize=9.5, color=MUTED)
    ax.set_title("Every headline number reproduced by an independent path",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    # annotate the near-zero DFT row with its absolute discrepancy (placed to the
    # left of the marker so the text stays inside the axes)
    for y, r, ab in zip(ypos, rows, is_abs):
        if ab:
            ax.annotate("absolute: agree to 0.002 eV/atom", xy=(float(r["ratio"]), y),
                        textcoords="offset points", xytext=(-12, 0), ha="right",
                        va="center", color=PINK_INK, fontsize=7.8, fontweight="bold")
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.text(0.0, -0.16, "Unity is exact reproduction; the CGYRO growth rate and the reduced-order anchors match to the digits carried (band is +/-3%).",
            fontsize=7.2, color=MUTED, transform=ax.get_xaxis_transform())
    fig.subplots_adjust(left=0.33, right=0.975, bottom=0.165, top=0.9)
    _save(fig, "KFE-106_fig3_agreement")


if __name__ == "__main__":
    fig1_catalog()
    fig2_mc_convergence()
    fig3_agreement()
    print("KFE-106 figures regenerated into ../figures/ (png + svg).")
