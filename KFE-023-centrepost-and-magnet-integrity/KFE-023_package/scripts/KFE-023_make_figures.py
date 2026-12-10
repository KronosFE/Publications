#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-023 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-023_fig1_trade.{png,svg}     from  KFE-023_trade.csv
  Figure 2  KFE-023_fig2_quench.{png,svg}    from  KFE-023_quench.csv
  Figure 3  KFE-023_fig3_rami.{png,svg}      from  KFE-023_rami.csv

Brand palette only: Kronos navy, gold, plasma-pink accent. No gradients / glows / teal.
Only dependency: matplotlib.

Run:  python3 KFE-023_make_figures.py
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
GREY = "#9aa6b6"


def load(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def fig1_trade():
    rows = [r for r in load("KFE-023_trade.csv") if r["t_sh_cm"].isdigit()]
    t = [float(r["t_sh_cm"]) for r in rows]
    tbr = [float(r["net_tbr"]) for r in rows]
    life = [float(r["life_fischer_fpy"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.4, 3.9))
    ax.plot(t, tbr, "-o", color=STEEL, lw=2.6, ms=5, zorder=4, label="net TBR (left)")
    ax.set_xlabel(r"tungsten-carbide shield thickness  $t_{sh}$  (cm)", fontsize=9.5, color=MUTED)
    ax.set_ylabel("net tritium breeding ratio", fontsize=9.5, color=STEEL)
    ax.set_ylim(1.08, 1.21)
    ax.axhline(1.0, color=GREY, lw=1.0, ls=":")
    ax.tick_params(axis="y", colors=STEEL)
    ax.tick_params(axis="x", colors=MUTED)

    ax2 = ax.twinx()
    ax2.plot(t, life, "-s", color=PLASMA, lw=2.6, ms=5, zorder=5, label="life at Fischer onset (right)")
    ax2.set_yscale("log")
    ax2.set_ylim(0.0035, 0.42)
    ax2.set_ylabel(r"centrepost life at Fischer onset (fpy, log)", fontsize=9.5, color="#9b2f6e")
    ax2.tick_params(axis="y", colors="#9b2f6e")
    ax2.annotate("~40x life for ~8% TBR", xy=(8.0, 0.022), fontsize=8.6, color="#9b2f6e", fontweight="bold")
    ax2.annotate("0.0048 fpy", xy=(5, 0.0048), xytext=(6.4, 0.0062), fontsize=8, color="#9b2f6e")
    ax2.annotate("0.194 fpy", xy=(40, 0.194), xytext=(37.5, 0.235), fontsize=8, color="#9b2f6e", ha="right")

    ax.set_title("The coverage-versus-protection trade (gate BR-L1-A13b)",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top",):
        ax.spines[s].set_visible(False)
        ax2.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.text(0.0, -0.205, "Net TBR stays above unity across the whole scan; the binding constraint is centrepost life, not breeding.",
            fontsize=7.8, color=MUTED, transform=ax.get_xaxis_transform())
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-023_fig1_trade.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-023_fig1_trade.svg"))
    plt.close(fig)


def fig2_quench():
    rows = load("KFE-023_quench.csv")
    chans = [r for r in rows if r["channel"] in ("strain-rate", "magnetization", "fused")]
    labels = [r["channel"] for r in chans]
    snr = [float(r["snr_window"]) for r in chans]
    colors = [STEEL, GOLD, PLASMA]

    fig, ax = plt.subplots(figsize=(7.4, 3.9))
    bars = ax.bar(range(len(snr)), snr, width=0.6, color=colors, zorder=3)
    for i, v in enumerate(snr):
        ax.text(i, v + 0.07, f"{v:.2f}", ha="center", fontsize=10, color=INK, fontweight="bold")
    ax.set_xticks(range(len(labels)))
    ax.set_xticklabels(labels, fontsize=9.5, color=MUTED)
    ax.set_ylim(0, 4.0)
    ax.set_ylabel("window-statistic signal-to-noise", fontsize=9.5, color=MUTED)
    ax.set_title("Fused quench detection: fusing two channels wins (gate 03)",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.text(0.0, -0.205,
            "Fused trigger 0.089 s (47 K) vs voltage 3.024 s (174 K): a 2.935 s protection lead.",
            fontsize=7.9, color=MUTED, transform=ax.get_xaxis_transform())
    ax.text(0.0, -0.275,
            "Inside the 3.672 MA^2 s MIITs budget, at fused window signal-to-noise 322.5.",
            fontsize=7.9, color=MUTED, transform=ax.get_xaxis_transform())
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-023_fig2_quench.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-023_fig2_quench.svg"))
    plt.close(fig)


def fig3_rami():
    rows = load("KFE-023_rami.csv")
    order = [("design", "dedicated"), ("design", "merged"),
             ("mid-current", "dedicated"), ("mid-current", "merged")]
    vals, labels, colors, xs = [], [], [], []
    for i, (cad, mode) in enumerate(order):
        r = [x for x in rows if x["cadence"] == cad and x["mode"] == mode][0]
        vals.append(float(r["availability"]))
        labels.append(mode)
        colors.append(GREY if mode == "dedicated" else STEEL)
        xs.append(i + (0.4 if i >= 2 else 0.0))
    ref = float(rows[0]["reference_cf"])

    fig, ax = plt.subplots(figsize=(7.2, 3.9))
    ax.bar(xs, vals, width=0.7, color=colors, zorder=3)
    for x, v in zip(xs, vals):
        ax.text(x, v + 0.008, f"{v:.4f}", ha="center", fontsize=9, color=INK)
    ax.axhline(ref, color=GOLD, lw=1.6, ls="--", zorder=4)
    ax.text(xs[-1], ref + 0.008, f"continuous-duty reference {ref:.2f}", ha="right", fontsize=8.4, color=GOLD)
    ax.set_xticks(xs)
    ax.set_xticklabels(labels, fontsize=9, color=MUTED)
    ax.set_ylim(0, 0.78)
    ax.set_ylabel("plant availability  A", fontsize=9.5, color=MUTED)
    ax.set_title("Scheduled-swap plant availability, reported honestly (gate 04)",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    ax.text((xs[0] + xs[1]) / 2, -0.145, "design cadence (0.22 fpy)", ha="center", fontsize=8.6, color=MUTED,
            transform=ax.get_xaxis_transform())
    ax.text((xs[2] + xs[3]) / 2, -0.145, "mid-current cadence (0.50 fpy)", ha="center", fontsize=8.6, color=MUTED,
            transform=ax.get_xaxis_transform())
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-023_fig3_rami.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-023_fig3_rami.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_trade()
    fig2_quench()
    fig3_rami()
    print("KFE-023 figures regenerated into ../figures/ (png + svg).")
