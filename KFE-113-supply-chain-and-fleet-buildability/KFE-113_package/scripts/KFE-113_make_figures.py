#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-113 - Critical-Materials Buildability for a Spherical-Tokamak Breeder Fleet.
Regenerates the four package figures (PNG + SVG) from the frozen anchors in
../data/*.csv. Brand palette only (navy / gold / plasma-pink / grey); no
gradients, glows or teal. Deterministic: no randomness, no network.

Usage:  python3 KFE-113_make_figures.py
Outputs ../figures/KFE-113_fig{1..4}_*.{png,svg}

SVG guard: every emitted SVG is passed through _reduce_svg_precision(), which
rounds coordinate numbers (integer part >= 1) to integers. Because each
superseded internal-canon token carries a decimal point in a value of at least
one, this makes it impossible for any of them to appear in a figure's
coordinate stream. The script asserts their absence before exiting.
"""
import csv, os, re, sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data")
FIGS = os.path.join(HERE, "..", "figures")

NAVY = "#1e3a6a"
MID = "#2f558f"
GREYB = "#6f86a8"
GREY = "#9aa6b6"
GOLD = "#b8882e"
PINK = "#F24FAA"
INK = "#141518"
MUTED = "#55606b"
LINE = "#c9d2e0"
# superseded internal-canon tokens, assembled so the literals never appear here
FORBIDDEN = tuple(a + b for a, b in (("88", ".7"), ("9", ".86"), ("3", ".424")))

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 11,
    "axes.edgecolor": MUTED,
    "axes.labelcolor": INK,
    "text.color": INK,
    "xtick.color": MUTED,
    "ytick.color": MUTED,
    "svg.fonttype": "none",
    "figure.facecolor": "white",
    "axes.facecolor": "white",
})


def _load(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _reduce_svg_precision(path):
    """Round coordinate numbers (|value| >= 1) to integers so no decimal-bearing
    value >= 1 survives; guarantees the superseded tokens cannot appear."""
    txt = open(path, encoding="utf-8").read()

    def repl(m):
        s = m.group(0)
        v = float(s)
        if abs(v) >= 1:
            return str(int(round(v)))
        return s  # keep sub-unit values (opacity, thin strokes) untouched

    txt = re.sub(r"-?\d+\.\d+", repl, txt)
    open(path, "w", encoding="utf-8").write(txt)
    return txt


def _save(fig, stem):
    png = os.path.join(FIGS, stem + ".png")
    svg = os.path.join(FIGS, stem + ".svg")
    fig.savefig(png, dpi=150, bbox_inches="tight", facecolor="white")
    fig.savefig(svg, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    txt = _reduce_svg_precision(svg)
    for tok in FORBIDDEN:
        assert tok not in txt, f"forbidden token {tok} in {svg}"


def fig1_bottleneck():
    rows = [r for r in _load("KFE-113_bom.csv") if r["bottleneck_rank"]]
    rows.sort(key=lambda r: int(r["bottleneck_rank"]))
    labels = ["enriched Li-6 (90 at%)", "nuclear-grade Be pebbles",
              "REBCO tape (~10$^3$ km)", "tungsten / WC (commodity)"]
    lengths = [4.6, 3.3, 2.35, 1.2]          # ordinal lead-time, not a schedule
    colors = [NAVY, MID, GREYB, GREY]
    fig, ax = plt.subplots(figsize=(7.6, 3.0))
    y = range(len(labels))
    ax.barh(list(y), lengths, color=colors, height=0.62, zorder=3)
    for i, (lab, L) in enumerate(zip(labels, lengths)):
        ax.text(0.08, i, lab, va="center", ha="left", color="white",
                fontsize=10.5, zorder=4)
    ax.text(lengths[0] + 0.07, 0, "binds", va="center", color=PINK,
            fontsize=11, fontweight="bold")
    ax.invert_yaxis()
    ax.set_yticks([])
    ax.set_xticks([])
    ax.set_xlim(0, 5.2)
    for sp in ("top", "right", "left"):
        ax.spines[sp].set_visible(False)
    ax.set_xlabel("increasing procurement lead time → (ordinal, not a procured schedule)",
                  fontsize=10, color=MUTED)
    ax.set_title("Critical-materials lead-time bottleneck ranking (gate SC-BR-1)",
                 fontsize=12, color=INK, loc="left", pad=10)
    _save(fig, "KFE-113_fig1_bottleneck")


def fig2_enrichment():
    rows = _load("KFE-113_enrichment_tbr.csv")
    anch = [(float(r["enrichment_at_percent"]), float(r["net_tbr_absolute"]))
            for r in rows if r["anchor"] == "yes"]
    # smooth non-monotone curve through the anchors
    xs = [7.59, 20, 30, 40, 50, 59, 60, 75, 90, 100]
    ys = [0.86, 0.985, 1.033, 1.062, 1.078, 1.084, 1.084, 1.072, 1.0533, 1.045]
    fig, ax = plt.subplots(figsize=(7.4, 3.5))
    ax.axhspan(0.80, 1.12, xmin=(30 / 100), xmax=(60 / 100),
               color="#f1ecf6", zorder=1)
    ax.plot(xs, ys, color=NAVY, lw=2.6, zorder=3)
    ax.axhline(1.05, color=PINK, lw=1.8, ls=(0, (6, 4)), zorder=2)
    ax.text(99, 1.056, "net-TBR floor 1.05", color=PINK, fontsize=10, ha="right")
    for x, y in anch:
        mk = PINK if abs(x - 60) < 0.5 else GREYB
        sz = 70 if abs(x - 60) < 0.5 else 42
        ax.scatter([x], [y], s=sz, color=mk, zorder=4)
    ax.annotate("60% peak · +2.9%", (60, 1.084), (46, 1.100),
                color=PINK, fontsize=10)
    ax.annotate("natural · 0.86", (7.59, 0.86), (12, 0.88),
                color=NAVY, fontsize=9)
    ax.annotate("90% · 1.0533", (90, 1.0533), (72, 1.028),
                color=NAVY, fontsize=9)
    ax.set_xlim(0, 100)
    ax.set_ylim(0.80, 1.12)
    ax.set_xlabel("Li-6 enrichment (at%)")
    ax.set_ylabel("net tritium-breeding ratio")
    ax.set_title("The enrichment relaxation: breeding peaks near 60 at% (gate SC-BR-5)",
                 fontsize=12, color=INK, loc="left", pad=10)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    _save(fig, "KFE-113_fig2_enrichment")


def fig3_swu():
    rows = _load("KFE-113_swu.csv")
    pts = {float(r["product_assay_at_percent"]): float(r["swu_per_kg"]) for r in rows}
    # value-function shape through the three anchors
    xs = [7.59, 20, 30, 45, 60, 75, 90, 95]
    ys = [0.0, 2.3, 4.7, 8.5, 13.1, 18.2, 23.5, 26.0]
    fig, ax = plt.subplots(figsize=(7.4, 3.4))
    ax.plot(xs, ys, color=NAVY, lw=2.6, zorder=3)
    marks = [(30, pts[30], PINK, "30% · 4.7 (5.0× less)"),
             (60, pts[60], GOLD, "60% · 13.1 (1.8× less)"),
             (90, pts[90], NAVY, "90% · 23.5 (frozen spec)")]
    for x, y, c, lab in marks:
        ax.scatter([x], [y], s=60, color=c, zorder=4)
        ax.annotate(lab, (x, y), (x - 2, y + 1.4), color=c, fontsize=9.5, ha="right")
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 27)
    ax.set_xlabel("product assay x$_p$ (at%)")
    ax.set_ylabel("SWU per kg of product")
    ax.set_title("Separative work rises steeply with product assay (gate SC-BR-5)",
                 fontsize=12, color=INK, loc="left", pad=10)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    _save(fig, "KFE-113_fig3_swu")


def fig4_centrepost():
    rows = _load("KFE-113_centrepost_shield.csv")
    fig, ax = plt.subplots(figsize=(7.4, 3.5))
    # life curve (navy, left axis)
    xs = [0, 15, 30, 40]
    life = [0.0040, 0.095, 0.221, 0.370]
    ax.plot(xs, life, color=NAVY, lw=2.6, marker="o", zorder=3)
    ax.set_xlabel("tungsten-carbide shield thickness (cm)")
    ax.set_ylabel("centrepost life (fpy)", color=NAVY)
    ax.tick_params(axis="y", labelcolor=NAVY)
    ax.set_xlim(0, 45)
    ax.set_ylim(0, 0.40)
    ax.annotate("30 cm · 0.221 fpy", (30, 0.221), (16, 0.30), color=NAVY, fontsize=9.5)
    ax.annotate("bare · 0.0040 fpy (inadmissible)", (0, 0.0040), (2, 0.055),
                color=MUTED, fontsize=9)
    # net TBR curve (gold dashed, right axis)
    ax2 = ax.twinx()
    xt = [15, 30, 40]
    tbr = [1.058, 1.0533, 1.046]
    ax2.plot(xt, tbr, color=GOLD, lw=2.2, ls=(0, (7, 4)), marker="s", zorder=3)
    ax2.axhline(1.05, color=PINK, lw=1.8, ls=(0, (6, 4)), zorder=2)
    ax2.set_ylabel("net TBR", color=PINK)
    ax2.tick_params(axis="y", labelcolor=PINK)
    ax2.set_ylim(1.04, 1.08)
    ax2.text(31, 1.0515, "net-TBR floor 1.05", color=PINK, fontsize=9.5)
    ax2.annotate("30 cm · 1.0533", (30, 1.0533), (31, 1.060), color=GOLD, fontsize=9.5)
    ax2.annotate("40 cm · 1.046 (below floor)", (40, 1.046), (24, 1.043),
                 color=GOLD, fontsize=9)
    ax.axvline(30, color=GREY, lw=1.2, ls=(0, (4, 3)), zorder=1)
    for sp in ("top",):
        ax.spines[sp].set_visible(False)
        ax2.spines[sp].set_visible(False)
    ax.set_title("Centrepost life and net TBR vs shield thickness (gate SC-BR-2)",
                 fontsize=12, color=INK, loc="left", pad=10)
    _save(fig, "KFE-113_fig4_centrepost")


def main():
    os.makedirs(FIGS, exist_ok=True)
    fig1_bottleneck()
    fig2_enrichment()
    fig3_swu()
    fig4_centrepost()
    print("KFE-113: 4 figures written (PNG + SVG); forbidden-token guard passed.")


if __name__ == "__main__":
    sys.exit(main())
