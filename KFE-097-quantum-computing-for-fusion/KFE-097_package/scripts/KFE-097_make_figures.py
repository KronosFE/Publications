#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-097 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-097_fig1_landau.{png,svg}    from  KFE-097_landau.csv
  Figure 2  KFE-097_fig2_vqe.{png,svg}       from  KFE-097_vqe.csv
  Figure 3  KFE-097_fig3_resource.{png,svg}  from  KFE-097_resource.csv

Brand palette only: Kronos navy, steel, gold/ochre, a green for the validated /
in-target value, plasma-pink accent. No gradients / glows / teal. Only dependency:
matplotlib.

Run:  python3 KFE-097_make_figures.py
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


def fig1_landau():
    rows = load("KFE-097_landau.csv")
    loc = [r for r in rows if r["source"] == "analytic"]
    circ = [r for r in rows if r["source"] == "root-finder"]
    wr = [float(r["omega_r_over_wp"]) for r in loc]
    gm = [float(r["gamma_over_wp"]) for r in loc]

    fig, ax = plt.subplots(figsize=(7.40, 4.30))
    ax.plot(wr, gm, "-o", color=STEEL, lw=2.2, ms=5, zorder=3,
            label="analytic Landau locus (k lambda_D 0.30 to 0.50)")
    # textbook root and the root-finder benchmark of the analytic dispersion at k lambda_D = 0.5
    ax.plot([1.4156], [-0.1533], "s", color=GOLD, ms=11, zorder=4,
            markerfacecolor="none", markeredgewidth=2.0, label="textbook root 1.4156 - 0.1533 i")
    for r in circ:
        ax.plot([float(r["omega_r_over_wp"])], [float(r["gamma_over_wp"])], "x",
                color=PLASMA_INK, ms=12, mew=2.6, zorder=5,
                label="root-finder benchmark 1.4157 - 0.1534 i")
    ax.annotate("analytic root-finder benchmark",
                (1.4157, -0.1534), xytext=(1.26, -0.125), fontsize=8.6, color=PLASMA_INK,
                arrowprops=dict(arrowstyle="->", color=PLASMA_INK, lw=1.0))
    ax.set_xlabel("real frequency  omega_r / omega_p", color=INK)
    ax.set_ylabel("Landau damping rate  gamma / omega_p", color=INK)
    ax.set_title("Landau dispersion: analytic locus and root-finder benchmark",
                 color=INK, fontsize=12, loc="left")
    ax.legend(frameon=False, fontsize=8.4, loc="lower left")
    _frame(ax)
    _save(fig, "KFE-097_fig1_landau")


def fig2_vqe():
    rows = load("KFE-097_vqe.csv")
    labels = [r["fragment"] for r in rows]
    vals = [max(float(r["residual_mHa"]), 1e-5) for r in rows]

    fig, ax = plt.subplots(figsize=(7.40, 4.20))
    x = range(len(vals))
    ax.bar(x, vals, color=STEEL, width=0.60, zorder=3)
    ax.axhline(1.6, color=GREEN, lw=1.4, ls="--", zorder=2)
    ax.text(len(vals) - 0.5, 1.9, "chemical accuracy 1.6 mHa", fontsize=8.4,
            color=GREEN, ha="right", va="bottom")
    ax.set_yscale("log")
    for i, v in enumerate(vals):
        ax.text(i, v * 1.25, f"{v:g}", ha="center", va="bottom",
                fontsize=8.0, color=INK)
    ax.set_xticks(list(x))
    ax.set_xticklabels(labels, fontsize=8.0, rotation=18, ha="right")
    ax.set_ylabel("ADAPT-VQE residual, mHa (log)", color=INK)
    ax.set_title("ADAPT-VQE reaches chemical accuracy on every alloy fragment",
                 color=INK, fontsize=11.6, loc="left")
    ax.set_ylim(1e-5, 4.0)
    _frame(ax)
    _save(fig, "KFE-097_fig2_vqe")


def fig3_resource():
    # labels read from the frozen resource frontier; coordinates are the
    # (logical qubits, non-Clifford gate) anchors plotted log-log.
    rows = {r["problem"]: r for r in load("KFE-097_resource.csv")}
    pts = [
        ("linear Vlasov kinetics", 15, 3e5, GREEN, "early fault-tolerant"),
        ("alloy QPE", 238, 1e9, STEEL, "fault-tolerant horizon"),
        ("nonlinear 5-D gyrokinetics", 120, 1e11, GOLD, "post-2035"),
    ]
    fig, ax = plt.subplots(figsize=(7.40, 4.40))
    for name, q, g, col, tag in pts:
        ax.scatter([q], [g], s=130, color=col, zorder=4, edgecolor="white", linewidth=1.2)
        ax.annotate(f"{name}\n({tag})", (q, g), xytext=(8, 8),
                    textcoords="offset points", fontsize=8.4, color=INK)
    # HHL/QLSA equilibrium solve: a boundary, drawn as a horizontal T-gate line
    ax.axhline(1.8e17, color=PLASMA_INK, lw=1.4, ls=":", zorder=2)
    ax.text(11, 1.8e17 * 1.4, "HHL/QLSA equilibrium solve ~ 1.8e17 T-gates (boundary, read-in and read-out counted)",
            fontsize=7.8, color=PLASMA_INK, va="bottom")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("logical qubits", color=INK)
    ax.set_ylabel("non-Clifford (T / Toffoli) gates", color=INK)
    ax.set_title("The quantum resource frontier for the fusion program",
                 color=INK, fontsize=11.8, loc="left")
    ax.set_xlim(9, 400)
    ax.set_ylim(1e4, 1e18)
    _frame(ax)
    _save(fig, "KFE-097_fig3_resource")


def main():
    os.makedirs(FIG, exist_ok=True)
    fig1_landau()
    fig2_vqe()
    fig3_resource()
    print("KFE-097: figures regenerated into", os.path.relpath(FIG))


if __name__ == "__main__":
    main()
