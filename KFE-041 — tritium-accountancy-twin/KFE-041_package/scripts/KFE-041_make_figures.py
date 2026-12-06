#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-041 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-041_fig1_permeation.{png,svg}  from  KFE-041_permeation.csv
  Figure 2  KFE-041_fig2_inventory.{png,svg}   from  KFE-041_inventory.csv
  Figure 3  KFE-041_fig3_ledger.{png,svg}      from  KFE-041_ledger.csv

Brand palette only: Kronos navy, gold, plasma-pink accent. No gradients / glows / teal.
Only dependency: matplotlib.

Run:  python3 KFE-041_make_figures.py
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


def load(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _frame(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)


def fig1_permeation():
    rows = load("KFE-041_permeation.csv")
    iso = [(float(r["temperature_K"]), float(r["flux_T_m2_s"]) / 1e14)
           for r in rows if r["case"] == "isothermal"]
    op = [float(r["flux_T_m2_s"]) / 1e14 for r in rows if r["case"] == "operating"][0]
    xs = [t for t, _ in iso]
    ys = [v for _, v in iso]

    fig, ax = plt.subplots(figsize=(7.2, 3.9))
    ax.plot([600, 800], [6.00, 6.00], "-", color=STEEL, lw=2.6, zorder=3,
            label="isothermal (temperature-independent): 6.00")
    ax.plot(xs, ys, "s", ms=8, color=STEEL, zorder=5)
    ax.plot([600, 800], [op, op], "--", color=GOLD, lw=2.2, zorder=3,
            label="operating gradient: %.2f (0.082 g-T/m$^2$/fpy)" % op)
    ax.plot([700], [op], "v", ms=10, color=GOLD, zorder=5)

    ax.set_xlim(590, 810)
    ax.set_ylim(0, 7)
    ax.set_xticks([600, 700, 800])
    ax.set_xlabel("first-wall temperature (K)", fontsize=9.5, color=MUTED)
    ax.set_ylabel(r"permeation flux (10$^{14}$ T m$^{-2}$ s$^{-1}$)", fontsize=9.5, color=MUTED)
    ax.set_title("The permeation loss: temperature-independent and linear (BR-L2-A25)",
                 fontsize=10.5, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    ax.legend(loc="lower center", fontsize=8.2, frameon=False)
    ax.text(0.02, 0.06,
            "exactly linear in wall load:  J = 6.0 x 10$^{-6}$ phi  (phi = 10$^{21}$ -> J = 6.00 x 10$^{15}$);  R_p = 0.999997",
            transform=ax.transAxes, fontsize=7.6, color=MUTED)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-041_fig1_permeation.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-041_fig1_permeation.svg"))
    plt.close(fig)


def fig2_inventory():
    rows = load("KFE-041_inventory.csv")
    iso = [(float(r["temperature_K"]), float(r["inventory_T_m2"]))
           for r in rows if r["case"] == "isothermal"]
    op = [float(r["inventory_T_m2"]) for r in rows if r["case"] == "operating"][0]
    xs = [t for t, _ in iso]
    ys = [v for _, v in iso]

    fig, ax = plt.subplots(figsize=(7.2, 3.9))
    ax.semilogy(xs, ys, "-o", color=PLASMA, lw=2.6, ms=8, zorder=4,
                label="isothermal retained inventory")
    ax.axhline(op, color=GOLD, lw=2.0, ls="--", zorder=3)
    ax.plot([640], [op], "s", ms=9, color=GOLD, zorder=5)
    ax.annotate("operating gradient: 8.8 ug/m$^2$ (1.75e18)", (640, op),
                textcoords="offset points", xytext=(6, 8), fontsize=8.0, color=GOLD)
    ax.annotate("0.42 mg/m$^2$ (cold) · ~190 s", (600, ys[0]),
                textcoords="offset points", xytext=(8, -4), fontsize=8.0, color=PLASMA_INK)
    ax.annotate("9.5e17 (4.8 ug/m$^2$) · ~30 s", (800, ys[-1]),
                textcoords="offset points", xytext=(-12, 8), ha="right", fontsize=8.0, color=PLASMA_INK)

    ax.set_xlim(590, 810)
    ax.set_ylim(5e17, 1.5e20)
    ax.set_xticks([600, 700, 800])
    ax.set_xlabel("first-wall temperature (K)", fontsize=9.5, color=MUTED)
    ax.set_ylabel(r"retained inventory (T m$^{-2}$)", fontsize=9.5, color=MUTED)
    ax.set_title("Retained inventory: strongly temperature-dependent (BR-L2-A25)",
                 fontsize=10.5, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    ax.text(0.02, 0.05, "Hot-wall operation minimises the held inventory; the estimator must be temperature-aware.",
            transform=ax.transAxes, fontsize=7.6, color=MUTED)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-041_fig2_inventory.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-041_fig2_inventory.svg"))
    plt.close(fig)


def _mid(spec):
    """'1620 to 3820' -> geometric midpoint; '675' -> 675; '0.0009' -> 0.0009."""
    spec = spec.strip()
    if " to " in spec:
        a, b = (float(x) for x in spec.split(" to "))
        return math.sqrt(a * b)
    return float(spec)


def fig3_ledger():
    rows = load("KFE-041_ledger.csv")
    prod = [r for r in rows if r["ledger"] == "product"]
    hold = [r for r in rows if r["ledger"] == "holdup"]

    fig, ax = plt.subplots(figsize=(7.4, 4.0))
    labels, vals, colors = [], [], []
    for r in prod:
        labels.append(r["label"]); vals.append(_mid(r["value_grams"])); colors.append(STEEL)
    for r in hold:
        labels.append(r["label"]); vals.append(_mid(r["value_grams"])); colors.append(PLASMA)
    x = list(range(len(vals)))
    ax.bar(x, vals, width=0.62, color=colors, zorder=3, log=True)
    for xi, v, r in zip(x, vals, prod + hold):
        ax.text(xi, v * 1.3, r["label"], ha="center", va="bottom", fontsize=8.0,
                color=(STEEL if r["ledger"] == "product" else PLASMA_INK), fontweight="bold")

    # divider between product and holdup
    ax.axvline(len(prod) - 0.5, color="#c9d2e0", lw=1.2, ls=":", zorder=1)
    ax.text(0, 1.03, "PRODUCT (bred, kg-scale)", transform=ax.get_xaxis_transform(),
            fontsize=8.6, color=STEEL, fontweight="bold")
    ax.text((len(prod)) / (len(vals)) + 0.02, 1.03, "HOLDUP (held, g and mg)",
            transform=ax.transAxes, fontsize=8.6, color=PLASMA_INK, fontweight="bold")

    ax.set_xticks(x)
    ax.set_xticklabels(["surplus/fpy", "start-up", "in-process", "permeation/fpy", "retained wall"],
                       fontsize=8.2, rotation=12, ha="right")
    ax.set_ylim(1e-4, 1e4)
    ax.set_ylabel("tritium (grams, log scale)", fontsize=9.5, color=MUTED)
    ax.set_title("Product versus holdup: orders of magnitude apart (BR-L1-A6 / BR-SX-17 / BR-CX-17 / BR-L2-A25)",
                 fontsize=9.6, color=INK, fontweight="bold", loc="left", pad=16)
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-041_fig3_ledger.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-041_fig3_ledger.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_permeation()
    fig2_inventory()
    fig3_ledger()
    print("KFE-041 figures regenerated into ../figures/ (png + svg).")
