#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-030 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-030_fig1_budget.{png,svg}         from  KFE-030_budget.csv
  Figure 2  KFE-030_fig2_refrigeration.{png,svg}  from  KFE-030_refrigeration.csv
  Figure 3  KFE-030_fig3_stress.{png,svg}         from  KFE-030_quench.csv

Brand palette only: Kronos navy, gold, plasma-pink accent. No gradients / glows / teal.
Only dependency: matplotlib.

Run:  python3 KFE-030_make_figures.py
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


def fig1_budget():
    rows = load("KFE-030_budget.csv")
    burdens = [r for r in rows if r["kind"] == "burden"]
    
    labels = [r["option"] for r in burdens]
    vals = [float(r["value"]) for r in burdens]
    # resistive gold, hybrid steel, HTS plasma accent
    colors = [GOLD, STEEL, PLASMA]

    fig, ax = plt.subplots(figsize=(7.4, 3.9))
    ypos = list(range(len(vals)))[::-1]
    ax.barh(ypos, vals, height=0.62, color=colors[:len(vals)], zorder=3)
    ax.set_xscale("log")
    ax.set_xlim(1, 600)
    ax.set_yticks(ypos)
    ax.set_yticklabels(labels, fontsize=9)
    for y, v in zip(ypos, vals):
        ax.text(v * 1.18, y, f"{v:g} MW", va="center", fontsize=9.5, color=INK, fontweight="bold")
    
    # refrigeration input of the 5 MW HTS load: 55 MW (all at 80 K, 11 W/W) to 1315 MW (all at 4.5 K, 263 W/W)
    ax.annotate("", xy=(600, ypos[2] - 0.42), xytext=(55, ypos[2] - 0.42),
                arrowprops=dict(arrowstyle="->", color="#9b2f6e", lw=1.2))
    ax.text(600, ypos[2] - 0.39, "HTS input 55 MW (all 80 K) to 1.3 GW (all 4.5 K)", color="#9b2f6e",
            fontsize=8.5, fontweight="bold", ha="right", va="bottom")

    ax.set_xlabel(r"centrepost thermal burden  (MW, log scale)", fontsize=9.5, color=MUTED)
    ax.set_title("Centrepost thermal budget by conductor choice",
                 fontsize=11.5, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-030_fig1_budget.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-030_fig1_budget.svg"))
    plt.close(fig)


def fig2_refrigeration():
    rows = load("KFE-030_refrigeration.csv")
    stages = [r["stage"] for r in rows]
    ideal = [float(r["ideal_penalty_WperW"]) for r in rows]
    real = [float(r["real_penalty_WperW"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.2, 3.9))
    x = list(range(len(stages)))
    w = 0.38
    ax.bar([i - w / 2 for i in x], ideal, width=w, color=STEEL, zorder=3, label="Carnot bound")
    ax.bar([i + w / 2 for i in x], real, width=w, color=PLASMA, zorder=3,
           label=r"real plant ($\eta_2$ = 0.25)")
    ax.set_yscale("log")
    ax.set_ylim(1, 600)
    for i, (iv, rv) in enumerate(zip(ideal, real)):
        ax.text(i - w / 2, iv * 1.12, f"{iv:g}", ha="center", fontsize=8.5, color=STEEL)
        ax.text(i + w / 2, rv * 1.12, f"{rv:g}", ha="center", fontsize=8.5, color="#9b2f6e", fontweight="bold")
    ax.set_xticks(x)
    ax.set_xticklabels(stages, fontsize=9)
    # the 24x-cheaper annotation between 4.5 K and 80 K real penalties
    ax.annotate("", xy=(2 + w / 2, real[2]), xytext=(0 + w / 2, real[0]),
                arrowprops=dict(arrowstyle="<->", color="#9b2f6e", lw=1.2,
                                connectionstyle="arc3,rad=0.16"))
    ax.text(1.0, 150, "80 K interception ~24x cheaper", color="#9b2f6e",
            fontsize=9, fontweight="bold", ha="center")

    ax.set_ylabel(r"specific input power  (W per W lifted, log)", fontsize=9.5, color=MUTED)
    ax.set_title("Refrigeration: the Carnot penalty by temperature stage",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.legend(loc="upper right", fontsize=8.5, frameon=False)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-030_fig2_refrigeration.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-030_fig2_refrigeration.svg"))
    plt.close(fig)


def fig3_stress():
    rows = load("KFE-030_quench.csv")
    curve = [(float(r["T_hot_K"]), float(r["sigma_vM_MPa"])) for r in rows if r["kind"] == "stress"]
    curve.sort()
    ts = [p[0] for p in curve]
    ss = [p[1] for p in curve]
    allow = [float(r["sigma_vM_MPa"]) for r in rows if r["kind"] == "limit"][0]

    fig, ax = plt.subplots(figsize=(7.2, 3.9))
    ax.plot(ts, ss, "-", color=STEEL, lw=2.4, zorder=3,
            label="combined thermal + EM von Mises")
    # EM floor
    ax.plot([4.5], [84], "o", ms=7, color=MUTED, zorder=5)
    ax.text(10, 84 - 24, "EM self-field floor 84 MPa", color=MUTED, fontsize=8.5)
    # capped hot-spot at 63 K (good; plasma accent)
    ax.plot([63], [245], "*", ms=18, color=PLASMA, zorder=6)
    ax.text(70, 245 - 6, "63 K hot-spot: 245 MPa (SF 3.3)", color="#9b2f6e", fontsize=9, fontweight="bold")
    # uncapped hot-spot at 200 K (gold-warn)
    ax.plot([200], [476], "s", ms=10, color=GOLD, zorder=6)
    ax.text(200, 476 + 26, "200 K hot-spot: 476 MPa (SF 1.7)", color=GOLD, fontsize=9, ha="right")
    # allowable
    ax.axhline(allow, color="#9aa6b6", lw=1.3, ls="--", zorder=2)
    ax.text(5, allow + 12, f"structural allowable {allow:g} MPa", color="#6b7686", fontsize=8.5)

    ax.set_xlim(0, 230)
    ax.set_ylim(0, 880)
    ax.set_xlabel(r"quench hot-spot temperature  $T_{hot}$  (K)", fontsize=9.5, color=MUTED)
    ax.set_ylabel(r"von Mises stress  $\sigma_{vM}$  (MPa)", fontsize=9.5, color=MUTED)
    ax.set_title("Cryogenic-structural coupling: detection speed is the structural margin",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.legend(loc="lower right", fontsize=8.5, frameon=False)
    ax.text(0, -0.30, "Anchors: EM floor 84 MPa (QS-09); 63 K -> 245 MPa SF 3.3, 200 K -> 476 MPa SF 1.7 (QS-11); allowable 800 MPa.",
            fontsize=7.4, color=MUTED, transform=ax.get_xaxis_transform())
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-030_fig3_stress.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-030_fig3_stress.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_budget()
    fig2_refrigeration()
    fig3_stress()
    print("KFE-030 figures regenerated into ../figures/ (png + svg).")
