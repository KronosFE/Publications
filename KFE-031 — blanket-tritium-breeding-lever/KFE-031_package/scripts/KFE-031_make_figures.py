#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-031 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-031_fig1_lever.{png,svg}      from  KFE-031_lever.csv
  Figure 2  KFE-031_fig2_coverage.{png,svg}   from  KFE-031_coverage.csv
  Figure 3  KFE-031_fig3_surplus.{png,svg}    from  KFE-031_surplus.csv

Brand palette only: Kronos navy, gold, plasma-pink accent. No gradients / glows / teal.
Only dependency: matplotlib.

Run:  python3 KFE-031_make_figures.py
"""
import csv, os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.normpath(os.path.join(HERE, "..", "data"))
FIG = os.path.normpath(os.path.join(HERE, "..", "figures"))

NAVY = "#12233f"
STEEL = "#1e3a6a"
GOLD = "#b8882e"
PLASMA = "#F24FAA"
PLASMA_INK = "#9b2f6e"
INK = "#1b2431"
MUTED = "#5a6472"
LINE = "#9aa6b6"

N_BURN = 4.769  # kg-T per full-power year (frozen burn rate)


def load(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def fig1_lever():
    rows = load("KFE-031_lever.csv")
    recipes = [r for r in rows if r["kind"] == "recipe"]
    band = [float(r["tbr_1d"]) for r in rows if r["kind"] == "band"]
    labels = [r["recipe"] for r in recipes]
    vals = [float(r["tbr_1d"]) for r in recipes]
    # bare = consumer (gold-warn); literal/solid-Be = steel; advanced ceiling = plasma accent
    colors = [GOLD, STEEL, STEEL, STEEL, PLASMA]

    fig, ax = plt.subplots(figsize=(7.4, 3.9))
    x = list(range(len(vals)))
    ax.bar(x, vals, width=0.62, color=colors[:len(vals)], zorder=3)
    for xi, v in zip(x, vals):
        ax.text(xi, v + 0.02, f"{v:.3f}".rstrip("0").rstrip(".") if v != 0.86 else "0.86",
                ha="center", va="bottom", fontsize=9.5, color=INK, fontweight="bold")
    # self-sufficiency window 1.05 - 1.10 and the unity line
    ax.axhspan(band[0], band[1], color=PLASMA, alpha=0.10, zorder=1)
    ax.axhline(1.0, color=LINE, lw=1.2, ls="--", zorder=2)
    ax.text(len(vals) - 0.5, 1.005, "unity (breakeven)", ha="right", va="bottom",
            fontsize=8.2, color=MUTED)
    ax.text(0.02, (band[0] + band[1]) / 2, "self-sufficiency window 1.05-1.10",
            fontsize=8.4, color=PLASMA_INK, va="center")

    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=8.4, rotation=12, ha="right")
    ax.set_ylim(0, 1.6)
    ax.set_ylabel("one-dimensional net TBR", fontsize=9.5, color=MUTED)
    ax.set_title("The blanket breeding lever (one-dimensional net TBR, ENDF/B-VIII.0)",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.text(0, -0.42, "The lever rises with the beryllium (n,2n) multiplier setting (BR-L2-A7); the advanced ceiling 1.420 (BR-L2-A7u) is verified across twelve configurations.",
            fontsize=7.4, color=MUTED, transform=ax.get_xaxis_transform())
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-031_fig1_lever.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-031_fig1_lever.svg"))
    plt.close(fig)


def fig2_coverage():
    rows = load("KFE-031_coverage.csv")
    labels = [r["recipe"] for r in rows]
    tbr1d = [float(r["tbr_1d"]) for r in rows]
    at087 = [float(r["net_at_fcov087"]) for r in rows]
    cross = [float(r["fcov_for_tbr105"]) for r in rows]
    colors = [GOLD, STEEL, PLASMA]

    fig, ax = plt.subplots(figsize=(7.2, 3.9))
    fcov = [i / 100.0 for i in range(40, 101)]
    for lab, t1, c in zip(labels, tbr1d, colors):
        ax.plot(fcov, [f * t1 for f in fcov], "-", color=c, lw=2.2, zorder=3, label=lab)
    # self-sufficiency line 1.05
    ax.axhline(1.05, color=LINE, lw=1.3, ls="--", zorder=2)
    ax.text(0.40, 1.07, "self-sufficiency 1.05", fontsize=8.4, color=MUTED)
    # nominal coverage marker 0.87
    ax.axvline(0.87, color="#c9d2e0", lw=1.1, ls=":", zorder=1)
    ax.text(0.872, 0.46, "nominal f_cov = 0.87", fontsize=8.2, color=MUTED, rotation=90, va="bottom")
    for t1, a087, cr, c in zip(tbr1d, at087, cross, colors):
        ax.plot([0.87], [a087], "s", ms=8, color=c, zorder=5)
        ax.text(0.885, a087, f"{a087:g}", fontsize=8.2, color=c, va="center")
        if cr <= 1.0:
            ax.plot([cr], [1.05], "o", ms=8, mfc="white", mec=c, mew=1.8, zorder=6)
            ax.text(cr, 1.08, f"{cr:g}", fontsize=8.0, color=c, ha="center")

    ax.set_xlim(0.4, 1.0)
    ax.set_ylim(0.4, 1.5)
    ax.set_xlabel("breeding coverage fraction  f_cov", fontsize=9.5, color=MUTED)
    ax.set_ylabel("device-integrated net TBR", fontsize=9.5, color=MUTED)
    ax.set_title("Coverage scaling and the honest self-sufficiency crossing (H-C1)",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.legend(loc="upper left", fontsize=8.2, frameon=False)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-031_fig2_coverage.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-031_fig2_coverage.svg"))
    plt.close(fig)


def fig3_surplus():
    rows = load("KFE-031_surplus.csv")
    pts = [(float(r["net_tbr"]), float(r["surplus_kgT_fpy"]), r["regime"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.2, 3.9))
    # the surplus law S = (TBR - 1) * N_burn
    xs = [0.7 + 0.01 * i for i in range(0, 121)]
    ax.plot(xs, [(t - 1.0) * N_BURN for t in xs], "-", color=STEEL, lw=2.4, zorder=3,
            label=r"$S=(\mathrm{TBR}-1)\,\dot N_{\rm burn}$,  $\dot N_{\rm burn}$ = 4.769 kg-T/fpy")
    ax.axhline(0.0, color=LINE, lw=1.2, ls="--", zorder=2)
    ax.axhspan(-2.0, 0.0, color=GOLD, alpha=0.06, zorder=0)
    ax.axhspan(0.0, 4.5, color=PLASMA, alpha=0.05, zorder=0)
    ax.text(0.73, -0.9, "consumer  (S < 0)", fontsize=8.6, color=GOLD)
    ax.text(0.73, 3.2, "exporter  (S > 0)", fontsize=8.6, color=PLASMA_INK)

    for t, s, regime in pts:
        is_ceiling = "advanced" in regime
        is_consumer = s < 0
        col = PLASMA if is_ceiling else (GOLD if is_consumer else STEEL)
        mk = "*" if is_ceiling else ("v" if is_consumer else "o")
        ms = 17 if is_ceiling else 8
        ax.plot([t], [s], mk, ms=ms, color=col, zorder=6)
        ax.annotate(f"{t:g} -> {s:+.3g}", (t, s), textcoords="offset points",
                    xytext=(6, 6 if s >= 0 else -12), fontsize=7.8, color=col)
    # four-unit fleet export band 3.6 - 4.5
    ax.axhspan(3.6, 4.5, xmin=0.0, xmax=1.0, color=PLASMA, alpha=0.12, zorder=1)
    ax.text(1.62, 4.05, "four-unit fleet export band 3.6-4.5 kg-T/fpy", fontsize=8.0,
            color=PLASMA_INK, ha="right", va="center")

    ax.set_xlim(0.7, 1.9)
    ax.set_ylim(-2.0, 4.6)
    ax.set_xlabel("net tritium breeding ratio  TBR", fontsize=9.5, color=MUTED)
    ax.set_ylabel(r"per-unit surplus  $S$  (kg-T/fpy)", fontsize=9.5, color=MUTED)
    ax.set_title("From lever to surplus: the consumer-to-exporter transition (BR-L1-A6, BR-OUT-1)",
                 fontsize=10.5, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.legend(loc="lower right", fontsize=8.0, frameon=False)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-031_fig3_surplus.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-031_fig3_surplus.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_lever()
    fig2_coverage()
    fig3_surplus()
    print("KFE-031 figures regenerated into ../figures/ (png + svg).")
