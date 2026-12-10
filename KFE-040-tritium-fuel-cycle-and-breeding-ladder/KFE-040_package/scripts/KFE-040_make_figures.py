#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-040 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-040_fig1_ladder.{png,svg}    from  KFE-040_ladder.csv
  Figure 2  KFE-040_fig2_doubling.{png,svg}  from  KFE-040_doubling.csv
  Figure 3  KFE-040_fig3_fleet.{png,svg}     from  KFE-040_fleet.csv

Brand palette only: Kronos navy, gold, plasma-pink accent. No gradients / glows / teal.
Only dependency: matplotlib.

Run:  python3 KFE-040_make_figures.py
"""
import csv, math, os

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
PLASMA_INK = "#9b2f6e"
INK = "#1b2431"
MUTED = "#5a6472"
LINE = "#9aa6b6"

LAMBDA = 4.769   # kg-T per full-power year (frozen burn rate)
I0 = 4.77        # kg-T reference start-up charge


def load(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _despine(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)


def fig1_ladder():
    rows = [r for r in load("KFE-040_ladder.csv") if r["kind"] == "rung"]
    labels = ["literal\nfrozen recipe", "+5 cm\nsolid-Be", "advanced\nvoid-reduced"]
    tbr = [float(r["net_tbr"]) for r in rows]
    surplus = [float(r["surplus_kgT_yr"]) for r in rows]
    t2 = [float(r["t2_yr"]) for r in rows]
    colors = [GOLD, STEEL, PLASMA]

    fig, ax = plt.subplots(figsize=(7.4, 4.2))
    fig.subplots_adjust(bottom=0.26, top=0.88)
    x = list(range(len(surplus)))
    ax.bar(x, surplus, width=0.58, color=colors[:len(surplus)], zorder=3)
    for xi, s, t, d in zip(x, surplus, tbr, t2):
        ax.text(xi, s + 0.20, f"net TBR {t:.3f}", ha="center", va="bottom",
                fontsize=9.6, color=INK, fontweight="bold")
        ax.text(xi, s + 0.05, f"S {s:.2f} kg-T/yr  ·  T2 {d:.1f} yr", ha="center", va="bottom",
                fontsize=8.0, color=MUTED)
    # the 1 and 2 kg-T/yr surplus bars (labels at far left, above the line)
    for yb in (1.0, 2.0):
        ax.axhline(yb, color=LINE, lw=1.1, ls="--", zorder=1)
        ax.text(-0.46, yb + 0.03, f"{yb:.0f} kg-T/yr bar", ha="left", va="bottom",
                fontsize=7.6, color=MUTED)
    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=9.0)
    ax.set_xlim(-0.6, len(surplus) - 0.4)
    ax.set_ylim(0, 2.75)
    ax.set_ylabel("per-unit surplus  S  (kg-T/yr)", fontsize=9.5, color=MUTED)
    ax.set_title("The confirmed breeding ladder   ·   S = (TBR - 1) x 4.769 kg-T/fpy",
                 fontsize=11.5, color=INK, fontweight="bold", loc="left", pad=10)
    _despine(ax)
    fig.text(0.5, 0.045,
             "Net TBR rises 1.062 -> 1.190 -> 1.419 (BR-L2-A7); the advanced rung is the per-unit ceiling across\n"
             "twelve configurations. Required TBR: 1.08 self-sustaining, 1.28 fleet-growing (BR-L1-A8).",
             ha="center", va="bottom", fontsize=7.6, color=MUTED)
    fig.savefig(os.path.join(FIG, "KFE-040_fig1_ladder.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-040_fig1_ladder.svg"))
    plt.close(fig)


def fig2_doubling():
    rows = load("KFE-040_doubling.csv")
    s_pts = [float(r["surplus_kgT_yr"]) for r in rows]
    t2_pts = [float(r["t2_compound_yr"]) for r in rows]
    tau = [float(r["startup_tau_eff_yr"]) for r in rows]
    istart = [float(r["startup_kgT"]) for r in rows]
    labels = [r["rung"] for r in rows]
    colors = [GOLD, STEEL, PLASMA]

    fig, (axA, axB) = plt.subplots(1, 2, figsize=(7.6, 3.8), gridspec_kw={"width_ratios": [1.5, 1.0]})

    # (a) doubling time T2 = I0 ln2 / S
    s = [0.20 + 0.01 * i for i in range(0, 201)]
    axA.plot(s, [I0 * math.log(2) / v for v in s], "-", color=STEEL, lw=2.4, zorder=3,
             label=r"$T_2 = I_0 \ln 2 / S$,  $I_0$ = 4.77 kg-T")
    for sp, tp, lab, c in zip(s_pts, t2_pts, labels, colors):
        axA.plot([sp], [tp], "o", ms=9, color=c, zorder=5)
        axA.annotate(f"{tp:.1f} yr", (sp, tp), textcoords="offset points", xytext=(8, 6),
                     fontsize=8.6, color=c, fontweight="bold")
    axA.set_xlim(0, 2.3)
    axA.set_ylim(0, 17)
    axA.set_xlabel("per-unit surplus  S  (kg-T/yr)", fontsize=9.3, color=MUTED)
    axA.set_ylabel("fleet doubling time  T2  (yr)", fontsize=9.3, color=MUTED)
    axA.set_title("(a) Doubling time (BR-OUT-1)", fontsize=10, color=INK, fontweight="bold", loc="left", pad=8)
    axA.legend(loc="upper right", fontsize=8.0, frameon=False)
    _despine(axA)

    # (b) start-up inventory I_start = Lambda tau_eff
    xb = list(range(len(tau)))
    axB.bar(xb, istart, width=0.58, color=STEEL, zorder=3)
    for xi, v, tv in zip(xb, istart, tau):
        axB.text(xi, v + 0.15, f"{v:.2f}", ha="center", va="bottom", fontsize=8.8,
                 color=INK, fontweight="bold")
    axB.set_xticks(xb)
    axB.set_xticklabels([f"{t:g}" for t in tau], fontsize=8.6)
    axB.set_ylim(0, 10.8)
    axB.set_xlabel("effective fill time  tau_eff  (yr)", fontsize=9.3, color=MUTED)
    axB.set_ylabel("start-up charge  (kg-T)", fontsize=9.3, color=MUTED)
    axB.set_title("(b) Start-up charge (BR-L1-A6)", fontsize=10, color=INK, fontweight="bold", loc="left", pad=8)
    axB.axhline(I0, color=PLASMA, lw=1.2, ls="--", zorder=2)
    axB.text(len(tau) - 0.5, I0 + 0.15, "I_0 = 4.77", ha="right", va="bottom", fontsize=8.0, color=PLASMA_INK)
    _despine(axB)

    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-040_fig2_doubling.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-040_fig2_doubling.svg"))
    plt.close(fig)


def fig3_fleet():
    rows = [r for r in load("KFE-040_fleet.csv") if r["fleet_export_kgT_yr"] and r["scenario"] != "national-scale target"]
    exports = [float(r["fleet_export_kgT_yr"]) for r in rows]
    labels = ["single\nadvanced", "two\nadvanced", "four\nsolid-Be", "five\nsolid-Be"]
    colors = []
    for r, e in zip(rows, exports):
        if e >= 4.0:
            colors.append(PLASMA)
        elif "advanced" in r["scenario"]:
            colors.append(GOLD)
        else:
            colors.append(STEEL)

    fig, ax = plt.subplots(figsize=(7.4, 4.2))
    fig.subplots_adjust(bottom=0.26, top=0.88)
    x = list(range(len(exports)))
    ax.bar(x, exports, width=0.58, color=colors, zorder=3)
    for xi, e in zip(x, exports):
        ax.text(xi, e + 0.08, f"{e:.2f}", ha="center", va="bottom", fontsize=9.6,
                color=INK, fontweight="bold")
    # national-scale target line
    ax.axhline(4.0, color=PLASMA, lw=1.6, ls="--", zorder=4)
    ax.text(-0.55, 4.10, "national-scale target 4 kg-T/yr", ha="left", va="bottom",
            fontsize=8.2, color=PLASMA_INK, fontweight="bold")
    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=9.0)
    ax.set_xlim(-0.6, len(exports) - 0.4)
    ax.set_ylim(0, 5.2)
    ax.set_ylabel("fleet tritium export  (kg-T/yr)", fontsize=9.5, color=MUTED)
    ax.set_title("Per unit versus fleet   ·   the 4 kg-T/yr target is a fleet property (BR-OUT-1)",
                 fontsize=10.8, color=INK, fontweight="bold", loc="left", pad=10)
    _despine(ax)
    fig.text(0.5, 0.045,
             "A single advanced unit (about 2.0 kg-T/yr) is an exporter but below the target; two advanced units,\n"
             "or four to five solid-beryllium units, reach it. The centrepost caps the per-unit ceiling.",
             ha="center", va="bottom", fontsize=7.6, color=MUTED)
    fig.savefig(os.path.join(FIG, "KFE-040_fig3_fleet.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-040_fig3_fleet.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_ladder()
    fig2_doubling()
    fig3_fleet()
    print("KFE-040 figures regenerated into ../figures/ (png + svg).")
