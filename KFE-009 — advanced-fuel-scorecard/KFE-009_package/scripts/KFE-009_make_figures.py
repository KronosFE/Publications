#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-009 (Advanced-fuel scorecard), figure generator (Dec 2026 Edition, v2).

Regenerates the four package figures from the public data in ../data/, with no
network access and no proprietary inputs:

  Figure 1  the reactivity ladder, relative to D-T   (../data/KFE-009_reactivity_ladder.csv)
  Figure 2  the neutron-fraction scorecard           (../data/KFE-009_neutron_fraction.csv)
  Figure 3  the four-branch burner power balance      (../data/KFE-009_branch_power.csv)
  Figure 4  the fuel-mix optimization                 (../data/KFE-009_mix_optimization.csv)

Brand palette only (navy + plasma-pink accent); no gradients, glows, or teal.
The four-fuel palette: D-T navy, D-D steel, D-3He plasma-pink (the selected
burner fuel), p-11B gold.

Run:  python3 KFE-009_make_figures.py      ->  ../figures/KFE-009_fig*.{png,svg}
Requires: matplotlib (the CSV reads with the standard library).
"""
import csv, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.normpath(os.path.join(HERE, "..", "data"))
FIGS = os.path.normpath(os.path.join(HERE, "..", "figures"))

NAVY = "#12233f"
BLUE = "#1e3a6a"
STEEL = "#5a6472"
GOLD = "#b8882e"
PLASMA = "#F24FAA"
INK = "#101724"
MUTED = "#5a6472"
LINE = "#d9dce2"
PANEL = "#eef2f8"

FUEL_COLOR = {"D-T": BLUE, "D-D": STEEL, "D-3He": PLASMA, "p-11B": GOLD}

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "text.color": INK, "axes.edgecolor": MUTED, "axes.labelcolor": INK,
    "xtick.color": MUTED, "ytick.color": MUTED, "figure.facecolor": "white",
    "axes.facecolor": "white", "savefig.facecolor": "white",
})


def rows(name):
    return list(csv.DictReader(open(os.path.join(DATA, name), encoding="utf-8")))


def save(fig, stem):
    for ext in ("png", "svg"):
        fig.savefig(os.path.join(FIGS, f"{stem}.{ext}"), dpi=150, bbox_inches="tight")
    plt.close(fig)


def fig1_reactivity():
    import math
    r = rows("KFE-009_reactivity_ladder.csv")
    labels = [x["fuel"] for x in r]
    rel = [float(x["relative_to_DT"]) for x in r]
    logv = [math.log10(v) for v in rel]  # -3 .. 0
    y = list(range(len(r)))[::-1]
    fig, ax = plt.subplots(figsize=(7.4, 2.9))
    for yi, lv, fuel in zip(y, logv, labels):
        ax.barh(yi, lv + 3.0, left=-3.0, color=FUEL_COLOR.get(fuel, STEEL), height=0.56, zorder=3)
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=10)
    ax.set_xlim(-3.0, 0.15)
    ax.set_xticks([-3, -2, -1, 0])
    ax.set_xticklabels(["0.001", "0.01", "0.1", "1 (D-T)"], fontsize=9)
    ax.set_xlabel("Reactivity as a fraction of the D-T rate (log axis)", fontsize=9)
    ax.set_title("Figure 1 · The reactivity ladder, relative to D-T", fontsize=11, color=NAVY, loc="left", weight="bold")
    notes = {"D-T": "peak 8.95e-22 @ 66.7 keV", "D-D": "low; no tritium",
             "D-3He": "~10% at 50 keV", "p-11B": "<1% at 50 keV"}
    for yi, lv, fuel in zip(y, logv, labels):
        ax.text(lv + 0.05, yi, notes.get(fuel, ""), va="center", fontsize=8.5, color=INK)
    ax.grid(axis="x", color=LINE, lw=0.6, zorder=0)
    ax.spines[["top", "right"]].set_visible(False)
    save(fig, "KFE-009_fig1_reactivity_ladder")


def fig2_neutron_fraction():
    r = rows("KFE-009_neutron_fraction.csv")
    labels = [x["fuel"] for x in r]
    fn = [float(x["f_n_percent"]) for x in r]
    y = list(range(len(r)))[::-1]
    fig, ax = plt.subplots(figsize=(7.4, 2.9))
    for yi, v, fuel in zip(y, fn, labels):
        ax.barh(yi, v, color=FUEL_COLOR.get(fuel, STEEL), height=0.56, zorder=3)
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=10)
    ax.set_xlim(0, 100)
    ax.set_xlabel("Neutron fraction of fusion power (%)", fontsize=9)
    ax.set_title("Figure 2 · The decisive axis: neutron fraction", fontsize=11, color=NAVY, loc="left", weight="bold")
    for yi, v in zip(y, fn):
        lab = f"{v:g}%" if v >= 1 else "<0.2%"
        ax.text(v + 1.5, yi, lab, va="center", fontsize=9, color=INK, weight="bold")
    ax.grid(axis="x", color=LINE, lw=0.6, zorder=0)
    ax.spines[["top", "right"]].set_visible(False)
    save(fig, "KFE-009_fig2_neutron_fraction")


def fig3_branch_power():
    r = [x for x in rows("KFE-009_branch_power.csv") if x["channel"] != "total"]
    fig, ax = plt.subplots(figsize=(7.4, 2.4))
    left = 0.0
    seg_colors = {"D-3He primary": PANEL, "D-D -> p+T": STEEL, "D-D -> n+3He": PLASMA, "catalyzed D-T": BLUE}
    for x in r:
        p = float(x["power_MW"])
        c = seg_colors.get(x["channel"], STEEL)
        ax.barh(0, p, left=left, color=c, height=0.5, edgecolor="#c9d2e0" if c == PANEL else "white", zorder=3)
        left += p
    ax.set_xlim(0, 4298.5)
    ax.set_ylim(-0.7, 0.7)
    ax.set_yticks([])
    ax.set_xlabel("Fusion power by channel (MW); total P_fus = 4298.5 MW", fontsize=9)
    ax.set_title("Figure 3 · The 5.44% is a deuterium residue", fontsize=11, color=NAVY, loc="left", weight="bold")
    ax.text(3868.0 / 2, 0, "D-3He primary\n3868.0 MW · no neutron", ha="center", va="center", fontsize=9, color=INK)
    # legend
    from matplotlib.patches import Patch
    leg = [Patch(facecolor=PANEL, edgecolor="#c9d2e0", label="D-3He primary 3868.0 (0 n)"),
           Patch(facecolor=STEEL, label="D-D->p+T 129.7 (0 n)"),
           Patch(facecolor=PLASMA, label="D-D->n+3He 124.8 (0.749 n)"),
           Patch(facecolor=BLUE, label="catalyzed D-T 176.0 (0.800 n)")]
    ax.legend(handles=leg, loc="upper center", bbox_to_anchor=(0.5, -0.35), ncol=2, fontsize=8, frameon=False)
    ax.text(4298.5, 0.62, "P_n = 234.3 MW · f_n 5.45% (register 233.95 / 5.44%)",
            ha="right", va="center", fontsize=8.5, color=PLASMA, weight="bold")
    ax.spines[["top", "right", "left"]].set_visible(False)
    save(fig, "KFE-009_fig3_branch_power")


def fig4_mix():
    r = rows("KFE-009_mix_optimization.csv")
    x = [float(a["x_he3_fraction"]) for a in r]
    qe = [float(a["Q_E"]) for a in r]
    fn = [float(a["f_n_percent"]) for a in r]
    fig, ax1 = plt.subplots(figsize=(7.4, 3.1))
    ax1.plot(x, qe, color=BLUE, lw=2.4, marker="o", ms=3, zorder=3, label="Q_E (gain)")
    ax1.set_xlabel("Helium-3 fuel-ion fraction  x", fontsize=9)
    ax1.set_ylabel("Engineering gain  Q_E", color=BLUE, fontsize=9)
    ax1.tick_params(axis="y", labelcolor=BLUE)
    ax1.set_ylim(0.8, 1.45)
    ax1.set_xlim(0, 0.55)
    ax2 = ax1.twinx()
    ax2.plot(x, fn, color=PLASMA, lw=2.4, marker="s", ms=3, zorder=3, label="f_n (neutron fraction)")
    ax2.set_ylabel("Neutron fraction  f_n  (%)", color=PLASMA, fontsize=9)
    ax2.tick_params(axis="y", labelcolor=PLASMA)
    ax2.set_ylim(0, 60)
    # design point x=0.30
    ax1.axvline(0.30, color=GOLD, lw=1.4, ls="--", zorder=2)
    ax1.plot(0.30, 1.318, "o", color=BLUE, ms=7, zorder=5)
    ax2.plot(0.30, 5.44, "s", color=PLASMA, ms=7, zorder=5)
    ax1.annotate("frozen design point\nx=0.30 · Q_E 1.318 · f_n 5.44%",
                 xy=(0.30, 1.318), xytext=(0.33, 1.07), fontsize=8.5, color=INK)
    ax1.set_title("Figure 4 · The gain optimum minimizes the neutron burden", fontsize=11, color=NAVY, loc="left", weight="bold")
    ax1.spines[["top"]].set_visible(False)
    ax2.spines[["top"]].set_visible(False)
    save(fig, "KFE-009_fig4_mix_optimization")


if __name__ == "__main__":
    fig1_reactivity()
    fig2_neutron_fraction()
    fig3_branch_power()
    fig4_mix()
    print("KFE-009 figures written to", FIGS)
