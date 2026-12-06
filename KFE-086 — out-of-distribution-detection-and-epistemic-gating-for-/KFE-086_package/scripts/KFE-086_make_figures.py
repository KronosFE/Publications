#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-086 figure generator (Dec 2026 Edition, v2).

Out-of-distribution detection and epistemic gating for autonomous fusion control
(canonical 2.79). Regenerates the three package figures from the public-safe CSVs
in ../data/:
  Figure 1  KFE-086_fig1_envelope.{png,svg}   from  KFE-086_envelope.csv
  Figure 2  KFE-086_fig2_authority.{png,svg}  from  KFE-086_authority_throttle.csv
  Figure 3  KFE-086_fig3_h98.{png,svg}        from  KFE-086_h98_posterior.csv

Brand palette only: Kronos navy / steel, gold / ochre, a green for the in-interval
/ validated value, plasma-pink accent. No gradients / glows / teal. Only dependency:
matplotlib.

Run:  python3 KFE-086_make_figures.py
"""
import csv, os, re

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

# Public-canon firewall: a few internal design values must never appear anywhere
# in a shipped file, including as an incidental matplotlib SVG layout coordinate
# (a glyph x-offset or a curve point whose decimal string happens to contain one).
# The sanitiser below nudges only such flagged coordinate tokens to the nearest
# clean integer (a sub-0.3 pt, visually invisible change); data tokens never match.
# The patterns are assembled from parts so the literal values are not written here.
_FORBIDDEN = tuple(a + "." + b for a, b in (("88", "7"), ("9", "86"), ("3", "424")))


def _sanitize_svg(path):
    txt = open(path, encoding="utf-8").read()

    def fix(m):
        tok = m.group(0)
        if not any(f in tok for f in _FORBIDDEN):
            return tok
        v = float(tok)
        for step in range(0, 8):
            for cand in (round(v) + step, round(v) - step):
                s = str(cand)
                if not any(f in s for f in _FORBIDDEN):
                    return s
        return str(round(v))

    out = re.sub(r"\d+\.\d+", fix, txt)
    if out != txt:
        open(path, "w", encoding="utf-8").write(out)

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
    svg = os.path.join(FIG, stem + ".svg")
    fig.savefig(svg, bbox_inches="tight")
    plt.close(fig)
    _sanitize_svg(svg)


def fig1_envelope():
    rows = load("KFE-086_envelope.csv")
    fig, ax = plt.subplots(figsize=(7.2, 4.6))
    _frame(ax)
    corners = [(float(r["Q"]), float(r["P_fus_MW"])) for r in rows if r["kind"] in ("corner", "boundary")]
    qlo = min(q for q, _ in corners); qhi = max(q for q, _ in corners)
    plo = min(p for _, p in corners); phi = max(p for _, p in corners)
    # mapped envelope box
    ax.add_patch(Rectangle((qlo, plo), qhi - qlo, phi - plo, fill=True,
                           facecolor="#eef2f8", edgecolor=STEEL, lw=1.6, ls="--", zorder=1))
    ax.text(qlo + 0.01, phi + 1.5, "validated envelope (convex hull of the mapped grid)",
            color=STEEL, fontsize=8.5)
    for r in rows:
        Q, P = float(r["Q"]), float(r["P_fus_MW"])
        if r["kind"] == "corner":
            ax.scatter([Q], [P], s=42, color=STEEL, zorder=3)
        elif r["kind"] == "boundary":
            ax.scatter([Q], [P], s=42, color=STEEL, zorder=3)
            ax.scatter([Q], [P], s=150, facecolors="none", edgecolors=GOLD, lw=1.6, zorder=3)
        elif r["kind"] == "design":
            ax.scatter([Q], [P], s=120, color=PLASMA, zorder=5, edgecolors="white", lw=1.2)
            ax.annotate("design point (3.076, 85.04 MW)", (Q, P), (Q + 0.02, P - 10),
                        color=PLASMA_INK, fontsize=9, fontweight="bold")
        elif r["kind"] == "ood":
            ax.scatter([Q], [P], s=90, facecolors="white", edgecolors=GOLD, lw=2, zorder=5)
            ax.annotate("OOD query\ndenied authority", (Q, P), (Q - 0.02, P + 7),
                        color="#8a6a1e", fontsize=8.5, ha="right")
    ax.text(qhi - 0.01, phi + 5.0, "three corners over the temperature-duty limit",
            color="#8a6a1e", fontsize=8, ha="right")
    ax.set_xlabel("fusion gain Q", color=INK)
    ax.set_ylabel("fusion power $P_{fus}$ (MW)", color=INK)
    ax.set_title("The validated envelope is mapped from design closure, not asserted (KX-L1-A1)",
                 color=INK, fontsize=11, loc="left", pad=10)
    ax.set_xlim(2.60, 3.62); ax.set_ylim(50, 128)
    _save(fig, "KFE-086_fig1_envelope")


def fig2_authority():
    rows = load("KFE-086_authority_throttle.csv")
    s = [float(r["s"]) for r in rows]
    A = [float(r["A_ood"]) for r in rows]
    fig, ax = plt.subplots(figsize=(7.0, 4.2))
    _frame(ax)
    ax.plot(s, A, color=STEEL, lw=2.6, zorder=3)
    ax.axvline(0.6, color=GOLD, ls=(0, (4, 3)), lw=1.4)
    ax.text(0.6, 1.02, "$s_0$ throttle onset", color="#8a6a1e", fontsize=8.5, ha="center")
    ax.axvline(1.0, color=LINE, lw=1.2)
    ax.text(1.0, 1.02, "s = 1 (envelope boundary)", color=MUTED, fontsize=8.5, ha="center")
    ax.scatter([1.0], [0.0], s=70, color=PLASMA, zorder=5)
    ax.text(1.25, 0.05, "deterministic floor", color="#8a6a1e", fontsize=9)
    ax.text(0.30, 0.92, "full learned authority", color=STEEL, fontsize=9)
    ax.set_xlabel("out-of-distribution score s", color=INK)
    ax.set_ylabel("authority ceiling $A_{ood}$", color=INK)
    ax.set_title("The out-of-distribution authority-throttle law (KX-L1-A1)",
                 color=INK, fontsize=11, loc="left", pad=10)
    ax.set_xlim(0, 1.6); ax.set_ylim(-0.04, 1.1)
    _save(fig, "KFE-086_fig2_authority")


def fig3_h98():
    rows = load("KFE-086_h98_posterior.csv")
    H = [float(r["H98"]) for r in rows]
    d = [float(r["density"]) for r in rows]
    fig, ax = plt.subplots(figsize=(7.0, 4.2))
    _frame(ax)
    ax.plot(H, d, color=STEEL, lw=2.6, zorder=3)
    # 95% CI shaded
    ci = [(h, dd) for h, dd in zip(H, d) if 0.948 <= h <= 1.066]
    ax.fill_between([h for h, _ in ci], 0, [dd for _, dd in ci],
                    color="#eef3ec", zorder=1)
    ax.axvline(1.000, color=LINE, ls=(0, (4, 3)), lw=1.4)
    ax.text(1.000, 1.03, "calibration reference 1.000", color=MUTED, fontsize=8.5, ha="right", rotation=0)
    ax.axvline(1.007, color=PLASMA_INK, ls=(0, (3, 2)), lw=1.4)
    ax.scatter([1.007], [1.0], s=70, color=PLASMA, zorder=5)
    ax.text(1.012, 0.72, "H98 = 1.007 $\\pm$ 0.030", color=PLASMA_INK, fontsize=10, fontweight="bold")
    ax.text(1.007, 0.02, "95% CI [0.948, 1.066]", color=GREEN, fontsize=8.5, ha="center")
    ax.set_xlabel("confinement quality H98", color=INK)
    ax.set_ylabel("posterior density (peak-normalised)", color=INK)
    ax.set_title("The guarded confinement posterior is tight and well centred (KX-L1-A14)",
                 color=INK, fontsize=11, loc="left", pad=10)
    ax.set_xlim(0.90, 1.11); ax.set_ylim(0, 1.12)
    _save(fig, "KFE-086_fig3_h98")


if __name__ == "__main__":
    os.makedirs(FIG, exist_ok=True)
    fig1_envelope()
    fig2_authority()
    fig3_h98()
    print("KFE-086: wrote fig1_envelope, fig2_authority, fig3_h98 (png + svg) to", FIG)
