#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-048 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-048_fig1_cooling_curves.{png,svg}  from  KFE-048_cooling_curves.csv
  Figure 2  KFE-048_fig2_budget.{png,svg}          from  KFE-048_budget.csv
  Figure 3  KFE-048_fig3_headroom.{png,svg}         from  KFE-048_headroom.csv

Brand palette only: Kronos navy, gold, plasma-pink accent. No gradients / glows / teal.
Only dependency: matplotlib.

Run:  python3 KFE-048_make_figures.py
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


def fig1_cooling_curves():
    # Collisional-radiative cooling curves for tungsten and argon (log-log).
    rows = load("KFE-048_cooling_curves.csv")
    te = [float(r["Te_eV"]) for r in rows]
    w = [float(r["W_Lz_Wm3"]) for r in rows]
    ar = [float(r["Ar_Lz_Wm3"]) for r in rows]
    anc = [int(r["anchor"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.4, 4.0))
    ax.plot(te, w, "-", color=PLASMA, lw=2.4, zorder=3, label="tungsten")
    ax.plot(te, ar, "--", color=STEEL, lw=2.0, zorder=3, label="argon")
    # anchor markers
    for t, v, a in zip(te, w, anc):
        if a:
            ax.plot(t, v, "o", color=PLASMA, ms=6, zorder=4)
    for t, v, a in zip(te, ar, anc):
        if a:
            ax.plot(t, v, "o", color=STEEL, ms=5, zorder=4)
    ax.axvline(15000, color=PLASMA, ls=":", lw=1.2, zorder=2)
    ax.text(15000, 2.6e-31, "15 keV core", color=PLASMA, fontsize=8.3, ha="center")
    ax.annotate("5.70e-32 (core)", xy=(15000, 5.70e-32), xytext=(17000, 9.0e-32),
                fontsize=8.4, color=INK)
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlim(8, 7e4)
    ax.set_ylim(2e-33, 4e-31)
    ax.set_xlabel("Electron temperature (eV, log scale)", fontsize=9.5, color=MUTED)
    ax.set_ylabel("Cooling factor L_z (W m3, log scale)", fontsize=9.5, color=MUTED)
    ax.set_title("Cooling curves: tungsten radiates hard everywhere, argon only at the edge",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    ax.legend(frameon=False, fontsize=9.5, loc="lower center")
    _frame(ax)
    ax.grid(True, which="major", color="#eef2f7", zorder=0)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-048_fig1_cooling_curves.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-048_fig1_cooling_curves.svg"))
    plt.close(fig)


def fig2_budget():
    # The hydrogenic radiation budget and the independent ADAS cross-check.
    rows = load("KFE-048_budget.csv")
    d = {r["component"]: float(r["value_MW"]) for r in rows}
    brems = d["Bremsstrahlung"]
    sync = d["Synchrotron"]
    adas_raw = d["ADAS hydrogenic (raw)"]
    adas_scaled = d["ADAS hydrogenic (scaled)"]

    fig, ax = plt.subplots(figsize=(7.4, 3.6))
    labels = ["P_rad budget", "ADAS hydrogenic", "ADAS x Z_eff"]
    y = [2, 1, 0]
    # stacked P_rad budget
    ax.barh(2, brems, height=0.56, color=NAVY, zorder=3, label="bremsstrahlung 3.117")
    ax.barh(2, sync, height=0.56, left=brems, color=GOLD, zorder=3, label="synchrotron 1.553")
    ax.text(brems + sync + 0.08, 2, f"{brems + sync:.3f} MW", va="center", ha="left",
            fontsize=9.5, color=INK, fontweight="bold")
    ax.barh(1, adas_raw, height=0.56, color=STEEL, zorder=3)
    ax.text(adas_raw + 0.08, 1, f"{adas_raw:.2f} MW", va="center", ha="left", fontsize=9.5, color=INK, fontweight="bold")
    ax.barh(0, adas_scaled, height=0.56, color=PLASMA, zorder=3)
    ax.text(adas_scaled + 0.08, 0, f"~{adas_scaled:.1f} MW", va="center", ha="left", fontsize=9.5, color=INK, fontweight="bold")
    ax.axvline(brems, color=GOLD, ls="--", lw=1.3, zorder=2)
    ax.text(brems, 2.55, "register brems 3.117", color=GOLD, fontsize=8.3, ha="center")
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=9.5, color=INK)
    ax.set_xlim(0, 5.2)
    ax.set_xlabel("Radiated power (MW); the ADAS route is checked against the register bremsstrahlung",
                  fontsize=9.3, color=MUTED)
    ax.set_title("An independent ADAS route confirms the radiation budget within 10 to 20 percent",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    ax.legend(frameon=False, fontsize=8.6, loc="lower right")
    _frame(ax)
    ax.grid(axis="x", color="#eef2f7", zorder=0)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-048_fig2_budget.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-048_fig2_budget.svg"))
    plt.close(fig)


def fig3_headroom():
    # The tungsten core-purity budget: add-on linear in concentration at 0.19 MW per ppm.
    rows = load("KFE-048_headroom.csv")
    cw = [float(r["c_W_ppm"]) for r in rows]
    add = [float(r["added_Prad_MW"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.4, 4.0))
    ax.plot(cw, add, "-", color=GOLD, lw=2.6, zorder=3)
    # budget + 13% reference lines
    ax.axhline(4.670, color=PLASMA, ls="--", lw=1.3, zorder=2)
    ax.text(44, 4.78, "4.670 MW hydrogenic budget", color=PLASMA, fontsize=8.3, ha="right")
    ax.axhline(0.607, color=GOLD, ls=":", lw=1.2, zorder=2)
    ax.text(2, 0.78, "13% of budget", color=GOLD, fontsize=8.3, ha="left")
    # markers
    ax.plot(3, 0.57, "o", color=GOLD, ms=7, zorder=5)
    ax.annotate("3 ppm -> < 0.6 MW", xy=(3, 0.57), xytext=(5.5, 1.5), fontsize=8.6, color=INK,
                arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.8))
    ax.plot(42, 7.98, "o", color=PLASMA, ms=8, zorder=5)
    ax.annotate("42 ppm -> ~7.9 MW (~2.7x)", xy=(42, 7.98), xytext=(16, 7.4), fontsize=8.6, color=INK,
                arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.8))
    ax.set_xlim(0, 45)
    ax.set_ylim(0, 8.6)
    ax.set_xlabel("Core tungsten concentration (ppm)", fontsize=9.5, color=MUTED)
    ax.set_ylabel("Impurity radiated-power add-on (MW)", fontsize=9.5, color=MUTED)
    ax.set_title("The tungsten core-purity budget: 0.19 MW per ppm, hence a 3 ppm target",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    ax.grid(color="#eef2f7", zorder=0)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-048_fig3_headroom.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-048_fig3_headroom.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_cooling_curves()
    fig2_budget()
    fig3_headroom()
    print("KFE-048 figures regenerated into ../figures/ (png + svg).")
