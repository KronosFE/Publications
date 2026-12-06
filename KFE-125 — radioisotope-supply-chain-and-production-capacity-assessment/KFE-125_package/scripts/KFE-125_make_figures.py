#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-125 figure generator (Dec 2026 Edition).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-125_fig1_energymap.{png,svg}     from  KFE-125_energy_map.csv
  Figure 2  KFE-125_fig2_modalities.{png,svg}    from  KFE-125_modalities.csv
  Figure 3  KFE-125_fig3_suitability.{png,svg}   from  KFE-125_suitability.csv

All inputs are established public nuclear data (ENDF/B-VIII.0, IRDFF-II, the NNDC/DDEP
decay evaluations) or public supply context from the open OECD/NEA and National Academies
reviews. The comparison and the suitability reading are QUALITATIVE: they compare the
character of each modality, not any capacity. No internal supply-chain, production-capacity,
cost, or market figure is used anywhere.

Brand palette only: Kronos navy, steel, gold/ochre, a green for the favourable value,
plasma-pink accent. No gradients / glows / teal. Only dependency: matplotlib.

Run:  python3 KFE-125_make_figures.py
"""
import csv, os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyBboxPatch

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
GREEN2 = "#3f8a54"
PLASMA = "#F24FAA"
PLASMA_INK = "#9b2f6e"
INK = "#1b2431"
MUTED = "#5a6472"
LINE = "#9aa6b6"

# cell semantic palette (fill, edge, ink)
PAL = {
    "good": ("#eef3ec", "#bcd8c2", "#2f6b43"),
    "part": ("#fff6e6", "#d9b45e", "#8a6414"),
    "limit": ("#fdeef7", "#F24FAA", "#9b2f6e"),
    "na": ("#e7ecf4", "#9aa6b6", "#5a6472"),
    "warn": ("#fbeadf", "#d98a73", "#9a4b32"),
}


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


def fig1_energymap():
    import math
    rows = load("KFE-125_energy_map.csv")
    fig, ax = plt.subplots(figsize=(7.60, 3.70))
    # log energy axis, eV
    lo, hi = 1e-2, 1e8
    ax.set_xscale("log")
    ax.set_xlim(lo, hi)
    ax.set_ylim(0, 1)
    ax.set_yticks([])
    ax.set_xlabel("neutron energy (eV, log scale)", color=INK)
    ax.set_title("A fusion source lives where a reactor has no neutrons",
                 color=INK, fontsize=12.5, loc="left")
    # reactor zone shading (thermal, left)
    ax.axvspan(lo, 1.0, color="#e7ecf4", alpha=0.85, zorder=0)
    ax.text(3e-2, 0.90, "thermal reactors", color=STEEL, fontsize=9.2, fontweight="bold", va="center")
    ax.text(3e-2, 0.80, "(n,$\\gamma$) capture + fission", color=MUTED, fontsize=8.4, va="center")
    # thermal marker 0.025 eV
    ax.plot([0.025], [0.5], "o", color=STEEL, ms=11, zorder=4)
    ax.annotate("thermal\n0.025 eV", (0.025, 0.5), xytext=(0.025, 0.24),
                ha="center", fontsize=8.2, color=STEEL,
                arrowprops=dict(arrowstyle="-", color=STEEL, lw=0.9))
    # fast threshold window 9 MeV .. 20 MeV
    ax.axvspan(9e6, 2e7, color="#eef3ec", alpha=0.95, zorder=0)
    ax.text(1.05e7, 0.90, "fast threshold window", color=GREEN, fontsize=9.0,
            fontweight="bold", va="center", ha="center")
    ax.text(1.05e7, 0.80, "(n,2n) (n,p) (n,$\\alpha$)  $\\geq$ 9 MeV", color=GREEN,
            fontsize=8.0, va="center", ha="center")
    # DT line 14.1 MeV
    ax.axvline(1.41e7, color=PLASMA, lw=1.6, ls="--", zorder=3)
    ax.plot([1.41e7], [0.5], "o", color=GREEN, ms=11, zorder=4)
    ax.annotate("DT 14.1 MeV\n100Mo(n,2n) $\\approx$ 1.5 b", (1.41e7, 0.5), xytext=(1.3e6, 0.30),
                ha="center", fontsize=8.2, color=PLASMA_INK,
                arrowprops=dict(arrowstyle="->", color=PLASMA_INK, lw=1.0))
    # the gap
    ax.annotate("", xy=(5e6, 0.5), xytext=(0.08, 0.5),
                arrowprops=dict(arrowstyle="-", color=LINE, lw=1.0, ls=(0, (2, 4))))
    ax.text(6e2, 0.56, "no reactor neutrons here at useful intensity", color="#7a828e",
            fontsize=8.0, ha="center")
    _frame(ax)
    ax.spines["left"].set_visible(False)
    fig.tight_layout()
    _save(fig, "KFE-125_fig1_energymap")


def fig2_modalities():
    rows = load("KFE-125_modalities.csv")
    cols = ["fission-free", "no HEU", "spectrum", "specific activity", "prolif. / waste"]

    def cell(mod, col):
        """return (text, semantic-class) for a cell."""
        ff = mod["fission_free"].strip()
        heu = mod["heu"].strip()
        spec = mod["spectrum"].strip()
        sa = mod["specific_activity"].strip()
        pw = mod["prolif_waste"].strip()
        if col == "fission-free":
            return ("yes", "good") if ff == "yes" else ("no", "warn")
        if col == "no HEU":
            return ("yes", "good") if heu == "no" else ("HEU legacy", "limit")
        if col == "spectrum":
            if spec.startswith("thermal"):
                return ("thermal", "na")
            if spec.startswith("fast"):
                return ("fast 14 MeV", "good")
            if spec.startswith("charged"):
                return ("charged", "part")
            if spec.startswith("photon"):
                return ("photon", "part")
            return (spec, "na")
        if col == "specific activity":
            if sa.startswith("no-carrier"):
                return ("no-carrier-added", "good")
            if sa.startswith("direct"):
                return ("direct, local", "part")
            if "very low" in sa:
                return ("very low", "limit")
            return ("carrier-added", "limit")
        if col == "prolif. / waste":
            return ("high", "warn") if pw == "high" else ("low", "good")
        return ("", "na")

    nrow, ncol = len(rows), len(cols)
    fig, ax = plt.subplots(figsize=(8.70, 4.40))
    ax.set_xlim(0, ncol + 2.4)
    ax.set_ylim(0, nrow + 1.5)
    ax.axis("off")
    ax.set_title("A qualitative comparison of production modalities",
                 color=INK, fontsize=12.5, loc="left", x=0.0, y=1.02)
    ax.text(0.0, nrow + 1.08, "favourable (green)   partial (gold)   honest limit (pink)   not applicable (grey)",
            fontsize=8.4, color=MUTED)
    # column headers
    for j, c in enumerate(cols):
        ax.text(2.4 + j + 0.5, nrow + 0.55, c, ha="center", va="center",
                fontsize=8.6, color=MUTED, fontweight="bold")
    # rows top -> bottom
    for i, mod in enumerate(rows):
        y = nrow - 1 - i
        is_fusion = mod["modality"].startswith("fusion")
        name = mod["modality"]
        rx = mod["reaction"]
        # row label block
        if is_fusion:
            ax.add_patch(Rectangle((0.02, y + 0.06), 2.34, 0.88, facecolor="#fbf2f8",
                                   edgecolor="#f3c9df", lw=1.0, zorder=1))
        ax.text(0.12, y + 0.62, name, fontsize=8.8, color=(PLASMA_INK if is_fusion else STEEL),
                fontweight="bold", va="center")
        ax.text(0.12, y + 0.30, rx, fontsize=7.4, color=(PLASMA_INK if is_fusion else MUTED), va="center")
        for j, c in enumerate(cols):
            txt, cls = cell(mod, c)
            fc, ec, ik = PAL[cls]
            x = 2.4 + j
            ax.add_patch(FancyBboxPatch((x + 0.06, y + 0.12), 0.88, 0.76,
                                        boxstyle="round,pad=0.0,rounding_size=0.06",
                                        facecolor=fc, edgecolor=ec, lw=1.0, zorder=2))
            ax.text(x + 0.5, y + 0.5, txt, ha="center", va="center", fontsize=7.7,
                    color=ik, zorder=3, wrap=True)
    ax.text(0.0, -0.25, "Qualitative, from public attributes of each modality; it compares character, not capacity. "
                        "No throughput, cost or siting is implied.",
            fontsize=7.8, color=MUTED)
    fig.tight_layout()
    _save(fig, "KFE-125_fig2_modalities")


def fig3_suitability():
    rows = load("KFE-125_suitability.csv")
    labels = [r["reaction_class"] for r in rows]
    scores = [float(r["score_qualitative"]) for r in rows]
    words = [r["suitability"].replace("-", " ") for r in rows]

    def barcolor(w):
        if w == "high":
            return GREEN
        if w == "moderate":
            return GOLD
        if w == "low":
            return "#c7d0de"
        return "#c7d0de"

    colors = [barcolor(w) for w in words]
    fig, ax = plt.subplots(figsize=(7.80, 3.70))
    y = list(range(len(labels)))[::-1]  # first row at top
    ax.barh(y, scores, height=0.56, color=colors, zorder=3)
    for yi, s, w, lab in zip(y, scores, words, labels):
        # value word just past the bar end, or just inside for the tiny fission bar
        if s >= 0.12:
            ax.text(min(s - 0.02, 0.98), yi, w, ha="right", va="center",
                    fontsize=8.6, color=("#ffffff" if w in ("high", "moderate") else MUTED),
                    fontweight="bold", zorder=4)
        else:
            ax.text(s + 0.02, yi, "not applicable", ha="left", va="center",
                    fontsize=8.6, color=MUTED, zorder=4)
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=10, color=STEEL, fontweight="bold")
    ax.set_xlim(0, 1.05)
    ax.set_xticks([0, 0.33, 0.63, 0.96])
    ax.set_xticklabels(["none", "low", "moderate", "high"], fontsize=8.4, color=MUTED)
    ax.set_xlabel("qualitative suitability of a 14 MeV source (not a quantitative score)", color=INK)
    ax.set_title("How well a 14 MeV source suits each reaction class",
                 color=INK, fontsize=12.0, loc="left")
    for gx in (0.33, 0.63, 0.96):
        ax.axvline(gx, color="#c9d2e0", lw=1.0, zorder=1)
    _frame(ax)
    fig.tight_layout()
    _save(fig, "KFE-125_fig3_suitability")


def main():
    os.makedirs(FIG, exist_ok=True)
    fig1_energymap()
    fig2_modalities()
    fig3_suitability()
    print("KFE-125: figures regenerated into", os.path.relpath(FIG))


if __name__ == "__main__":
    main()
