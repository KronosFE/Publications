#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-063 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-063_fig1_gatecut.{png,svg}    from  KFE-063_potential_cut.csv
  Figure 2  KFE-063_fig2_pastukhov.{png,svg}  from  KFE-063_pastukhov.csv
  Figure 3  KFE-063_fig3_barrier.{png,svg}    from  KFE-063_barrier_depth.csv

Brand palette only: Kronos navy, gold/ochre, plasma-pink accent, a green for the
retired / good value. No gradients / glows / teal. Only dependency: matplotlib.

Run:  python3 KFE-063_make_figures.py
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


def fig1_gatecut():
    rows = load("KFE-063_potential_cut.csv")
    labels = ["barrier-less\ncoupling", "thermal-barrier\ndecoupling"]
    vals = [float(r["phi_i_keV"]) for r in rows]
    colors = [STEEL, GREEN]

    fig, ax = plt.subplots(figsize=(7.6, 3.9))
    x = [0, 1]
    ax.bar(x, vals, width=0.5, color=colors, zorder=3)
    for xi, v in zip(x, vals):
        ax.text(xi, v + 5, "%.2f keV" % v, ha="center", va="bottom",
                fontsize=10.5, color=INK, fontweight="bold")
    # the cut annotation
    ax.annotate("", xy=(1, vals[1]), xytext=(1, vals[0]),
                arrowprops=dict(arrowstyle="<->", color=PLASMA_INK, lw=1.6))
    ax.text(1.18, 0.5 * (vals[0] + vals[1]),
            "-33%%\n(-%.2f keV)" % (vals[0] - vals[1]),
            fontsize=9.2, color=PLASMA_INK, fontweight="bold", va="center")
    ax.text(0.5, 228,
            "the T_i lever supplies ~111 keV of the cut; every other lever <= 14 keV",
            ha="center", fontsize=7.8, color=MUTED)

    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=9.2)
    ax.set_ylim(0, 290)
    ax.set_xlim(-0.6, 1.9)
    ax.set_ylabel("ion-confining potential phi_i (keV)", fontsize=9.5, color=MUTED)
    ax.set_title("The confining-potential gate cut: 248.75 -> 167.9 keV (KX-L1-A13-BU)",
                 fontsize=10.2, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-063_fig1_gatecut.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-063_fig1_gatecut.svg"))
    plt.close(fig)


def fig2_pastukhov():
    rows = load("KFE-063_pastukhov.csv")
    us = [float(r["u"]) for r in rows]
    ys = [float(r["enhancement_u_exp_u"]) for r in rows]
    op = next(r for r in rows if r["operating"] == "yes")
    u0, y0 = float(op["u"]), float(op["enhancement_u_exp_u"])

    fig, ax = plt.subplots(figsize=(7.6, 3.9))
    ax.plot(us, ys, "-", color=STEEL, lw=2.0, zorder=3)
    ax.plot([u0], [y0], marker="o", ms=9, color=PLASMA, mec=PLASMA_INK, mew=1.0, zorder=5)
    ax.annotate("operating point\nu = 2.764  (u e^u ~ 43.8)", xy=(u0, y0),
                xytext=(1.15, 120), fontsize=8.4, color=PLASMA_INK, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=PLASMA_INK, lw=1.2))

    ax.set_xlim(0, 4.0)
    ax.set_ylim(0, 230)
    ax.set_xlabel("normalised confining potential  u = e phi_i / T_i", fontsize=9.5, color=MUTED)
    ax.set_ylabel("Pastukhov enhancement  n tau_p / (n tau)_ii  ~  u e^u", fontsize=9.5, color=MUTED)
    ax.set_title("Why the potential is the binding gate: exponential Pastukhov confinement (R_mc 4.61)",
                 fontsize=10.2, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-063_fig2_pastukhov.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-063_fig2_pastukhov.svg"))
    plt.close(fig)


def fig3_barrier():
    rows = load("KFE-063_barrier_depth.csv")
    xs = [float(r["n_c_over_n_b"]) for r in rows]
    ys = [float(r["e_phi_b_over_T_e"]) for r in rows]
    op = next(r for r in rows if r["operating"] == "yes")
    x0, y0 = float(op["n_c_over_n_b"]), float(op["e_phi_b_over_T_e"])

    fig, ax = plt.subplots(figsize=(7.6, 3.6))
    ax.fill_between(xs, ys, [max(ys) * 1.15] * len(xs), color="#eef3ec", zorder=0)
    ax.plot(xs, ys, "-", color=STEEL, lw=2.0, zorder=3)
    ax.plot([x0], [y0], marker="o", ms=9, color=PLASMA, mec=PLASMA_INK, mew=1.0, zorder=5)
    ax.annotate("operating depression\nn_c/n_b ~ 3  ->  e phi_b/T_e ~ 1.1", xy=(x0, y0),
                xytext=(4.1, 0.55), fontsize=8.4, color=PLASMA_INK, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=PLASMA_INK, lw=1.2))
    ax.text(7.4, 2.15, "electron populations decoupled\n(flux over the barrier suppressed)",
            fontsize=7.8, color=GREEN, ha="center", fontweight="bold")

    ax.set_xlim(1, 10)
    ax.set_ylim(0, 2.6)
    ax.set_xlabel("barrier density ratio  n_c / n_b", fontsize=9.5, color=MUTED)
    ax.set_ylabel("required barrier depth  e phi_b / T_e", fontsize=9.5, color=MUTED)
    ax.set_title("The decoupling condition e phi_b/T_e = ln(n_c/n_b): logarithmic, so cheap (KX-L1-A13-BU)",
                 fontsize=10.2, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-063_fig3_barrier.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-063_fig3_barrier.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_gatecut()
    fig2_pastukhov()
    fig3_barrier()
    print("KFE-063 figures regenerated into ../figures/ (png + svg).")
