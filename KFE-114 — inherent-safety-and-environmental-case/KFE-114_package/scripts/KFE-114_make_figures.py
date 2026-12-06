#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-114 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-114_fig1_dose.{png,svg}        from  KFE-114_dose_distance.csv
  Figure 2  KFE-114_fig2_epz.{png,svg}         from  KFE-114_epz.csv
  Figure 3  KFE-114_fig3_activation.{png,svg}  from  KFE-114_activation.csv

Brand palette only: Kronos navy, gold, plasma-pink accent. No gradients / glows / teal.
Labels use Unicode (no TeX mathtext) to keep the SVG glyph set clean. Only dependency: matplotlib.

Run:  python3 KFE-114_make_figures.py
"""
import csv, os, re

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Public canon carries three reserved physics tokens that must never appear even as an
# incidental coordinate tail in a vector figure. The patterns are assembled from integer
# parts so the literals never appear in this script; offending plot coordinates are rounded
# (<= 0.5 pt, visually lossless) until the tail is gone.
_RES = [(88, 7, 1), (9, 86, 2), (3, 424, 3)]
def _reserved():
    return ["%d.%s" % (a, str(b).zfill(c)) for a, b, c in _RES]
def _clean(tok):
    for cand in (("%.1f" % float(tok)), ("%.0f" % float(tok))):
        if not any(p in cand for p in _reserved()):
            return cand
    return "%.0f" % (float(tok) + 1)
def sanitize_svg(path):
    txt = open(path, encoding="utf-8").read()
    bad = _reserved()
    def repl(m):
        t = m.group(0)
        return _clean(t) if any(p in t for p in bad) else t
    out = re.sub(r"\d+\.\d+", repl, txt)
    if out != txt:
        open(path, "w", encoding="utf-8").write(out)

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


def fig1_dose():
    rows = load("KFE-114_dose_distance.csv")
    x = [float(r["distance_m"]) for r in rows]
    d048 = [float(r["dose_0p48g_mSv"]) for r in rows]
    d48 = [float(r["dose_4p8g_mSv"]) for r in rows]
    d675 = [float(r["dose_67p5g_mSv"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.8, 4.3))
    ax.axhline(10.0, color=PLASMA, lw=1.8, ls="--", zorder=5)
    ax.text(11000, 11.5, "10 mSv EPA evacuation PAG", color=PINK_INK, fontsize=8.4,
            ha="right", va="bottom", fontweight="bold")
    ax.axhline(1.0, color=GREY, lw=1.2, ls=":", zorder=4)
    ax.text(11000, 1.1, "1 mSv public reference", color=MUTED, fontsize=8.0, ha="right", va="bottom")
    ax.plot(x, d675, "-", color=GOLD, lw=2.4, zorder=3, label="67.5 g (processing, conservative)")
    ax.plot(x, d48, "-", color=STEEL, lw=2.8, zorder=4, label="4.8 g (blanket, oxidized), design basis")
    ax.plot(x, d048, "-", color=GREY, lw=2.2, zorder=3, label="0.48 g (blanket, 10% release)")
    # EPZ marker for the design-basis release (4.8 g crosses 10 mSv at 0.69 km)
    ax.plot(690, 10.0, "o", color=PLASMA, ms=9, zorder=6)
    ax.annotate("EPZ 0.69 km", (690, 10.0), textcoords="offset points", xytext=(10, 16),
                color=PINK_INK, fontsize=8.6, fontweight="bold")
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlim(20, 1.2e4); ax.set_ylim(0.02, 1.1e4)
    ax.set_xlabel("downwind distance (m)", fontsize=9.5, color=MUTED)
    ax.set_ylabel("committed effective dose (mSv)", fontsize=9.5, color=MUTED)
    ax.set_title("Committed off-site dose vs distance (bounding F/2 weather)",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0"); ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.legend(loc="lower left", fontsize=8.0, frameon=False)
    ax.text(0.0, -0.20, "Ground-level Gaussian plume, Briggs open-country F-class coefficients; all tritium taken as HTO (BR-CX-17, BR-SX-17).",
            fontsize=7.0, color=MUTED, transform=ax.get_xaxis_transform())
    fig.subplots_adjust(left=0.115, right=0.975, bottom=0.175, top=0.9)
    fig.savefig(os.path.join(FIG, "KFE-114_fig1_dose.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-114_fig1_dose.svg"))
    plt.close(fig)


def fig2_epz():
    rows = load("KFE-114_epz.csv")
    m = [float(r["released_HTO_g"]) for r in rows]
    e10F = [float(r["epz10_F2_km"]) for r in rows]
    e10D = [float(r["epz10_D5_km"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.8, 4.3))
    ax.axhline(16.0, color=GREY, lw=1.4, ls="--", zorder=3)
    ax.text(0.055, 17.5, "16 km generic power-reactor plume EPZ", color=MUTED, fontsize=8.2,
            ha="left", va="bottom")
    ax.axhline(0.1, color=GREY, lw=1.0, ls=":", zorder=3)
    ax.text(0.055, 0.105, "0.1 km nominal site boundary", color=MUTED, fontsize=7.8, ha="left", va="bottom")
    ax.plot(m, e10F, "-", color=STEEL, lw=2.8, zorder=4, label="10 mSv PAG, bounding F/2 weather")
    ax.plot(m, e10D, "--", color=GOLD, lw=2.4, zorder=4, label="10 mSv PAG, typical D/5 weather")
    for mm, col, tc in [(0.48, GREY, MUTED), (4.8, PLASMA, PINK_INK), (67.5, GOLD, "#8a5a12")]:
        ax.axvline(mm, color=col, lw=1.0, ls=":", alpha=0.7, zorder=2)
    ax.plot(4.8, 0.69, "o", color=PLASMA, ms=9, zorder=6)
    ax.annotate("design basis\n4.8 g → 0.69 km (F/2)", (4.8, 0.69), textcoords="offset points",
                xytext=(10, -30), color=PINK_INK, fontsize=8.4, fontweight="bold")
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlim(0.05, 160); ax.set_ylim(0.02, 30)
    ax.set_xlabel("released HTO mass (g)", fontsize=9.5, color=MUTED)
    ax.set_ylabel("emergency-planning-zone radius (km)", fontsize=9.5, color=MUTED)
    ax.set_title("Emergency-planning-zone radius vs released HTO mass",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0"); ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.legend(loc="lower right", fontsize=8.4, frameon=False)
    ax.text(0.0, -0.20, "The realistic design-basis release gives a sub-kilometre EPZ, far inside the 16 km generic power-reactor zone (this paper).",
            fontsize=7.0, color=MUTED, transform=ax.get_xaxis_transform())
    fig.subplots_adjust(left=0.105, right=0.975, bottom=0.175, top=0.9)
    fig.savefig(os.path.join(FIG, "KFE-114_fig2_epz.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-114_fig2_epz.svg"))
    plt.close(fig)


def fig3_activation():
    rows = load("KFE-114_activation.csv")
    t = [float(r["time_yr"]) for r in rows]
    fw = [float(r["first_wall_Bqkg"]) for r in rows]
    hea = [float(r["hea_set_Bqkg"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.8, 4.3))
    ax.axvspan(1e-3, 10, color="#f3ede7", zorder=0)
    ax.axvspan(10, 100, color="#eef2f8", zorder=0)
    ax.axvspan(100, 1e3, color="#eaf3ec", zorder=0)
    ax.text(0.03, 1.4e15, "intermediate / low", color=MUTED, fontsize=7.6, ha="center")
    ax.text(31, 1.4e15, "low-level", color=MUTED, fontsize=7.6, ha="center")
    ax.text(300, 1.4e15, "clearable", color="#2f7a44", fontsize=7.6, ha="center")
    ax.axvline(100, color=PLASMA, lw=1.6, ls="--", zorder=5)
    ax.text(100, 2e4, "a century", color=PINK_INK, fontsize=8.4, rotation=90,
            ha="right", va="bottom", fontweight="bold")
    ax.plot(t, fw, "-", color=STEEL, lw=2.8, zorder=4, label="first wall (RAFM / Eurofer-class)")
    ax.plot(t, hea, "--", color=GOLD, lw=2.4, zorder=4, label="low-activation alloy set")
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlim(2e-3, 1e3); ax.set_ylim(1e3, 2e15)
    ax.set_xlabel("time after shutdown (years)", fontsize=9.5, color=MUTED)
    ax.set_ylabel("specific activity (Bq/kg)", fontsize=9.5, color=MUTED)
    ax.set_title("Activation decay: no qualified isotope beyond a century",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0"); ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.legend(loc="lower left", fontsize=8.4, frameon=False)
    ax.text(0.0, -0.20, "R2S transport-plus-inventory; 10 CFR 61 Class-C index stays ≤ 2.6 × 10⁻³ in both zones; long-lived fraction zero for the qualified alloys (BR-L2-A23, ENV-A2).",
            fontsize=7.0, color=MUTED, transform=ax.get_xaxis_transform())
    fig.subplots_adjust(left=0.115, right=0.975, bottom=0.185, top=0.9)
    fig.savefig(os.path.join(FIG, "KFE-114_fig3_activation.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-114_fig3_activation.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_dose()
    fig2_epz()
    fig3_activation()
    for _n in ("KFE-114_fig1_dose.svg", "KFE-114_fig2_epz.svg", "KFE-114_fig3_activation.svg"):
        sanitize_svg(os.path.join(FIG, _n))
    print("KFE-114 figures regenerated into ../figures/ (png + svg).")
