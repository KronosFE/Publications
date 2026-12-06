#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-069 figure generator (Dec 2026 Edition, v2).

Regenerates the four package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-069_fig1_budget.{png,svg}    from  KFE-069_budget.csv
  Figure 2  KFE-069_fig2_masterlaw.{png,svg} from  KFE-069_masterlaw.csv
  Figure 3  KFE-069_fig3_shield.{png,svg}    from  KFE-069_shield.csv
  Figure 4  KFE-069_fig4_tritium.{png,svg}   from  KFE-069_tritium.csv

Brand palette only: Kronos navy, gold/ochre, plasma-pink accent, a green for the
good / selected value. No gradients / glows / teal. Only dependency: matplotlib.

Run:  python3 KFE-069_make_figures.py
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
GREY = "#9aa6b6"


def load(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _frame(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)


def fig1_budget():
    rows = [r for r in load("KFE-069_budget.csv") if r["line"] != "total"]
    # two stacked bars: neutron POWER share and COUNT share, hard (14 MeV) vs soft (2.45 MeV)
    hard = next(r for r in rows if r["line"].startswith("hard"))
    soft = next(r for r in rows if r["line"].startswith("soft"))
    power = [float(hard["power_share_pct"]), float(soft["power_share_pct"])]   # 60, 40
    count = [float(hard["count_share_pct"]), float(soft["count_share_pct"])]   # 21, 79

    fig, ax = plt.subplots(figsize=(7.6, 3.6))
    cats = ["neutron power", "neutron count"]
    x = [0, 1]
    # hard line (navy) bottom, soft line (steel-grey) on top
    ax.bar(x, [power[0], count[0]], width=0.52, color=NAVY, zorder=3, label="hard, 14.03 MeV (D-T self-burn)")
    ax.bar(x, [power[1], count[1]], width=0.52, bottom=[power[0], count[0]], color="#8aa0c0",
           zorder=3, label="soft, 2.45 MeV (D-D)")
    for xi, (h, s) in zip(x, [(power[0], power[1]), (count[0], count[1])]):
        ax.text(xi, h / 2, "%d%%" % round(h), ha="center", va="center", color="#fff", fontsize=11, fontweight="bold")
        ax.text(xi, h + s / 2, "%d%%" % round(s), ha="center", va="center",
                color=INK, fontsize=11, fontweight="bold")
    ax.set_xticks(x)
    ax.set_xticklabels(cats, fontsize=10)
    ax.set_ylim(0, 100)
    ax.set_ylabel("share (%)", fontsize=9.5, color=MUTED)
    ax.set_title("The neutron budget resolves by energy line (BV-07): the 14 MeV minority sets the shield",
                 fontsize=10.0, color=INK, fontweight="bold", loc="left", pad=10)
    ax.legend(fontsize=8.0, loc="upper center", bbox_to_anchor=(0.5, -0.12), frameon=False, ncol=2)
    _frame(ax)
    ax.text(0.5, 0.92, "total P_n 233.95 MW  (f_n 5.44%)", transform=ax.transAxes,
            ha="center", fontsize=8.4, color=MUTED)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-069_fig1_budget.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-069_fig1_budget.svg"))
    plt.close(fig)


def fig2_masterlaw():
    rows = load("KFE-069_masterlaw.csv")
    xs = [float(r["f_burn"]) for r in rows]
    ys = [float(r["P_n_MW"]) for r in rows]
    design = next(r for r in rows if r["point"] == "design")
    dx, dy = float(design["f_burn"]), float(design["P_n_MW"])

    fig, ax = plt.subplots(figsize=(7.6, 4.0))
    ax.plot(xs, ys, "-", color=STEEL, lw=2.2, zorder=3)
    # D-D floor
    ax.axhline(93.5, color=GREEN, lw=1.5, ls="--", zorder=2)
    ax.text(0.005, 97, "D-D floor 93.5 MW (burn-lean)", fontsize=8.0, color=GREEN, va="bottom")
    # design point
    ax.plot([dx], [dy], marker="*", ms=18, color=PLASMA, mec=PLASMA_INK, mew=0.8, zorder=5)
    ax.annotate("design point\nf_burn 0.263, P_n 234 MW", xy=(dx, dy), xytext=(0.12, 150),
                fontsize=8.2, color=PLASMA_INK, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=PLASMA_INK, lw=1.0))
    # burn-lean arrow down the line to the floor
    ax.annotate("", xy=(0.0, 95), xytext=(dx, dy - 6),
                arrowprops=dict(arrowstyle="->", color=GOLD, lw=1.8))
    ax.text(0.085, 112, "burn-lean lever 14.6:1", fontsize=8.2, color=GOLD, rotation=0)

    ax.set_xlim(0, 0.31)
    ax.set_ylim(80, 270)
    ax.set_xlabel("in-situ triton burnup fraction f_burn", fontsize=9.5, color=MUTED)
    ax.set_ylabel("neutron power P_n (MW)", fontsize=9.5, color=MUTED)
    ax.set_title("The master law: P_n = 93.5 [1 + 5.73 f_burn] (BV-07, AG-CX-16)",
                 fontsize=10.2, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    ax.text(0.99, 0.05, "60% neutron cut for a 4.10% fusion-power penalty",
            transform=ax.transAxes, fontsize=7.6, color=MUTED, ha="right")
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-069_fig2_masterlaw.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-069_fig2_masterlaw.svg"))
    plt.close(fig)


def fig3_shield():
    rows = load("KFE-069_shield.csv")
    t = [float(r["thickness_m"]) for r in rows]
    lean = [float(r["dose_lean_uSv_h"]) for r in rows]
    dt = [float(r["dose_DT_uSv_h"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.6, 4.1))
    ax.semilogy(t, dt, "-o", color=GREY, lw=1.8, ms=4, zorder=3, label="same-power D-T source")
    ax.semilogy(t, lean, "-o", color=STEEL, lw=2.2, ms=4.4, zorder=4, label="neutron-lean burner")
    # public dose target
    ax.axhline(0.11, color=PLASMA, lw=1.5, ls="--", zorder=2)
    ax.text(2.02, 0.13, "public target 0.11 uSv/h at 50 m", fontsize=8.0, color=PLASMA_INK, va="bottom")
    # crossings
    ax.plot([2.80], [0.11], marker="o", ms=8, color=GREEN, mec="#1c4a2b", mew=0.8, zorder=6)
    ax.annotate("2.80 m", xy=(2.80, 0.11), xytext=(2.80, 0.9), fontsize=8.4, color=GREEN,
                fontweight="bold", ha="center")
    ax.plot([3.06], [0.11], marker="o", ms=7, color=GREY, mec="#5a6472", mew=0.8, zorder=6)
    ax.annotate("3.06 m", xy=(3.06, 0.11), xytext=(3.24, 0.9), fontsize=8.4, color=MUTED,
                fontweight="bold", ha="center")

    ax.set_xlim(2.0, 3.4)
    ax.set_ylim(1e-3, 1e4)
    ax.set_xlabel("concrete shield thickness (m)", fontsize=9.5, color=MUTED)
    ax.set_ylabel("public dose rate at 50 m (uSv/h, log)", fontsize=9.5, color=MUTED)
    ax.set_title("The exponential shield law: a 14.7x leaner source saves only ~26 cm (MV-CX-28)",
                 fontsize=10.0, color=INK, fontweight="bold", loc="left", pad=10)
    ax.legend(fontsize=8.2, loc="upper right", frameon=False)
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-069_fig3_shield.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-069_fig3_shield.svg"))
    plt.close(fig)


def fig4_tritium():
    rows = load("KFE-069_tritium.csv")
    names = [r["configuration"] for r in rows]
    vals = [float(r["mobile_inventory_g"]) for r in rows]
    colors = [STEEL if "Kronos" in n else GREY for n in names]

    fig, ax = plt.subplots(figsize=(7.6, 2.9))
    y = list(range(len(vals)))[::-1]
    ax.barh(y, vals, color=colors, height=0.5, zorder=3, log=True)
    for yi, v in zip(y, vals):
        lab = "%.1f g" % v if v < 10 else "%.0f g (~1 kg)" % v
        ax.text(v * 1.3, yi, lab, va="center", fontsize=9.4, color=INK, fontweight="bold")
    ax.set_yticks(y)
    ax.set_yticklabels(names, fontsize=8.8)
    ax.set_xlim(1, 1e4)
    ax.set_xlabel("mobile (releasable) tritium inventory (g, log)", fontsize=9.5, color=MUTED)
    ax.set_title("The mobile tritium source term: ~275x smaller than a D-T plant (MV-CX-29)",
                 fontsize=10.0, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-069_fig4_tritium.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-069_fig4_tritium.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_budget()
    fig2_masterlaw()
    fig3_shield()
    fig4_tritium()
    print("KFE-069 figures regenerated into ../figures/ (png + svg).")
