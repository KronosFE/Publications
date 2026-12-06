#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-108 figure generator (Dec 2026 Edition, v2).

Regenerates the four package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-108_fig1_margins.{png,svg}  from  KFE-108_margins.csv
  Figure 2  KFE-108_fig2_w1.{png,svg}       from  KFE-108_w1_currentdrive.csv
  Figure 3  KFE-108_fig3_tbr.{png,svg}       from  KFE-108_tbr_stack.csv
  Figure 4  KFE-108_fig4_plug.{png,svg}      from  KFE-108_plug_alt.csv

Every headline is a conservative reduced-order screening bound, not a banked
high-fidelity result. Brand palette only: Kronos navy, gold, plasma-pink accent.
No gradients / glows / teal. Only dependency: matplotlib.

Run:  python3 KFE-108_make_figures.py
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
GREEN = "#2f7a44"
BLUE = "#2f5c9e"
INK = "#1b2431"
MUTED = "#5a6472"
GREY = "#9aa6b6"


def load(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def fig1_margins():
    rows = load("KFE-108_margins.csv")
    labels = [r["gate"] for r in rows]
    margin = [float(r["margin"]) for r in rows]
    binds = [r["binds"] == "yes" for r in rows]
    machines = [r["machine"] for r in rows]
    cols = []
    for b, m in zip(binds, machines):
        if not b:
            cols.append(GREY)
        elif m == "burner":
            cols.append(GOLD)
        else:
            cols.append(STEEL)

    fig, ax = plt.subplots(figsize=(8.6, 4.4))
    ypos = list(range(len(margin)))[::-1]
    for y, v, c in zip(ypos, margin, cols):
        ax.barh(y, v, height=0.6, color=c, zorder=3)
    ax.axvline(1.0, color=PLASMA, lw=1.8, ls="--", zorder=4)
    ax.text(1.0, max(ypos) + 0.35, "pass threshold = 1", color=PINK_INK,
            fontsize=8.6, ha="center", va="bottom", fontweight="bold")
    ax.set_xlim(0, 1.32)
    ax.set_yticks(ypos)
    ax.set_yticklabels(labels, fontsize=8.8)
    tags = []
    for v, b in zip(margin, binds):
        tags.append(("binds " if b else "clears ") + f"{v:.2f}")
    for y, v, t, b in zip(ypos, margin, tags, binds):
        ax.text(v + 0.02, y, t, va="center", fontsize=8.4,
                color=(PINK_INK if b else MUTED), fontweight="bold" if b else "normal")
    ax.set_xlabel("normalised gate margin (achieved / pass threshold)", fontsize=9.5, color=MUTED)
    ax.set_title("Binding-margin map at the frozen design point",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.text(0.0, -0.22, "Four gates bind: the breeder current-drive (0.72), tritium closure (0.98) and materials-test rate (0.96), and the burner plug-density entry gate (attainable/required ratio 1/16). Each gate is normalised to its own pass threshold (BR-CX-07, BR-L1-A5, BR-SX-02, AG-CX-02).",
            fontsize=6.8, color=MUTED, transform=ax.get_xaxis_transform(), wrap=True)
    fig.subplots_adjust(left=0.235, right=0.975, bottom=0.2, top=0.9)
    fig.savefig(os.path.join(FIG, "KFE-108_fig1_margins.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-108_fig1_margins.svg"))
    plt.close(fig)


def fig2_w1():
    rows = load("KFE-108_w1_currentdrive.csv")
    d = {r["quantity"]: r for r in rows}
    p_base = float(d["P_CD baseline"]["value"])
    p_fus = float(d["P_fus"]["value"])
    p_adv = float(d["P_CD advanced"]["value"])

    fig, ax = plt.subplots(figsize=(7.8, 4.4))
    xs = [0, 1]
    ax.set_xlim(-0.62, 1.95)
    ax.bar(xs[0], p_base, width=0.52, color=STEEL, zorder=3)
    ax.bar(xs[1], p_adv, width=0.52, color=BLUE, zorder=3)
    ax.axhline(p_fus, color=PLASMA, lw=1.8, ls="--", zorder=4)
    ax.text(-0.57, p_fus + 1.8, "fusion power 85.04 MW", color=PINK_INK, fontsize=8.6,
            ha="left", va="bottom", fontweight="bold")
    ax.text(0, p_base + 2.5, "118.5 MW", ha="center", va="bottom", color=STEEL, fontsize=9.5, fontweight="bold")
    ax.text(1, p_adv + 2.5, "50 MW", ha="center", va="bottom", color=BLUE, fontsize=9.5, fontweight="bold")
    ax.annotate("", xy=(0.5, p_adv + 1), xytext=(0.5, p_base - 1),
                arrowprops=dict(arrowstyle="->", color=PINK_INK, lw=1.6))
    ax.text(0.57, 102, "minus 58%", color=PINK_INK,
            fontsize=9.0, va="center", ha="left", fontweight="bold")
    ax.text(0.57, 95, "(screening bound)", color=PINK_INK,
            fontsize=7.4, va="center", ha="left")
    ax.text(1.31, 70, "14 MeV source 1.68x", color=MUTED, fontsize=8.0, va="center", ha="left")
    ax.text(1.31, 62, "49% of Troyon ceiling", color=MUTED, fontsize=8.0, va="center", ha="left")
    ax.set_xticks(xs)
    ax.set_xticklabels(["baseline NBCD\n(f_bs = 0.155)", "advanced point\n(f_bs about 0.45)"], fontsize=8.8)
    ax.set_ylim(0, 132)
    ax.set_ylabel("current-drive burden P_CD (MW)", fontsize=9.5, color=MUTED)
    ax.set_title("W1: current-drive burden versus beta-headroom",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.text(0.0, -0.2, "The advanced beta-headroom point drops the current-drive burden below fusion power while the 14 MeV source rises 1.68x and the point uses 49% of the Troyon ceiling (BR-CX-07, BR-L2-A19).",
            fontsize=6.9, color=MUTED, transform=ax.get_xaxis_transform(), wrap=True)
    fig.subplots_adjust(left=0.125, right=0.975, bottom=0.2, top=0.9)
    fig.savefig(os.path.join(FIG, "KFE-108_fig2_w1.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-108_fig2_w1.svg"))
    plt.close(fig)


def fig3_tbr():
    rows = load("KFE-108_tbr_stack.csv")
    steps = [r for r in rows if r["kind"] in ("start", "lever", "bound")]
    thr = [r for r in rows if r["kind"] == "threshold"]
    thr_v = float(thr[0]["tbr_after"]) if thr else 1.05
    base = 1.0

    fig, ax = plt.subplots(figsize=(8.2, 4.5))
    prev = base
    xs = list(range(len(steps)))
    for i, r in enumerate(steps):
        top = float(r["tbr_after"])
        if r["kind"] == "start":
            ax.bar(i, top - base, bottom=base, width=0.6, color=STEEL, zorder=3)
            lo = top
        else:
            c = GREEN if r["kind"] == "bound" else BLUE
            ax.bar(i, top - prev, bottom=prev, width=0.6, color=c, zorder=3)
        ax.text(i, top + 0.004, f"{top:.3f}".rstrip("0").rstrip("."), ha="center", va="bottom",
                fontsize=8.2, color=INK, fontweight="bold")
        prev = top
    ax.axhline(thr_v, color=PLASMA, lw=1.8, ls="--", zorder=4)
    ax.text(len(steps) - 0.5, thr_v - 0.006, "self-sufficiency threshold 1.05", color=PINK_INK,
            fontsize=8.6, ha="right", va="top", fontweight="bold")
    ax.set_xticks(xs)
    ax.set_xticklabels([r["label"].replace(" ", "\n", 1) for r in steps], fontsize=8.0)
    ax.set_ylim(1.0, 1.24)
    ax.set_ylabel("net tritium-breeding ratio (TBR)", fontsize=9.5, color=MUTED)
    ax.set_title("W2: multiplier-independent tritium-closure stack",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.text(0.0, -0.2, "A sub-additive margin stack lifts net TBR from the literal recipe 1.026 to an upper bound 1.204, above the 1.05 line. The per-lever allocation is illustrative; the true combination is below the linear sum (BR-L1-A5, BR-L2-A11h).",
            fontsize=6.9, color=MUTED, transform=ax.get_xaxis_transform(), wrap=True)
    fig.subplots_adjust(left=0.1, right=0.975, bottom=0.235, top=0.9)
    fig.savefig(os.path.join(FIG, "KFE-108_fig3_tbr.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-108_fig3_tbr.svg"))
    plt.close(fig)


def fig4_plug():
    rows = load("KFE-108_plug_alt.csv")
    promoted = [r for r in rows if r["verdict"] in ("baseline", "promote")]
    labels = [r["alternative"] for r in promoted]
    ratios = [float(r["required_ratio"]) for r in promoted]
    cols = []
    for r in promoted:
        if r["verdict"] == "baseline":
            cols.append(GOLD)
        elif float(r["required_ratio"]) <= 1.0:
            cols.append(GREEN)
        else:
            cols.append(BLUE)

    fig, ax = plt.subplots(figsize=(7.8, 4.4))
    xs = list(range(len(ratios)))
    notes = ["entry gate", "T_b/T_e about 2.2", "gate removed"]
    for x, v, c, n in zip(xs, ratios, cols, notes):
        ax.bar(x, v, width=0.56, color=c, zorder=3)
        ax.text(x, v + 0.35, f"{v:g}", ha="center", va="bottom", fontsize=9.5, color=INK, fontweight="bold")
        ax.text(x, v + 1.55, n, ha="center", va="bottom", fontsize=8.0, color=MUTED)
    ax.set_xticks(xs)
    ax.set_xticklabels(["frozen\nelectrostatic plug", "hot-electron\nthermal barrier", "centrifugal\nrotating mirror"], fontsize=8.6)
    ax.set_ylim(0, 18)
    ax.set_ylabel("required plug-to-central density ratio n_p / n_c", fontsize=9.3, color=MUTED)
    ax.set_title("Burner plug-density gate and its alternatives",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.text(0.0, -0.26, "A hot-electron thermal barrier lowers the required ratio from 16 to about 3.5; a centrifugal rotating mirror removes the gate (about 1.0). A higher-field plug coil is ruled out (AG-CX-02, AG-CX-05, AG-DR-03).",
            fontsize=6.9, color=MUTED, transform=ax.get_xaxis_transform(), wrap=True)
    fig.subplots_adjust(left=0.1, right=0.975, bottom=0.23, top=0.9)
    fig.savefig(os.path.join(FIG, "KFE-108_fig4_plug.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-108_fig4_plug.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_margins()
    fig2_w1()
    fig3_tbr()
    fig4_plug()
    print("KFE-108 figures regenerated into ../figures/ (png + svg).")
