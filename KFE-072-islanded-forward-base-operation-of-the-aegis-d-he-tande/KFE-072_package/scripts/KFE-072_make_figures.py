#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-072 figure generator (Dec 2026 Edition, v2).

Regenerates the package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-072_fig1_scaling.{png,svg}     from  KFE-072_scaling.csv
  Figure 3  KFE-072_fig3_blackstart.{png,svg}  from  KFE-072_blackstart.csv
  Figure 4  KFE-072_fig4_symbiosis.{png,svg}   from  KFE-072_symbiosis.csv
  Figure 5  KFE-072_fig5_burnlean.{png,svg}    from  KFE-072_burnlean.csv
  Figure 6  KFE-072_fig6_fleet.{png,svg}       from  KFE-072_fleet.csv

Brand palette only: Kronos navy, gold/ochre, plasma-pink accent, a green for the
selected / good value. No gradients / glows / teal. Only dependency: matplotlib.

Run:  python3 KFE-072_make_figures.py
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


def fig1_scaling():
    rows = load("KFE-072_scaling.csv")
    L = [float(r["length_m"]) for r in rows]
    P = [float(r["P_net_MWe"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.2, 4.3))
    # near-linear power-law fit P_net ~ 1.86 L^1.02
    xs = [40, 1700]
    ys = [1.86 * x ** 1.02 for x in xs]
    ax.plot(xs, ys, color=LINE, lw=1.6, ls="--", zorder=2,
            label="fit  P_net ~ 1.86 L^1.02")
    ax.plot(L, P, "o", color=NAVY, ms=9, zorder=4, label="reproduced points (KX-L1-A9)")
    labels = ["55 m\n+104.2 MWe", "440 m\n+850.0 MWe", "1400 m\n+2831.9 MWe"]
    offs = [(1.22, 0.70), (1.20, 0.70), (0.60, 0.70)]
    for x, y, t, (dx, dy) in zip(L, P, labels, offs):
        ax.annotate(t, xy=(x, y), xytext=(x * dx, y * dy), fontsize=8.2,
                    color=INK, fontweight="bold", ha="center")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlim(40, 1800)
    ax.set_ylim(80, 3600)
    ax.set_xlabel("central-cell length L_cc (m)", fontsize=9.5, color=MUTED)
    ax.set_ylabel("net electric output P_net (MWe)", fontsize=9.5, color=MUTED)
    ax.set_title("Net output is near-linear in central-cell length (KX-L1-A9)",
                 fontsize=10.6, color=INK, fontweight="bold", loc="left", pad=10)
    ax.legend(fontsize=8.2, loc="upper left", frameon=False)
    ax.text(0.99, 0.04, "fixed operating point Q_E 1.318; q_wall 1.17 MW/m2",
            transform=ax.transAxes, fontsize=7.6, color=MUTED, ha="right")
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-072_fig1_scaling.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-072_fig1_scaling.svg"))
    plt.close(fig)


def fig3_blackstart():
    rows = load("KFE-072_blackstart.csv")
    order = {"earlier": 0, "delivered": 1, "store": 2}
    rows.sort(key=lambda r: order.get(r["kind"], 9))
    names = {"earlier": "earlier reference\n(delivered-energy basis)",
             "delivered": "delivered start energy",
             "store": "required electrical store\n(= 8.0 / 0.435)"}
    labels = [names[r["kind"]] for r in rows]
    vals = [float(r["energy_MWh"]) for r in rows]
    colors = {"earlier": LINE, "delivered": STEEL, "store": GREEN}
    cols = [colors[r["kind"]] for r in rows]

    fig, ax = plt.subplots(figsize=(7.2, 3.7))
    x = range(len(vals))
    ax.bar(x, vals, color=cols, width=0.56, zorder=3)
    for xi, v in zip(x, vals):
        ax.text(xi, v + 0.4, "%.1f MWh" % v, ha="center", fontsize=9.6, color=INK, fontweight="bold")
    ax.set_xticks(list(x))
    ax.set_xticklabels(labels, fontsize=8.4)
    ax.set_ylim(0, 21)
    ax.set_ylabel("energy (MWh)", fontsize=9.5, color=MUTED)
    ax.set_title("Black-start electrical store: 18.4 MWh, about 2.5x the earlier reference (AG-SX-01)",
                 fontsize=10.2, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-072_fig3_blackstart.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-072_fig3_blackstart.svg"))
    plt.close(fig)


def fig4_symbiosis():
    rows = load("KFE-072_symbiosis.csv")
    rows = [r for r in rows if r["side"] != "context"]
    rows.sort(key=lambda r: float(r["value_kg_yr"]))
    labels = [r["flow"].replace(" per unit", "") for r in rows]
    vals = [float(r["value_kg_yr"]) for r in rows]
    disp = [r["display"] for r in rows]
    cmap = {"breeder": GOLD, "burner": STEEL}
    cols = [cmap[r["side"]] for r in rows]

    fig, ax = plt.subplots(figsize=(7.4, 3.5))
    y = list(range(len(vals)))
    ax.barh(y, vals, color=cols, height=0.56, zorder=3)
    for yi, v, d in zip(y, vals, disp):
        ax.text(v * 1.25, yi, d, va="center", fontsize=9.0, color=INK, fontweight="bold")
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=8.2)
    ax.set_xscale("log")
    ax.set_xlim(0.08, 600)
    ax.set_xlabel("flow (kg/yr, log axis; tritium in kg/fpy)", fontsize=9.3, color=MUTED)
    ax.set_title("The breeder-burner helium-3 symbiosis (BR-OUT-2, BR-CX-16, MV-CX-29, BR-OUT-4)",
                 fontsize=10.0, color=INK, fontweight="bold", loc="left", pad=10)
    ax.text(0.99, 0.06, "gold = breeder (Hyperion)   steel = burner (Aegis)",
            transform=ax.transAxes, fontsize=7.6, color=MUTED, ha="right")
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-072_fig4_symbiosis.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-072_fig4_symbiosis.svg"))
    plt.close(fig)


def fig5_burnlean():
    rows = load("KFE-072_burnlean.csv")
    labels = ["standard\n(bred tritium burns)", "burn-lean\n(D-D 2.45 MeV floor)"]
    vals = [float(r["P_n_MW"]) for r in rows]
    cols = [STEEL, GREEN]

    fig, ax = plt.subplots(figsize=(7.0, 3.6))
    x = range(len(vals))
    ax.bar(x, vals, color=cols, width=0.54, zorder=3)
    for xi, v in zip(x, vals):
        ax.text(xi, v + 4, "%.1f MW" % v, ha="center", fontsize=9.8, color=INK, fontweight="bold")
    ax.annotate("", xy=(1, 110), xytext=(0, 234),
                arrowprops=dict(arrowstyle="->", color=PLASMA_INK, lw=1.8))
    ax.text(0.5, 190, "60.0% removed\nfor ~4% fusion power", ha="center",
            fontsize=8.6, color=PLASMA_INK, fontweight="bold")
    ax.set_xticks(list(x))
    ax.set_xticklabels(labels, fontsize=8.6)
    ax.set_ylim(0, 270)
    ax.set_ylabel("neutron power P_n (MW)", fontsize=9.5, color=MUTED)
    ax.set_title("Burn-lean neutron suppression: a tunable siting knob (AG-CX-16)",
                 fontsize=10.4, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-072_fig5_burnlean.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-072_fig5_burnlean.svg"))
    plt.close(fig)


def fig6_fleet():
    rows = load("KFE-072_fleet.csv")
    tbr = [float(r["TBR"]) for r in rows]
    n = [float(r["n_breeders_per_burner"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.0, 3.8))
    ax.plot(tbr, n, "-o", color=NAVY, lw=2.0, ms=8, zorder=4)
    for x, y in zip(tbr, n):
        ax.annotate("%d" % y, xy=(x, y), xytext=(x, y + 10), fontsize=9.2,
                    color=INK, fontweight="bold", ha="center")
    ax.axhspan(0, 200, color="#fdeef7", zorder=0)
    ax.text(1.62, 185, "indigenous loop does not close at single-unit scale; lunar-gated",
            fontsize=8.0, color=PLASMA_INK, ha="center", va="top")
    ax.set_xlim(1.12, 1.86)
    ax.set_ylim(0, 215)
    ax.set_xlabel("breeder net tritium-breeding ratio (TBR)", fontsize=9.5, color=MUTED)
    ax.set_ylabel("breeders per burner", fontsize=9.5, color=MUTED)
    ax.set_title("Fleet closure for the 170.2 kg/fpy net He-3 demand (BR-OUT-4)",
                 fontsize=10.4, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-072_fig6_fleet.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-072_fig6_fleet.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_scaling()
    fig3_blackstart()
    fig4_symbiosis()
    fig5_burnlean()
    fig6_fleet()
    print("KFE-072 figures regenerated into ../figures/ (png + svg).")
