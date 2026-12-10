#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-051 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-051_fig1_power_balance.{png,svg}  from  KFE-051_power_balance.csv
  Figure 2  KFE-051_fig2_cascade.{png,svg}        from  KFE-051_cascade.csv
  Figure 3  KFE-051_fig3_decay_heat.{png,svg}     from  KFE-051_decay_heat.csv

Brand palette only: Kronos navy, gold, plasma-pink accent, one green for the coolant
removal. No gradients / glows / teal. Only dependency: matplotlib.

Run:  python3 KFE-051_make_figures.py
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
GREEN = "#2f7a44"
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


def fig1_power_balance():
    # The closed coolant balance: three contributions stack to P_th, the coolant removes the same power.
    rows = load("KFE-051_power_balance.csv")
    contrib = [r for r in rows if r["kind"] == "contribution"]
    removal = next(r for r in rows if r["kind"] == "removal")
    cvals = [float(r["value_MW"]) for r in contrib]
    clabels = [r["label"].split(" (")[0] for r in contrib]
    ccolors = [STEEL, GOLD, PLASMA]
    p_th = sum(cvals)
    p_fus = 85.04

    fig, ax = plt.subplots(figsize=(7.6, 3.4))
    # recovered P_th as a stacked horizontal bar
    left = 0.0
    for v, lab, c in zip(cvals, clabels, ccolors):
        ax.barh(1, v, left=left, height=0.52, color=c, zorder=3,
                label=f"{lab} ({v:.1f} MW)")
        ax.text(left + v / 2, 1, f"{v:.1f}", va="center", ha="center",
                fontsize=9, color="#fff" if c != PLASMA else "#2a0a1b", fontweight="bold")
        left += v
    ax.text(p_th + 2, 1, f"P_th = {p_th:.1f} MW  (M_E = 1.119)", va="center", ha="left",
            fontsize=9.5, color=INK, fontweight="bold")
    # coolant removal
    ax.barh(0, float(removal["value_MW"]), height=0.52, color=GREEN, zorder=3)
    ax.text(float(removal["value_MW"]) + 2, 0, "coolant removal = 95.2 MW", va="center", ha="left",
            fontsize=9.5, color=INK, fontweight="bold")
    ax.axvline(p_fus, color=STEEL, ls="--", lw=1.3, zorder=2)
    ax.text(p_fus, 1.75, f"P_fus {p_fus:.2f} MW", fontsize=8.6, color=STEEL, ha="center", va="bottom")
    ax.set_yticks([1, 0])
    ax.set_yticklabels(["Recovered P_th", "Coolant removal"], fontsize=9.5, color=INK)
    ax.set_xlim(0, 118)
    ax.set_ylim(-0.6, 1.9)
    ax.set_xlabel("Thermal power (MW); removal equals recovery, the balance closes to the first digit",
                  fontsize=9.5, color=MUTED)
    ax.set_title("The closed blanket coolant balance: 74.6 + 17.0 + 3.6 = 95.2 MW, removed exactly",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    ax.legend(fontsize=8, loc="lower right", frameon=False)
    _frame(ax)
    ax.grid(axis="x", color="#eef2f7", zorder=0)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-051_fig1_power_balance.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-051_fig1_power_balance.svg"))
    plt.close(fig)


def fig2_cascade():
    # The divertor mitigation cascade: the required argon seed falls as levers stack.
    rows = load("KFE-051_cascade.csv")
    vals = [float(r["argon_seed_pct"]) for r in rows]
    tags = [r["seed_label"] for r in rows]
    terms = [r["term_acted_on"] for r in rows]
    labels = ["single\nnull", "+ Super-X", "+ double null", "+ snowflake"]
    x = list(range(len(rows)))

    fig, ax = plt.subplots(figsize=(7.4, 3.8))
    ax.bar(x, vals, width=0.6, color=[GOLD, GOLD, PLASMA, PLASMA], zorder=3)
    for xi, v, t, tm in zip(x, vals, tags, terms):
        ax.text(xi, v + 0.12, t, ha="center", va="bottom", fontsize=10, color=INK, fontweight="bold")
        ax.text(xi, v + 0.48, tm, ha="center", va="bottom", fontsize=8.0, color=MUTED)
    ax.axhline(1.0, color=PLASMA, ls="--", lw=1.1, zorder=2)
    ax.text(len(rows) - 0.5, 2.2, "dashed line 1%: toward a core-tolerable seed", fontsize=8.2, color=PLASMA,
            ha="right", va="bottom")
    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=9, color=INK)
    ax.set_ylim(0, 7.6)
    ax.set_ylabel("Required core argon seed (%)", fontsize=9.5, color=MUTED)
    ax.set_title("The divertor mitigation cascade: required argon seed 6.4% to about 0.5%",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    ax.grid(axis="y", color="#eef2f7", zorder=0)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-051_fig2_cascade.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-051_fig2_cascade.svg"))
    plt.close(fig)


def fig3_decay_heat():
    # The walk-away decay-heat transient on a logarithmic time axis.
    rows = load("KFE-051_decay_heat.csv")
    t = [float(r["time_s"]) for r in rows]
    p = [float(r["decay_heat_MW"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.4, 3.6))
    ax.plot(t, p, color=PLASMA, lw=2.4, zorder=3)
    for r in rows:
        if r["anchor"] == "frozen":
            ti, pi = float(r["time_s"]), float(r["decay_heat_MW"])
            ax.plot([ti], [pi], "o", color=PLASMA, ms=7, zorder=4)
            lab = f"{pi:.2f} MW" if ti < 10 else f"{pi*1000:.0f} kW"
            ax.annotate(f"{lab}\n({r['time_label']})", (ti, pi),
                        textcoords="offset points", xytext=(10, 6) if ti < 10 else (-10, 10),
                        ha="left" if ti < 10 else "right", fontsize=9, color=INK, fontweight="bold")
    ax.set_xscale("log")
    ax.set_xlim(0.9, 1e5)
    ax.set_ylim(0, 1.05)
    ax.set_xlabel("Time after shutdown (s, log scale); P_d(t) = 0.95 (t/1s)^-0.203 MW",
                  fontsize=9.5, color=MUTED)
    ax.set_ylabel("Decay heat (MW)", fontsize=9.5, color=MUTED)
    ax.set_title("The walk-away decay heat: 0.95 MW at 1 s to 95 kW at 1 day; structure held <= 710 C",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    _frame(ax)
    ax.grid(color="#eef2f7", zorder=0)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-051_fig3_decay_heat.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-051_fig3_decay_heat.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_power_balance()
    fig2_cascade()
    fig3_decay_heat()
    print("KFE-051 figures regenerated into ../figures/ (png + svg).")
