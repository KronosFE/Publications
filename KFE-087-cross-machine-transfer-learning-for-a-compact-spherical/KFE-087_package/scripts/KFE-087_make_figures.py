#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-087 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-087_fig1_transfer.{png,svg}  from  KFE-087_transfer.csv
  Figure 2  KFE-087_fig2_coverage.{png,svg}  from  KFE-087_coverage.csv
  Figure 3  KFE-087_fig3_ledger.{png,svg}    from  KFE-087_ledger.csv

Brand palette only: Kronos navy, gold, plasma-pink accent. No gradients / glows / teal.
Only dependency: matplotlib.

Run:  python3 KFE-087_make_figures.py
"""
import csv, os

import matplotlib
matplotlib.use("Agg")
# keep SVG text as text (not outlined glyphs); avoids transform-matrix numbers in the SVG
matplotlib.rcParams["svg.fonttype"] = "none"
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
GREEN = "#2f7a44"


def load(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def fig1_transfer():
    rows = load("KFE-087_transfer.csv")
    nt = [int(r["n_t"]) for r in rows]
    scratch = [float(r["from_scratch"]) for r in rows]
    transfer = [float(r["transfer"]) for r in rows]

    fig, ax = plt.subplots(figsize=(8.0, 4.4))
    ax.set_xscale("log")
    ax.plot(nt, scratch, "--o", color=GOLD, lw=2.2, ms=5, zorder=3, label="from scratch (target only)")
    ax.plot(nt, transfer, "-o", color=STEEL, lw=2.8, ms=5, zorder=4, label="transfer (pre-train + fine-tune)")
    # cold-start gain marker at n_t = 5
    ax.annotate("", xy=(5, 0.68), xytext=(5, 0.62),
                arrowprops=dict(arrowstyle="<->", color=PLASMA, lw=1.6))
    ax.text(5.6, 0.645, "+0.05 AUC\ncold start", color=PINK_INK, fontsize=8.6, fontweight="bold", va="center")
    ax.text(400, 0.858, "converge near 0.85", color=MUTED, fontsize=8.4, ha="right")
    ax.set_xlim(4, 520)
    ax.set_ylim(0.58, 0.90)
    ax.set_xlabel("labelled target shots  n_t  (log scale)", fontsize=9.5, color=MUTED)
    ax.set_ylabel("held-out target AUC", fontsize=9.5, color=MUTED)
    ax.set_title("Cross-machine transfer gain versus target data",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.legend(loc="lower right", fontsize=8.6, frameon=False)
    ax.text(0.0, -0.20, "Transfer dominates at every n_t; the gain is largest in the cold-start regime and vanishes as the target can train on its own (deterministic study, seed 20260726; KFE-CF-SH-178).",
            fontsize=7.0, color=MUTED, transform=ax.get_xaxis_transform())
    fig.subplots_adjust(left=0.10, right=0.975, bottom=0.185, top=0.9)
    fig.savefig(os.path.join(FIG, "KFE-087_fig1_transfer.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-087_fig1_transfer.svg"))
    plt.close(fig)


def fig2_coverage():
    rows = load("KFE-087_coverage.csv")
    nom = [float(r["nominal"]) for r in rows]
    raw = [float(r["raw_cov"]) for r in rows]
    conf = [float(r["conformal_cov"]) for r in rows]

    fig, ax = plt.subplots(figsize=(8.2, 4.4))
    ax.plot([0.45, 1.0], [0.45, 1.0], ":", color=GREY, lw=1.4, zorder=2, label="ideal (coverage = nominal)")
    ax.plot(nom, raw, "--s", color=PLASMA, lw=2.0, ms=5, zorder=3, label="raw transferred model")
    ax.plot(nom, conf, "-o", color=STEEL, lw=2.8, ms=5, zorder=4, label="split-conformal recalibration")
    ax.set_xlim(0.47, 1.0)
    ax.set_ylim(0.30, 1.0)
    ax.set_xlabel("nominal coverage  1 - alpha", fontsize=9.5, color=MUTED)
    ax.set_ylabel("empirical coverage on the shifted target", fontsize=9.5, color=MUTED)
    ax.set_title("Honest transfer uncertainty: coverage restored on the target",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.legend(loc="upper left", fontsize=8.6, frameon=False)
    ax.text(0.80, 0.52, "raw model\nunder-covers", color=PINK_INK, fontsize=8.2, fontweight="bold", ha="center")
    ax.text(0.0, -0.20, "Split-conformal recalibration under covariate shift holds mean absolute miscoverage to about 1 percent across nominal 0.5 to 0.98 (KFE-CF-SH-178).",
            fontsize=7.0, color=MUTED, transform=ax.get_xaxis_transform())
    fig.subplots_adjust(left=0.115, right=0.975, bottom=0.185, top=0.9)
    fig.savefig(os.path.join(FIG, "KFE-087_fig2_coverage.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-087_fig2_coverage.svg"))
    plt.close(fig)


def fig3_ledger():
    rows = load("KFE-087_ledger.csv")
    reach = {r["quantity"]: float(r["value"]) for r in rows if r["kind"] == "reach"}
    post = {r["quantity"]: float(r["value"]) for r in rows if r["kind"] == "postdiction"}

    labels = ["toroidal field", "plasma current", "line density"]
    vals = [reach["field_extrapolation"], reach["current_extrapolation"], reach["density_extrapolation"]]
    cols = [STEEL, PLASMA, GOLD]

    fig, ax = plt.subplots(figsize=(8.0, 4.3))
    xpos = range(len(vals))
    ax.bar(xpos, vals, width=0.56, color=cols, zorder=3)
    ax.axhline(1.0, color=GREY, lw=1.6, ls="--", zorder=4)
    ax.text(2.42, 1.04, "ledger edge (1x)", color=MUTED, fontsize=8.4, ha="right", va="bottom")
    for x, v in zip(xpos, vals):
        ax.text(x, v + 0.08, f"{v:g}x", ha="center", fontsize=10, color=INK, fontweight="bold")
    ax.set_xticks(list(xpos))
    ax.set_xticklabels(labels, fontsize=9.5, color=MUTED)
    ax.set_ylim(0, 4.5)
    ax.set_ylabel("breeder reach beyond the nine-device ledger", fontsize=9.5, color=MUTED)
    ax.set_title("The extrapolation ledger (register anchor KX-L1-A7)",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    band = (f"nine-device post-diction: experiment-to-IPB98(y,2) ratio "
            f"{post['ratio_min']:g} to {post['ratio_max']:g} "
            f"(mean {post['ratio_mean']:g}, SD {post['ratio_sd']:g}), inside the scaling's own ~15% scatter")
    ax.text(0.0, -0.20, band, fontsize=7.0, color=MUTED, transform=ax.get_xaxis_transform())
    fig.subplots_adjust(left=0.10, right=0.975, bottom=0.175, top=0.9)
    fig.savefig(os.path.join(FIG, "KFE-087_fig3_ledger.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-087_fig3_ledger.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_transfer()
    fig2_coverage()
    fig3_ledger()
    print("KFE-087 figures regenerated into ../figures/ (png + svg).")
