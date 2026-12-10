#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-056 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-056_fig1_thermal.{png,svg}     from  KFE-056_thermal.csv
  Figure 2  KFE-056_fig2_dbtt.{png,svg}        from  KFE-056_dbtt.csv
  Figure 3  KFE-056_fig3_swelling.{png,svg}    from  KFE-056_swelling.csv

Brand palette only: Kronos navy, steel, gold, a green for the passing / clearing
value, and plasma-pink reserved for the failing / concern highlight. No gradients,
no glows, no teal. Only dependency: matplotlib.

Run:  python3 KFE-056_make_figures.py
"""
import csv, os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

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


def load(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _frame(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)


def fig1_thermal():
    rows = load("KFE-056_thermal.csv")
    labels = ["self-cooled\nlithium", "helium-cooled\n(as configured)"]
    temps = [float(r["peak_temp_C"]) for r in rows]
    verdicts = [r["verdict"] for r in rows]
    limit = float(rows[0]["limit_C"])

    fig, ax = plt.subplots(figsize=(7.4, 4.1))
    x = list(range(len(temps)))
    colors = [GREEN if v == "pass" else PLASMA for v in verdicts]
    ax.bar(x, temps, width=0.56, color=colors, zorder=3)
    for xi, t, v in zip(x, temps, verdicts):
        ax.text(xi, t + 10, "%d C" % t, ha="center", va="bottom", fontsize=10.5,
                color=(GREEN if v == "pass" else PLASMA_INK), fontweight="bold")
        tag = "PASS (+34 C margin)" if v == "pass" else "FAIL as configured"
        ax.text(xi, t / 2, tag, ha="center", va="center", fontsize=8.6, color="#ffffff", fontweight="bold")
    # creep limit line
    ax.axhline(limit, color=GOLD, lw=1.6, ls="--", zorder=2)
    ax.text(len(temps) - 0.5, limit + 8, "RAFM thermal-creep limit ~550 C", ha="right",
            va="bottom", fontsize=8.6, color=GOLD, fontweight="bold")

    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=9.2)
    ax.set_ylim(0, 820)
    ax.set_ylabel("peak RAFM structure temperature (C)", fontsize=9.6, color=MUTED)
    ax.set_title("The thermal gate selects the coolant (BR-SX-15)",
                 fontsize=10.6, color=INK, fontweight="bold", loc="left", pad=10)
    ax.text(0.015, 0.95, "2-D conjugate heat transfer on the first-wall / channel / structure cross-section.",
            transform=ax.transAxes, fontsize=7.8, color=MUTED, va="top")
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-056_fig1_thermal.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-056_fig1_thermal.svg"))
    plt.close(fig)


def fig3_swelling():
    rows = [r for r in load("KFE-056_swelling.csv") if r["method"].startswith("rate theory")]
    labels = [r["material"].replace(" structure", "\nstructure").replace(" armour", "\narmour") for r in rows]
    sw = [float(r["swelling_pct"]) for r in rows]
    clow = float(rows[0]["concern_low_pct"])
    chigh = float(rows[0]["concern_high_pct"])

    fig, ax = plt.subplots(figsize=(7.4, 4.1))
    x = list(range(len(sw)))
    ax.set_yscale("log")
    # concern band 1 to 5 percent
    ax.axhspan(clow, chigh, color="#fde7f1", zorder=0)
    ax.axhline(clow, color=PLASMA, lw=1.4, ls=":", zorder=2)
    ax.text(len(sw) - 0.5, clow * 1.08, "1 to 5 percent: swelling becomes life-limiting", ha="right",
            va="bottom", fontsize=8.4, color=PLASMA_INK, fontweight="bold")
    ax.bar(x, sw, width=0.5, color=[STEEL, GOLD], zorder=3)
    for xi, v in zip(x, sw):
        ax.text(xi, v * 1.18, "%.3f%%" % v, ha="center", va="bottom", fontsize=10.2,
                color=INK, fontweight="bold")

    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=9.0)
    ax.set_ylim(0.008, 8)
    ax.set_ylabel("volumetric swelling dV/V (percent, log)", fontsize=9.4, color=MUTED)
    ax.set_title("Helium swelling is not life-limiting at 226 appm He per fpy (BR-L2-A26)",
                 fontsize=10.0, color=INK, fontweight="bold", loc="left", pad=10)
    ax.text(0.015, 0.06, "rate theory and lattice kinetic Monte-Carlo agree; nanoscale bubbles "
            "(N_b 2.3e23 per m3, mean radius 0.63 nm).",
            transform=ax.transAxes, fontsize=7.6, color=MUTED, va="bottom")
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-056_fig3_swelling.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-056_fig3_swelling.svg"))
    plt.close(fig)


def fig2_dbtt():
    rows = load("KFE-056_dbtt.csv")
    t = [float(r["T_irr_C"]) for r in rows]
    s = [float(r["dbtt_shift_rel"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.4, 4.1))
    ax.plot(t, s, color=STEEL, lw=2.4, marker="o", ms=4.5, zorder=3)
    # recovery knee
    ax.axvline(385, color=GOLD, lw=1.3, ls=":", zorder=2)
    ax.text(388, 0.92, "recovery knee ~385 C", fontsize=8.4, color=GOLD, fontweight="bold")
    # operating point at 516 C
    ax.axvline(516, color=GREEN, lw=1.4, zorder=2)
    # find operating point value
    op = [v for tt, v in zip(t, s) if abs(tt - 516) < 0.5][0]
    ax.plot([516], [op], marker="o", ms=9, color=GREEN, zorder=4)
    ax.annotate("operating point 516 C\nresidual shift small",
                xy=(516, op), xytext=(470, 0.30), fontsize=8.6, color=GREEN, fontweight="bold",
                ha="center", arrowprops=dict(arrowstyle="->", color=GREEN, lw=1.3))
    # window shading below 350
    ax.axvspan(240, 350, color="#eef3ec", zorder=0)
    ax.text(295, 0.5, "saturated\nlow-T shift", ha="center", fontsize=8.2, color=GREEN)

    ax.set_xlim(240, 560)
    ax.set_ylim(-0.03, 1.08)
    ax.set_xlabel("irradiation temperature T_irr (C)", fontsize=9.4, color=MUTED)
    ax.set_ylabel("DBTT shift (relative to saturation)", fontsize=9.4, color=MUTED)
    ax.set_title("DBTT shift anneals out at the operating temperature (model estimate)",
                 fontsize=10.2, color=INK, fontweight="bold", loc="left", pad=10)
    ax.text(0.985, 0.95, "sigmoidal recovery, T_r 385 C, w 22 C", transform=ax.transAxes,
            ha="right", va="top", fontsize=7.8, color=MUTED)
    ax.text(0.015, 0.06, "model estimate from the published irradiation-temperature dependence, "
            "not a frozen Kronos anchor.", transform=ax.transAxes, fontsize=7.6, color=MUTED, va="bottom")
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-056_fig2_dbtt.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-056_fig2_dbtt.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_thermal()
    fig2_dbtt()
    fig3_swelling()
    print("KFE-056 figures regenerated into ../figures/ (png + svg).")
