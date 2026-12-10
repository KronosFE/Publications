#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-083 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-083_fig1_microstability.{png,svg}  from  KFE-083_microstability.csv
  Figure 2  KFE-083_fig2_dec_dispatch.{png,svg}    from  KFE-083_dec_dispatch.csv
  Figure 3  KFE-083_fig3_robustness.{png,svg}      from  KFE-083_uq_qe.csv + KFE-083_uq_drivers.csv

Brand palette only: Kronos navy/steel, gold/ochre, plasma-pink accent, a green for
the selected / operating value. No gradients / glows / teal. Only dependency:
matplotlib.

Run:  python3 KFE-083_make_figures.py
"""
import csv, os

import matplotlib
matplotlib.use("Agg")
# emit SVG text as real <text> (not per-glyph <use translate(x y)> offsets), so the
# vector output carries no incidental high-precision glyph coordinates.
matplotlib.rcParams["svg.fonttype"] = "none"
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


def fig1_microstability():
    rows = load("KFE-083_microstability.csv")
    fw = [float(r["fw_pct"]) for r in rows]
    dclc = [float(r["dclc_gamma_norm"]) for r in rows]
    aic = [float(r["aic_gamma_norm"]) for r in rows]
    marg = next(float(r["fw_pct"]) for r in rows if r["point"] == "marginal")
    tgt = next(float(r["fw_pct"]) for r in rows if r["point"] == "target")

    fig, ax = plt.subplots(figsize=(7.6, 4.1))
    ax.axhline(0.0, color=LINE, lw=1.2, zorder=1)
    ax.plot(fw, dclc, "-o", color=STEEL, lw=2.4, markersize=5, zorder=3,
            label="DCLC loss-cone mode")
    ax.plot(fw, aic, "-s", color=PLASMA_INK, lw=2.0, markersize=4, zorder=3,
            label="AIC branch (anisotropy-driven)")
    # marginal and target markers
    ax.axvline(marg, color=GREEN, lw=1.2, ls="--", zorder=2)
    ax.text(marg, 0.112, "  marginal f_w* = 5.9%", color=GREEN, fontsize=8.0, va="top", ha="left")
    ax.axvline(tgt, color=GOLD, lw=1.2, ls=":", zorder=2)
    ax.text(tgt, 0.082, "  target 6.25% (1/16)", color=GOLD, fontsize=8.0, va="top", ha="left")
    ax.annotate("flat at gamma/omega_ci ~ 0.037", xy=(8, 0.037), xytext=(5.3, 0.060),
                color=PLASMA_INK, fontsize=8.2, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=PLASMA_INK, lw=1.1))

    ax.set_xlim(0, 10.3)
    ax.set_ylim(-0.07, 0.13)
    ax.set_xlabel("warm-fill fraction  f_w  (%)", fontsize=9.5, color=MUTED)
    ax.set_ylabel("normalized growth rate  gamma/omega_ci", fontsize=9.5, color=MUTED)
    ax.set_title("Plug microstability window: warm-fill quells DCLC but not AIC (BU-L2-A5, BU-L2-A7)",
                 fontsize=9.2, color=INK, fontweight="bold", loc="left", pad=10)
    ax.legend(loc="upper right", fontsize=8.0, frameon=False)
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-083_fig1_microstability.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-083_fig1_microstability.svg"))
    plt.close(fig)


def fig2_dec_dispatch():
    rows = load("KFE-083_dec_dispatch.csv")
    eta = [float(r["eta_dec"]) for r in rows]
    qe = [float(r["Q_E"]) for r in rows]
    op = next(r for r in rows if r["point"] == "operating")
    be = next(r for r in rows if r["point"] == "break-even")

    fig, ax = plt.subplots(figsize=(7.2, 4.1))
    ax.fill_between(eta, 1.0, qe, where=[q >= 1.0 for q in qe], color="#eef3ec", zorder=1)
    ax.plot(eta, qe, "-", color=STEEL, lw=2.6, zorder=3)
    ax.axhline(1.0, color=LINE, lw=1.3, ls="--", zorder=2)
    ax.text(0.80, 0.98, "break-even Q_E = 1", color=MUTED, fontsize=8.0, va="top", ha="right")
    # operating point (green) and break-even (plasma)
    ax.scatter([float(op["eta_dec"])], [float(op["Q_E"])], s=120, color=GREEN, zorder=5)
    ax.annotate("design basis\neta_DEC = 0.70, Q_E = 1.318", xy=(0.70, 1.318),
                xytext=(0.55, 1.44), color=GREEN, fontsize=8.4, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=GREEN, lw=1.2))
    ax.scatter([float(be["eta_dec"])], [float(be["Q_E"])], s=90, color=PLASMA_INK, zorder=5)
    ax.annotate("break-even\neta_DEC = 0.53", xy=(0.531, 1.0), xytext=(0.60, 0.84),
                color=PLASMA_INK, fontsize=8.2, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=PLASMA_INK, lw=1.1))

    fl = next((r for r in rows if r["point"] == "floor"), None)
    if fl is not None:
        ax.scatter([float(fl["eta_dec"])], [float(fl["Q_E"])], s=70, facecolors="none", edgecolors=GOLD,
                   linewidths=1.6, zorder=5)
        ax.annotate("conservative floor\neta_DEC = 0.49", xy=(float(fl["eta_dec"]), float(fl["Q_E"])),
                    xytext=(0.41, 1.12), color=GOLD, fontsize=8.0,
                    arrowprops=dict(arrowstyle="->", color=GOLD, lw=1.0))
    ax.set_xlim(0.39, 0.81)
    ax.set_ylim(0.70, 1.58)
    ax.set_xlabel("direct-converter efficiency  eta_DEC", fontsize=9.5, color=MUTED)
    ax.set_ylabel("electric gain  Q_E", fontsize=9.5, color=MUTED)
    ax.set_title("Direct-converter dispatch: the electric gain tracks converter efficiency (BU-L1-A10)",
                 fontsize=9.2, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-083_fig2_dec_dispatch.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-083_fig2_dec_dispatch.svg"))
    plt.close(fig)


def fig3_robustness():
    qrows = load("KFE-083_uq_qe.csv")
    q = [float(r["q_e"]) for r in qrows]
    dens = [float(r["density"]) for r in qrows]
    drows = load("KFE-083_uq_drivers.csv")
    names = [r["driver"] for r in drows]
    rho = [float(r["rank_corr"]) for r in drows]
    dom = [r["dominant"] == "yes" for r in drows]

    fig, (axL, axR) = plt.subplots(1, 2, figsize=(9.6, 4.0))

    # (a) electric-gain distribution (frozen-summary normal)
    axL.fill_between(q, 0, dens, color="#e7ecf4", zorder=1)
    axL.plot(q, dens, "-", color=STEEL, lw=2.4, zorder=3)
    axL.axvline(1.0, color=PLASMA, lw=1.6, ls="--", zorder=4)
    axL.text(1.0, 1.02, "Q_E = 1", color=PLASMA_INK, fontsize=8.0, ha="center", va="bottom",
             transform=axL.get_xaxis_transform())
    axL.axvline(1.317, color=GREEN, lw=1.4, ls=":", zorder=4)
    axL.text(1.317, 0.5, "  mean 1.317", color=GREEN, fontsize=8.2, fontweight="bold", va="center")
    axL.text(1.46, 0.86, "std 0.14\nP(Q_E > 1) = 1.0", color=MUTED, fontsize=8.2, va="top")
    axL.set_xlim(0.92, 1.78)
    axL.set_ylim(0, 1.12)
    axL.set_yticks([])
    axL.set_xlabel("electric gain  Q_E", fontsize=9.5, color=MUTED)
    axL.set_title("(a) 40,000-sample Monte-Carlo", fontsize=9.4, color=INK, fontweight="bold", loc="left", pad=8)
    _frame(axL)

    # (b) driver rank-correlation ranking
    y = list(range(len(names)))[::-1]
    colors = [GREEN if d else STEEL for d in dom]
    axR.barh(y, rho, color=colors, height=0.62, zorder=3)
    for yi, v in zip(y, rho):
        axR.text(v + 0.015, yi, f"{v:.2f}", va="center", ha="left", fontsize=8.4,
                 color=INK, fontweight="bold")
    axR.set_yticks(y)
    axR.set_yticklabels(names, fontsize=8.8)
    axR.set_xlim(0, 1.05)
    axR.set_xlabel("rank correlation with Q_E", fontsize=9.5, color=MUTED)
    axR.set_title("(b) design-plane drivers (central-cell beta dominant)",
                  fontsize=9.4, color=INK, fontweight="bold", loc="left", pad=8)
    _frame(axR)

    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-083_fig3_robustness.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-083_fig3_robustness.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_microstability()
    fig2_dec_dispatch()
    fig3_robustness()
    print("KFE-083 figures regenerated into ../figures/ (png + svg).")
