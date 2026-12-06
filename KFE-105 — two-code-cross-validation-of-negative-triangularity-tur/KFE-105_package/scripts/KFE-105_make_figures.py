#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-105 figure generator (Dec 2026 Edition, v2).

Regenerates the four package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-105_fig1_flux.{png,svg}     from  KFE-105_flux.csv
  Figure 2  KFE-105_fig2_etg.{png,svg}      from  KFE-105_etg_ladder.csv
  Figure 3  KFE-105_fig3_dimits.{png,svg}   from  KFE-105_dimits.csv
  Figure 4  KFE-105_fig4_summary.{png,svg}  from  KFE-105_xval_summary.csv

Brand palette only: Kronos navy, gold, plasma-pink accent. No gradients / glows / teal.
Negative triangularity (the design branch) is drawn in Kronos steel/navy; the
positive-triangularity comparator in grey; the operating / design marker in plasma-pink.
Only dependency: matplotlib.

Run:  python3 KFE-105_make_figures.py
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
PLASMA = "#F24FAA"
PINK_INK = "#9b2f6e"
INK = "#1b2431"
MUTED = "#5a6472"
GREY = "#9aa6b6"
WASH = "#f1ecf6"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "svg.fonttype": "none",
    "axes.edgecolor": MUTED,
    "axes.labelcolor": INK,
    "xtick.color": MUTED,
    "ytick.color": MUTED,
    "text.color": INK,
})


def load(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def save(fig, stem):
    os.makedirs(FIG, exist_ok=True)
    fig.savefig(os.path.join(FIG, stem + ".png"), dpi=150, bbox_inches="tight", facecolor="white")
    fig.savefig(os.path.join(FIG, stem + ".svg"), bbox_inches="tight", facecolor="white")
    plt.close(fig)


def fig1_flux():
    rows = load("KFE-105_flux.csv")
    ion = {r["triangularity"]: float(r["Q_gyrobohm"]) for r in rows if r["scale"] == "ion"}
    etg = {r["triangularity"]: float(r["Q_gyrobohm"]) for r in rows if r["scale"] == "ETG"}
    fig, ax = plt.subplots(figsize=(8.2, 4.4))
    groups = ["ion scale\n(real mass)", "electron scale\n(ETG, a/L_Te = 3.0)"]
    x = [0, 1.5]
    w = 0.46
    nt = [ion["NT"], etg["NT"]]
    pt = [ion["PT"], etg["PT"]]
    ax.bar([xi - w / 2 for xi in x], nt, width=w, color=STEEL, zorder=3,
           label="negative triangularity (design)")
    ax.bar([xi + w / 2 for xi in x], pt, width=w, color=GREY, zorder=3,
           label="positive triangularity (comparator)")
    for xi, v in zip([xi - w / 2 for xi in x], nt):
        ax.text(xi, v + 2.0, f"{v:g}", ha="center", va="bottom", fontsize=10,
                color=PINK_INK, fontweight="bold")
    for xi, v in zip([xi + w / 2 for xi in x], pt):
        ax.text(xi, v + 2.0, f"{v:g}", ha="center", va="bottom", fontsize=10, color=MUTED)
    ax.annotate("38 to 42% suppression", xy=(x[0], ion["NT"]), xytext=(x[0], 90),
                ha="center", fontsize=9.5, color=PINK_INK)
    ax.annotate("79 to 80% suppression", xy=(x[1], etg["NT"]), xytext=(x[1], 128),
                ha="center", fontsize=9.5, color=PINK_INK)
    ax.set_xticks(x)
    ax.set_xticklabels(groups, fontsize=10)
    ax.set_ylabel("saturated heat flux  Q  (gyro-Bohm units)")
    ax.set_ylim(0, 150)
    ax.set_title("CGYRO nonlinear heat flux: negative vs positive triangularity",
                 fontsize=12.5, color=NAVY, fontweight="bold", loc="left")
    ax.legend(frameon=False, fontsize=9.2, loc="upper left")
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", color="#e3e6ea", zorder=0)
    save(fig, "KFE-105_fig1_flux")


def fig2_etg():
    rows = load("KFE-105_etg_ladder.csv")
    g = [float(r["aLTe"]) for r in rows]
    nt = [float(r["Qe_NT"]) for r in rows]
    pt = [float(r["Qe_PT"]) for r in rows]
    fig, ax = plt.subplots(figsize=(8.0, 4.4))
    ax.plot(g, pt, "-o", color=GREY, lw=2.4, ms=6, zorder=3,
            label="positive triangularity")
    ax.plot(g, nt, "-o", color=STEEL, lw=2.8, ms=6, zorder=4,
            label="negative triangularity")
    ax.fill_between(g, nt, pt, color=WASH, zorder=1)
    ax.annotate("essentially quiet\nQe = 0.21", xy=(2.0, 0.21), xytext=(2.02, 40),
                fontsize=9, color=PINK_INK,
                arrowprops=dict(arrowstyle="->", color=PINK_INK, lw=1.1))
    ax.set_xlabel("electron temperature gradient  a/L$_{Te}$")
    ax.set_ylabel("ETG heat flux  Q$_e$  (gyro-Bohm units)")
    ax.set_title("Electron-scale (ETG) suppression: near-total at low drive, 79-80% above",
                 fontsize=12.5, color=NAVY, fontweight="bold", loc="left")
    ax.set_xlim(1.9, 3.1)
    ax.set_ylim(-5, 160)
    ax.legend(frameon=False, fontsize=9.4, loc="upper left")
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(color="#e3e6ea", zorder=0)
    save(fig, "KFE-105_fig2_etg")


def fig3_dimits():
    rows = load("KFE-105_dimits.csv")
    g = [float(r["aLT"]) for r in rows]
    q = [float(r["Qi_gyrobohm"]) for r in rows]
    fig, ax = plt.subplots(figsize=(8.12, 4.58))
    ax.axvspan(2.0, 2.3, color="#efe6cf", zorder=1, label="Dimits knee (2.0 to 2.3)")
    ax.semilogy(g, q, "-o", color=STEEL, lw=2.8, ms=6, zorder=4)
    ax.axvline(1.30, color=PLASMA, lw=1.9, ls="--", zorder=5)
    ax.text(1.30, 150, "operating point\na/L$_T$ = 1.30", ha="center", va="top",
            fontsize=9.2, color=PINK_INK, fontweight="bold")
    ax.text(2.7, 2.2, "flux rises ~430x\nabove the knee", fontsize=9.2, color=NAVY)
    ax.set_xlabel("ion temperature gradient  a/L$_T$")
    ax.set_ylabel("ion gyro-Bohm heat flux  Q$_i$  (log scale)")
    ax.set_title("Transport stiffness: the sub-Dimits quiet basin and the knee",
                 fontsize=12.5, color=NAVY, fontweight="bold", loc="left")
    ax.set_xlim(1.1, 3.6)
    ax.set_ylim(0.01, 300)
    ax.legend(frameon=False, fontsize=9.2, loc="lower right")
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(which="both", color="#eef0f3", zorder=0)
    save(fig, "KFE-105_fig3_dimits")


def fig4_summary():
    rows = load("KFE-105_xval_summary.csv")
    labels = [r["measure"] for r in rows]
    lo = [float(r["suppression_low"]) for r in rows]
    hi = [float(r["suppression_high"]) for r in rows]
    fig, ax = plt.subplots(figsize=(8.52, 4.46))
    y = list(range(len(rows)))[::-1]
    for yi, a, b in zip(y, lo, hi):
        ax.plot([a, b], [yi, yi], color=STEEL, lw=8, solid_capstyle="round", zorder=3)
        mid = (a + b) / 2
        ax.text(b + 1.5, yi, f"{a:g} to {b:g}%", va="center", fontsize=9.2, color=PINK_INK)
    ax.axvline(0, color=MUTED, lw=1.0, zorder=2)
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=9.6)
    ax.set_xlim(0, 100)
    ax.set_xlabel("suppression of turbulence at negative vs positive triangularity (%)")
    ax.set_title("Every independent measure places the suppression well above zero",
                 fontsize=12, color=NAVY, fontweight="bold", loc="left")
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="x", color="#e3e6ea", zorder=0)
    save(fig, "KFE-105_fig4_summary")


def main():
    fig1_flux()
    fig2_etg()
    fig3_dimits()
    fig4_summary()
    print("KFE-105: 4 figures written to", os.path.relpath(FIG))


if __name__ == "__main__":
    main()
