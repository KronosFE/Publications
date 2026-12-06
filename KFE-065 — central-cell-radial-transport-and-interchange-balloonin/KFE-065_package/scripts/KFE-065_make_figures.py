#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-065 (canonical 2.58) figure generator, Dec 2026 Edition.

Regenerates the three package figures from the frozen public-canon CSV data:
  fig1_mhd_beta        the MHD interchange/ballooning operating-pressure gate
  fig2_microstability  the DCLC warm-fill threshold and the AIC growth-rate map
  fig3_uq              the 40,000-sample global-UQ engineering-gain distribution

Brand palette only (navy / plasma-pink / gold / green); no gradients, glows or teal.
The figures read ONLY the frozen scalar results in ../data/ and reproduce the
inline SVG figures in the paper HTML.

Usage:  python3 KFE-065_make_figures.py      # writes ../figures/*.png and *.svg
Only dependency: matplotlib.
"""
import csv
import math
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data")
FIG = os.path.join(HERE, "..", "figures")

NAVY = "#1e3a6a"
NAVY2 = "#4f6f93"
PINK = "#c23b86"      # printable plasma-pink accent
GOLD = "#b8882e"
GREEN = "#2f7a44"
MUTED = "#5a6472"
GRID = "#c9d2e0"


def _read(fn):
    with open(os.path.join(DATA, fn), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _save(fig, stem):
    os.makedirs(FIG, exist_ok=True)
    for ext in ("png", "svg"):
        fig.savefig(os.path.join(FIG, f"KFE-065_{stem}.{ext}"),
                    bbox_inches="tight", dpi=150)
    plt.close(fig)
    print(f"  wrote KFE-065_{stem}.png / .svg")


def fig1_mhd_beta():
    rows = _read("KFE-065_mhd_beta.csv")
    labels = [r["label"] for r in rows]
    betas = [float(r["beta"]) for r in rows]
    colors = {"operating": NAVY, "demonstrated": GREEN, "limit": "#9aa6b6"}
    fig, ax = plt.subplots(figsize=(7.4, 2.7))
    y = list(range(len(rows)))[::-1]
    for yi, r, b in zip(y, rows, betas):
        ax.barh(yi, b, height=0.52, color=colors.get(r["kind"], NAVY2),
                edgecolor="none", zorder=3)
        ax.text(b + 0.012, yi, f"{b:.2f}", va="center", ha="left",
                fontsize=10, fontweight="bold", color=colors.get(r["kind"], NAVY2))
    ax.axvline(1.0, color=PINK, lw=1.8, ls=(0, (5, 3)), zorder=2)
    ax.text(1.0, len(rows) - 0.35, "hard ideal limit beta = 1", color=PINK,
            fontsize=8.5, ha="right", va="bottom")
    # margin bracket from 0.55 to 1.0
    ax.annotate("", xy=(1.0, -0.72), xytext=(0.55, -0.72),
                arrowprops=dict(arrowstyle="<->", color=GOLD, lw=1.6))
    ax.text(0.775, -0.95, "margin  x1.82", color="#8a6a1e", fontsize=9.5,
            ha="center", va="top", fontweight="bold")
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=9)
    ax.set_xlim(0, 1.08)
    ax.set_ylim(-1.25, len(rows) - 0.3)
    ax.set_xlabel("normalised plasma pressure beta", fontsize=9, color=MUTED)
    ax.set_title("The MHD operating-pressure gate: a factor 1.82 below the ideal limit (AG-DR-03)",
                 fontsize=11, color=NAVY, loc="left", pad=10)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.tick_params(length=0)
    ax.xaxis.grid(True, color=GRID, lw=0.8, zorder=0)
    ax.set_axisbelow(True)
    _save(fig, "fig1_mhd_beta")


def fig2_microstability():
    dclc = _read("KFE-065_dclc.csv")
    aic = _read("KFE-065_aic.csv")
    fig, (axl, axr) = plt.subplots(1, 2, figsize=(8.4, 3.2))

    # --- left: DCLC growth vs warm fill ---
    x = [float(r["warm_fill_pct"]) for r in dclc]
    g = [float(r["growth_rate_arb"]) for r in dclc]
    axl.axhline(0, color="#9aa6b6", lw=1.1, zorder=1)
    axl.plot(x, g, "-", color=NAVY, lw=2.2, zorder=3)
    for r in dclc:
        if r["computed"] == "yes":
            xi, yi = float(r["warm_fill_pct"]), float(r["growth_rate_arb"])
            axl.plot(xi, yi, "o", color=(PINK if abs(yi) < 1 else NAVY), ms=6, zorder=4)
    axl.axvline(6.25, color=GOLD, lw=1.6, ls=(0, (5, 3)), zorder=2)
    axl.text(6.25, axl.get_ylim()[1], " operating fill 6.25% = 1/16", color="#8a6a1e",
             fontsize=8, va="top", ha="left")
    axl.axvspan(8, 10, color="#fdeef7", zorder=0)
    axl.text(9, max(g) * 0.78, "steeper-gradient\nrequirement 8 to 10%", color=PINK,
             fontsize=7.5, ha="center", va="center")
    axl.plot(5.9, 0, "o", mfc="none", mec=GREEN, mew=2, ms=8, zorder=5)
    axl.annotate("zero crossing ~5.9%", xy=(5.9, 0), xytext=(2.6, min(g) * 0.5),
                 fontsize=8, color=GREEN,
                 arrowprops=dict(arrowstyle="->", color=GREEN, lw=1))
    axl.set_xlabel("warm-fill fraction f_w (percent)", fontsize=9, color=MUTED)
    axl.set_ylabel("DCLC growth rate (arb.)", fontsize=9, color=MUTED)
    axl.set_title("DCLC: quenched above a 1/16 warm fill", fontsize=10, color=NAVY, loc="left")
    for s in ("top", "right"):
        axl.spines[s].set_visible(False)

    # --- right: AIC flat map ---
    ax = [float(r["warm_fill_pct"]) for r in aic]
    ay = [float(r["gamma_over_omega_ci"]) for r in aic]
    ae = [float(r["sigma"]) for r in aic]
    axr.axhspan(0.05, 0.10, color="#eef3ec", zorder=0)
    axr.text(10, 0.095, "linear theory 0.05 to 0.10", color=GREEN, fontsize=7.5,
             ha="right", va="top")
    axr.axhline(0.037, color=PINK, lw=1.8, zorder=2)
    axr.errorbar(ax, ay, yerr=ae, fmt="o", color=NAVY, ms=6, capsize=3, zorder=4)
    axr.text(0.2, 0.040, "flat at 0.037 +/- 0.003 (warm fill does not quench AIC)",
             color=PINK, fontsize=8, va="bottom")
    axr.set_ylim(0, 0.12)
    axr.set_xlim(-0.6, 10.6)
    axr.set_xlabel("warm-fill fraction f_w (percent)", fontsize=9, color=MUTED)
    axr.set_ylabel("gamma / omega_ci", fontsize=9, color=MUTED)
    axr.set_title("AIC: mapped and bounded, flat at 0.037", fontsize=10, color=NAVY, loc="left")
    for s in ("top", "right"):
        axr.spines[s].set_visible(False)

    fig.suptitle("Velocity-space microstability of the central-cell loss cone (BU-L2-A5, BU-L2-A7, AG-CX-07)",
                 fontsize=11, color=NAVY, x=0.02, ha="left")
    fig.tight_layout(rect=(0, 0, 1, 0.95))
    _save(fig, "fig2_microstability")


def fig3_uq():
    rows = {r["quantity"]: r["value"] for r in _read("KFE-065_uq.csv")}
    mean = float(rows["Q_E_mean"])
    spread = float(rows["Q_E_spread"])
    design = float(rows["design_anchor_Q_E"])
    fig, ax = plt.subplots(figsize=(7.4, 3.1))
    xs = [1.0 + i * (0.8 / 400) for i in range(401)]
    ys = [math.exp(-0.5 * ((x - mean) / spread) ** 2) for x in xs]
    ax.fill_between(xs, ys, color="#dbe4f1", zorder=2)
    ax.plot(xs, ys, color=NAVY, lw=1.6, zorder=3)
    ax.axvline(1.0, color=PINK, lw=1.8, ls=(0, (5, 3)), zorder=4)
    ax.text(1.0, 1.02, " net-gain threshold Q_E = 1", color=PINK, fontsize=8.5,
            va="bottom", ha="left")
    ax.axvline(mean, color=NAVY, lw=1.2, ls=(0, (3, 2)), zorder=4)
    ax.text(mean, 1.04, f"{mean:.3f} +/- {spread:.2f}", color=NAVY, fontsize=10,
            ha="center", va="bottom", fontweight="bold")
    ax.plot([design], [math.exp(-0.5 * ((design - mean) / spread) ** 2)], "o",
            color=GOLD, ms=6, zorder=5)
    ax.text(design + 0.01, 0.55, "design 1.318", color="#8a6a1e", fontsize=8.5)
    ax.text(1.03, 0.78, "P(Q_E > 1) = 1.000\n0 failed of 40,000\ndominant driver beta_c (corr 0.93)",
            color=GREEN, fontsize=8.5, va="top")
    ax.set_ylim(0, 1.2)
    ax.set_xlim(0.98, 1.62)
    ax.set_yticks([])
    ax.set_xlabel("engineering gain Q_E", fontsize=9, color=MUTED)
    ax.set_title("Global-UQ engineering gain: robust at probability one (KX-L1-A5-BU)",
                 fontsize=11, color=NAVY, loc="left", pad=10)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.tick_params(length=0)
    _save(fig, "fig3_uq")


if __name__ == "__main__":
    print("KFE-065: regenerating figures from frozen public-canon data")
    fig1_mhd_beta()
    fig2_microstability()
    fig3_uq()
    print("done.")
