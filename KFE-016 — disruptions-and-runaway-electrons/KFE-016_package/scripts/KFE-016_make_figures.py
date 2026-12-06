#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-016 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-016_fig1_cq.{png,svg}        from  KFE-016_cq_tau.csv
  Figure 2  KFE-016_fig2_runaway.{png,svg}   from  KFE-016_fields.csv, KFE-016_avalanche.csv
  Figure 3  KFE-016_fig3_loads.{png,svg}     from  KFE-016_loads.csv

Brand palette only: Kronos navy, steel, gold, plasma-pink accent. No gradients / glows / teal.
Only dependency: matplotlib.

Run:  python3 KFE-016_make_figures.py
"""
import csv, math, os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.normpath(os.path.join(HERE, "..", "data"))
FIG = os.path.normpath(os.path.join(HERE, "..", "figures"))
os.makedirs(FIG, exist_ok=True)

NAVY = "#12233f"
STEEL = "#1e3a6a"
GOLD = "#b8882e"
PLASMA = "#F24FAA"
INK = "#1b2431"
MUTED = "#5a6472"
WASH = "#eef2f8"

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 9, "axes.edgecolor": MUTED,
    "axes.labelcolor": INK, "text.color": INK, "xtick.color": MUTED, "ytick.color": MUTED,
    "axes.linewidth": 0.8, "figure.dpi": 140,
})


def load(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def save(fig, stem):
    for ext in ("png", "svg"):
        fig.savefig(os.path.join(FIG, f"{stem}.{ext}"), bbox_inches="tight", facecolor="white")
    plt.close(fig)


# ---------------------------------------------------------------- Figure 1
def fig1_cq():
    rows = load("KFE-016_cq_tau.csv")
    Te = [float(r["T_e_eV"]) for r in rows]
    z1 = [float(r["tau_CQ_ms_Zeff1"]) for r in rows]
    z2 = [float(r["tau_CQ_ms_Zeff2"]) for r in rows]
    z3 = [float(r["tau_CQ_ms_Zeff3"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.2, 3.1))
    ax.axhspan(7, 19, color=PLASMA, alpha=0.12, zorder=0)
    ax.axvspan(5, 10, color=GOLD, alpha=0.10, zorder=0)
    ax.plot(Te, z1, color=STEEL, lw=2.2, label="Z_eff = 1")
    ax.plot(Te, z2, color=GOLD, lw=2.2, label="Z_eff = 2")
    ax.plot(Te, z3, color=MUTED, lw=1.6, ls="--", label="Z_eff = 3")
    ax.axhline(7, color=PLASMA, lw=1.1, ls=":")
    ax.text(29, 7, "7 ms deadline", color=PLASMA, fontsize=8, ha="right", va="bottom", fontweight="bold")
    ax.text(7.5, 36, "frozen band\n7-19 ms  (5-10 eV)", color=MUTED, fontsize=8, ha="center")
    ax.set_xlim(3, 30)
    ax.set_ylim(0, 40)
    ax.set_xlabel("post-thermal-quench electron temperature  T_e  (eV)")
    ax.set_ylabel("current-quench time  tau_CQ  (ms)")
    ax.set_title("The current-quench clock sets the mitigation deadline", fontsize=10,
                 color=INK, fontweight="bold", loc="left")
    ax.legend(frameon=False, fontsize=8, loc="upper left")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    save(fig, "KFE-016_fig1_cq")


# ---------------------------------------------------------------- Figure 2
def fig2_runaway():
    fields = load("KFE-016_fields.csv")
    labels = [f["symbol"].replace("_", " ") for f in fields]
    vals = [float(f["value"]) for f in fields]
    colors = [STEEL, GOLD, MUTED, PLASMA]

    fig, (axa, axb) = plt.subplots(1, 2, figsize=(7.4, 3.2), gridspec_kw={"width_ratios": [1.15, 1]})

    # (a) field hierarchy on a log scale
    y = range(len(labels))
    axa.barh(list(y), vals, color=colors, height=0.6, zorder=3)
    axa.set_xscale("log")
    axa.set_xlim(0.1, 1000)
    axa.set_yticks(list(y))
    axa.set_yticklabels(["E_c  0.31", "E_c,eff  ~1.1", "E_D  ~9.3", "E_par  345"], fontsize=8)
    axa.set_xlabel("parallel field  (V/m, log)")
    axa.set_title("Field hierarchy: the drive sits far above threshold", fontsize=9,
                  color=INK, fontweight="bold", loc="left")
    axa.text(345, 3.35, "E_par/E_c ~ 1128\nE_par/E_c,eff ~ 280", color=PLASMA, fontsize=8,
             ha="right", va="bottom", fontweight="bold")
    for s in ("top", "right"):
        axa.spines[s].set_visible(False)

    # (b) avalanche gain vs e-foldings
    av = load("KFE-016_avalanche.csv")
    N = [float(r["N_efoldings"]) for r in av]
    gain = [float(r["gain_e_to_N"]) for r in av]
    axb.plot(N, gain, color=NAVY, lw=2.2, zorder=3)
    axb.axvspan(20, 39, color=PLASMA, alpha=0.12, zorder=0)
    axb.set_yscale("log")
    axb.set_xlim(0, 40)
    axb.set_ylim(1, 1e18)
    axb.set_xlabel("avalanche e-foldings  N")
    axb.set_ylabel("multiplication  e^N")
    axb.set_title("A mA seed saturates the beam (6.8 MA)", fontsize=9,
                  color=INK, fontweight="bold", loc="left")
    axb.text(29.5, 2e9, "frozen 20-39", color=MUTED, fontsize=8, ha="center")
    for s in ("top", "right"):
        axb.spines[s].set_visible(False)

    fig.tight_layout()
    save(fig, "KFE-016_fig2_runaway")


# ---------------------------------------------------------------- Figure 3
def fig3_loads():
    fig, (axa, axb) = plt.subplots(1, 2, figsize=(7.4, 3.0), gridspec_kw={"width_ratios": [1, 1]})

    # (a) energy budget: magnetic vs thermal
    axa.bar([0], [119], width=0.55, color=STEEL, zorder=3, label="poloidal magnetic")
    axa.bar([1], [21], width=0.55, color=GOLD, zorder=3, label="plasma thermal")
    axa.bar([2], [140], width=0.55, color=NAVY, zorder=3, label="total")
    for x, v in [(0, 119), (1, 21), (2, 140)]:
        axa.text(x, v + 3, f"{v} MJ", ha="center", va="bottom", fontsize=8, fontweight="bold", color=INK)
    axa.set_xticks([0, 1, 2])
    axa.set_xticklabels(["magnetic", "thermal", "total"], fontsize=8)
    axa.set_ylim(0, 165)
    axa.set_ylabel("stored energy  (MJ)")
    axa.set_title("Energy budget: magnetic dominates ~6:1", fontsize=9,
                  color=INK, fontweight="bold", loc="left")
    for s in ("top", "right"):
        axa.spines[s].set_visible(False)

    # (b) halo load
    axb.barh([1], [0.35], color=PLASMA, height=0.45, zorder=3)
    axb.barh([0], [1.0], color=WASH, edgecolor=MUTED, height=0.45, zorder=2)
    axb.barh([1], [0.35], color=PLASMA, height=0.45, zorder=3)
    axb.set_yticks([0, 1])
    axb.set_yticklabels(["plasma current\n9.66 MA", "halo current\n3.38 MA"], fontsize=8)
    axb.set_xlim(0, 1.05)
    axb.set_xlabel("fraction of plasma current")
    axb.text(0.36, 1, "f_h 0.35", color=PLASMA, fontsize=9, va="center", ha="left", fontweight="bold")
    axb.text(0.5, -0.75, "outboard line force ~ 17 MN/m  (I_h crossing B_phi ~ 5 T)",
             color=MUTED, fontsize=7.5, ha="center")
    axb.set_title("Halo load: 0.35 I_p reacts on the vessel", fontsize=9,
                  color=INK, fontweight="bold", loc="left")
    for s in ("top", "right"):
        axb.spines[s].set_visible(False)

    fig.tight_layout()
    save(fig, "KFE-016_fig3_loads")


if __name__ == "__main__":
    fig1_cq()
    fig2_runaway()
    fig3_loads()
    print("figures written to", FIG)
