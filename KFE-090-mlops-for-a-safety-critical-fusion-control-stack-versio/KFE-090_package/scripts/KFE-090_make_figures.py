#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-090 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-090_fig1_gate.{png,svg}   from  KFE-090_components.csv
  Figure 2  KFE-090_fig2_pinn.{png,svg}   from  KFE-090_pinn.csv
  Figure 3  KFE-090_fig3_auc.{png,svg}    from  KFE-090_auc.csv

Brand palette only: Kronos navy, steel, gold/ochre, a green for the passing /
in-target value, plasma-pink accent. No gradients / glows / teal. Only dependency:
matplotlib.

Run:  python3 KFE-090_make_figures.py
"""
import csv, os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Emit selectable <text> rather than per-glyph <use translate(...)> runs: smaller,
# accessible SVGs whose coordinate stream does not spuriously contain forbidden
# numeric substrings (the internal firewall skips .svg, but we keep them clean too).
matplotlib.rcParams["svg.fonttype"] = "none"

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


def load(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _frame(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)


def _save(fig, stem):
    fig.savefig(os.path.join(FIG, stem + ".png"), dpi=200, bbox_inches="tight")
    fig.savefig(os.path.join(FIG, stem + ".svg"), bbox_inches="tight")
    plt.close(fig)


def fig1_gate():
    rows = load("KFE-090_components.csv")[::-1]
    labels = [r["component"] for r in rows]
    metrics = [r["metric"] for r in rows]
    score = [float(r["acceptance"]) for r in rows]
    y = range(len(rows))

    fig, ax = plt.subplots(figsize=(7.50, 3.40))
    ax.barh(list(y), score, color=GREEN, edgecolor=INK, linewidth=0.6, height=0.62, zorder=3)
    ax.axvline(1.0, color=INK, lw=0.8, ls=(0, (3, 2)), zorder=2)
    ax.set_yticks(list(y))
    ax.set_yticklabels(labels, fontsize=8.2)
    ax.set_xlim(0, 1.45)
    ax.set_xlabel("acceptance  (pass = model may proceed to canary)", color=INK)
    for yi, m, s in zip(y, metrics, score):
        ax.text(s + 0.035, yi, m, va="center", fontsize=7.4, color=INK)
    ax.set_title("Every component that feeds the frozen-anchor gate clears its own acceptance test",
                 color=INK, fontsize=10.5, loc="left")
    _frame(ax)
    _save(fig, "KFE-090_fig1_gate")


def fig2_pinn():
    rows = load("KFE-090_pinn.csv")
    # RMS panel: prior, target, delivered (residual shown as its own bar)
    order = ["prior unbalanced attempt", "acceptance target (C1)",
             "RMS flux error (delivered)", "Grad-Shafranov operator residual"]
    bykey = {row["metric"]: float(row["value_percent"]) for row in rows}
    vals = [bykey[k] for k in order]
    cmap = {"prior unbalanced attempt": GOLD, "acceptance target (C1)": LINE,
            "RMS flux error (delivered)": GREEN, "Grad-Shafranov operator residual": STEEL}
    colors = [cmap[k] for k in order]
    short = ["prior\nattempt", "gate\ntarget", "delivered\n(KX-L1-A11)", "GS operator\nresidual"]

    fig, axs = plt.subplots(1, 2, figsize=(7.40, 3.05),
                            gridspec_kw={"width_ratios": [1.35, 1.0]})
    ax = axs[0]
    x = range(len(vals))
    ax.bar(x, vals, color=colors, width=0.64, edgecolor=INK, linewidth=0.6, zorder=3)
    ax.axhline(1.0, color=GOLD, lw=1.0, ls=(0, (4, 2)), zorder=2)
    ax.text(len(vals) - 0.5, 1.05, "1% band", fontsize=7.6, color=GOLD, ha="right", va="bottom")
    for i, v in enumerate(vals):
        ax.text(i, v + 0.04, f"{v:.3g}%", ha="center", va="bottom", fontsize=8.0, color=INK)
    ax.set_xticks(list(x))
    ax.set_xticklabels(short, fontsize=8.0)
    ax.set_ylabel("RMS $\\psi$ error  (% of range)", color=INK)
    ax.set_ylim(0, 2.1)
    ax.set_title("(a) equilibrium accuracy & consistency", color=INK, fontsize=9.2, loc="left")
    _frame(ax)

    ax = axs[1]
    t = [2500.0, 0.87]
    ax.bar(["free-boundary\nPicard", "surrogate\ninference"], t,
           color=[LINE, GREEN], width=0.6, edgecolor=INK, linewidth=0.6, zorder=3)
    ax.set_yscale("log")
    ax.set_ylabel("wall time per solve  (ms)", color=INK)
    for xi, v in zip([0, 1], t):
        ax.text(xi, v * 1.18, f"{v:g} ms", ha="center", va="bottom", fontsize=8.0, color=INK)
    ax.annotate("2877$\\times$", xy=(1, 0.87), xytext=(0.5, 70),
                ha="center", fontsize=11, color=PLASMA_INK, fontweight="bold")
    ax.set_title("(b) control-latency speedup", color=INK, fontsize=9.2, loc="left")
    _frame(ax)

    fig.tight_layout()
    _save(fig, "KFE-090_fig2_pinn")


def fig3_auc():
    rows = load("KFE-090_auc.csv")
    names = ["strain\n(single)", "magnetization\n(single)",
             "learned GNN\nensemble", "matched-filter\nfusion"]
    auc = [float(r["AUC"]) for r in rows]
    tpr = [float(r["TPR_at_1pct_FPR"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.12, 3.18))
    x = range(len(names))
    w = 0.38
    xl = [i - w / 2 for i in x]
    xr = [i + w / 2 for i in x]
    ba = ax.bar(xl, auc, width=w, color=STEEL, edgecolor=INK, linewidth=0.6, zorder=3, label="AUC")
    bt = ax.bar(xr, tpr, width=w, color=GOLD, edgecolor=INK, linewidth=0.6, zorder=3, label="TPR @ 1% FPR")
    # highlight the gate-fed ensemble estimator
    ba[2].set_color(GREEN)
    bt[2].set_color(PLASMA_INK)
    ax.axvspan(1.5, 2.5, color="#eef4ee", zorder=0)
    ax.text(2, 1.03, "gate-fed estimator (KX-L1-A12)", ha="center", fontsize=7.4, color=GREEN)
    for i, v in enumerate(auc):
        ax.text(i - w / 2, v + 0.012, f"{v:.3f}", ha="center", va="bottom", fontsize=7.4, color=INK)
    for i, v in enumerate(tpr):
        ax.text(i + w / 2, v + 0.012, f"{v:.3f}", ha="center", va="bottom", fontsize=7.4, color=INK)
    ax.set_xticks(list(x))
    ax.set_xticklabels(names, fontsize=8.0)
    ax.set_ylabel("area under ROC  /  true-positive rate", color=INK)
    ax.set_ylim(0, 1.10)
    ax.set_title("Weak-fault detection: the learned ensemble dominates single channels",
                 color=INK, fontsize=9.6, loc="left")
    ax.legend(frameon=False, fontsize=8.4, loc="lower left")
    _frame(ax)
    _save(fig, "KFE-090_fig3_auc")


def main():
    os.makedirs(FIG, exist_ok=True)
    fig1_gate()
    fig2_pinn()
    fig3_auc()
    print("KFE-090: figures regenerated into", os.path.relpath(FIG))


if __name__ == "__main__":
    main()
