#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-100 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-100_fig1_qml_scaling.{png,svg}   from  KFE-100_qml.csv
  Figure 2  KFE-100_fig2_resource.{png,svg}      from  KFE-100_resource.csv
  Figure 3  KFE-100_fig3_advantage.{png,svg}     from  KFE-100_advantage.csv

Every value is a frozen public-canon anchor; this script only lays them out. The
quantum-ML series (0.817 -> 0.691 AUC) is the measured honest-gate result, kept
verbatim: discrimination degrades with scale, the signature of exponential kernel
concentration. The resource and advantage figures are bounded fault-tolerant
estimates. No value is re-derived here.

Brand palette only: Kronos navy, steel, gold/ochre, a green for the classical
frontier that clears the loop, plasma-pink accent. No gradients / glows / teal.
Only dependency: matplotlib.

Run:  python3 KFE-100_make_figures.py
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


def fig1_qml_scaling():
    rows = load("KFE-100_qml.csv")
    n = [int(r["qubits"]) for r in rows]
    auc = [float(r["AUC"]) for r in rows]

    fig, (axa, axb) = plt.subplots(1, 2, figsize=(7.86, 3.54))

    # (a) measured AUC degrades with scale
    axa.plot(n, auc, "-o", color=PLASMA_INK, lw=2.4, ms=7, zorder=3)
    for xi, yi in zip(n, auc):
        axa.text(xi, yi + 0.012, f"{yi:.3f}", ha="center", va="bottom",
                 fontsize=9, color=INK, fontweight="bold")
    axa.annotate("discrimination\ndegrades with scale", (7.1, 0.724),
                 xytext=(4.9, 0.66), fontsize=8.2, color=PLASMA_INK, ha="left",
                 arrowprops=dict(arrowstyle="->", color=PLASMA_INK, lw=1.0))
    axa.set_xticks([4, 8])
    axa.set_xlim(3.4, 8.6)
    axa.set_ylim(0.62, 0.84)
    axa.set_xlabel("problem size, qubits n", color=INK)
    axa.set_ylabel("quantum-ML classifier AUC", color=INK)
    axa.set_title("(a) measured no-advantage (BR-SX-08)", color=INK,
                  fontsize=10.5, loc="left")
    _frame(axa)

    # (b) resource-honest time-to-solution: FT kernel 9-11 orders slower
    axb.bar([0], [1.0], width=0.5, color=GREEN, zorder=3)
    axb.bar([1], [1e10], width=0.5, color=STEEL, zorder=3)
    axb.errorbar([1], [1e10], yerr=[[9e9], [9e10]], fmt="none",
                 ecolor=PLASMA_INK, elinewidth=1.4, capsize=5, zorder=4)
    axb.set_yscale("log")
    axb.set_ylim(0.3, 3e12)
    axb.set_xticks([0, 1])
    axb.set_xticklabels(["classical\nroute", "FT quantum\nkernel"], fontsize=8.6)
    axb.set_ylabel("relative time to solution", color=INK)
    axb.set_title("(b) 9 to 11 orders slower", color=INK, fontsize=10.5, loc="left")
    axb.text(1, 1.6e11, "9 to 11\norders", ha="center", va="bottom",
             fontsize=8.6, color=PLASMA_INK, fontweight="bold")
    _frame(axb)

    fig.suptitle("Quantum-ML surrogate: the one component measured today, and it does not help",
                 color=INK, fontsize=11.5, x=0.012, ha="left")
    fig.tight_layout(rect=(0, 0, 1, 0.95))
    _save(fig, "KFE-100_fig1_qml_scaling")


def fig2_resource():
    rows = [r for r in load("KFE-100_resource.csv") if r["qubits_plot"].strip()]
    labels = {
        "linear kinetics (BR-QX-05 core)": "linear\nkinetics",
        "six-dimensional kinetic (edge/SOL)": "6-D kinetic\n(edge/SOL)",
        "alloy QPE (materials reference)": "alloy QPE\n(reference)",
    }
    names = [labels.get(r["task"], r["task"]) for r in rows]
    qubits = [float(r["qubits_plot"]) for r in rows]
    runtimes = [r["runtime"] for r in rows]
    kinds = [r["kind"] for r in rows]
    colors = [STEEL if k == "control" else GOLD for k in kinds]

    fig, ax = plt.subplots(figsize=(7.40, 4.20))
    x = range(len(qubits))
    bars = ax.bar(x, qubits, color=colors, width=0.60, zorder=3)
    # the linear-kinetics bar is a band (11 to 19); plotted at its midpoint
    ax.errorbar([0], [15], yerr=[[4], [4]], fmt="none", ecolor=PLASMA_INK,
                elinewidth=1.4, capsize=5, zorder=4)
    for i, (q, rt) in enumerate(zip(qubits, runtimes)):
        tag = "11 to 19 qubits" if i == 0 else f"{int(q)} qubits"
        if rt and rt != "offline":
            tag += f"\n{rt}"
        ax.text(i, q + (28 if i == 0 else 6), tag, ha="center", va="bottom",
                fontsize=8.4, color=INK)
    ax.set_xticks(list(x))
    ax.set_xticklabels(names, fontsize=8.8)
    ax.set_ylabel("logical qubits", color=INK)
    ax.set_title("Fault-tolerant resource estimates: bounded, and strictly offline (KX-L3)",
                 color=INK, fontsize=11.0, loc="left")
    ax.set_ylim(0, 275)
    _frame(ax)
    _save(fig, "KFE-100_fig2_resource")


def fig3_advantage():
    rows = load("KFE-100_advantage.csv")
    names = [r["element"].replace(" ", "\n", 1) for r in rows]
    ratio = [float(r["log10_ratio"]) for r in rows]
    kinds = [r["kind"] for r in rows]
    colors = [PLASMA_INK if k == "measured" else STEEL for k in kinds]

    fig, ax = plt.subplots(figsize=(7.40, 4.20))
    y = range(len(ratio))
    ax.barh(list(y), ratio, color=colors, height=0.58, zorder=3)
    ax.axvline(0, color=GREEN, lw=1.6, zorder=2)
    ax.text(0.2, len(ratio) - 0.4, "advantage bar\n(ratio 1)", fontsize=8.4,
            color=GREEN, va="center")
    for i, (v, k) in enumerate(zip(ratio, kinds)):
        tag = f"{int(v)} orders" + ("  (measured)" if k == "measured" else "  (FT estimate)")
        ax.text(v + 0.2, i, tag, va="center", fontsize=8.4, color=INK)
    ax.set_yticks(list(y))
    ax.set_yticklabels([r["element"] for r in rows], fontsize=8.6)
    ax.invert_yaxis()
    ax.set_xlabel("log10 of quantum-to-classical time-to-solution ratio", color=INK)
    ax.set_title("Resource-honest advantage map: no element crosses the bar today",
                 color=INK, fontsize=11.0, loc="left")
    ax.set_xlim(0, 15)
    _frame(ax)
    _save(fig, "KFE-100_fig3_advantage")


def main():
    os.makedirs(FIG, exist_ok=True)
    fig1_qml_scaling()
    fig2_resource()
    fig3_advantage()
    print("KFE-100: figures regenerated into", os.path.relpath(FIG))


if __name__ == "__main__":
    main()
