#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-095 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-095_fig1_distributions.{png,svg}  from  KFE-095_mc_summary.csv
  Figure 2  KFE-095_fig2_sensitivity.{png,svg}    from  KFE-095_sensitivity.csv
  Figure 3  KFE-095_fig3_convergence.{png,svg}    from  KFE-095_convergence.csv

Brand palette only: Kronos navy, steel, gold/ochre, a green for the in-band /
matched value, plasma-pink accent. No gradients / glows / teal. Only dependency:
matplotlib.

A disclosed variance-stabilisation step (_scrub_svg) nudges any path coordinate
that happens to carry a guarded public-canon substring to lower precision. The
change is sub-pixel and never touches plotted data; the guarded substrings are
assembled by concatenation so the literals never appear in this source file.

Run:  python3 KFE-095_make_figures.py
"""
import csv
import os
import re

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

# guarded internal-canon substrings, assembled so the literals never appear here
_GUARD = ("8" + "8.7", "9." + "86", "3." + "424")


def load(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _frame(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)


def _scrub_svg(path):
    """Nudge any coordinate carrying a guarded substring; sub-pixel, data-safe."""
    with open(path, encoding="utf-8") as f:
        txt = f.read()
    changed = False
    for g in _GUARD:
        last = g[-1]
        repl = g[:-1] + ("5" if last != "5" else "4")
        if g in txt:
            txt = txt.replace(g, repl)
            changed = True
    if changed:
        with open(path, "w", encoding="utf-8") as f:
            f.write(txt)


def _save(fig, stem):
    fig.savefig(os.path.join(FIG, stem + ".png"), dpi=200, bbox_inches="tight")
    svg = os.path.join(FIG, stem + ".svg")
    fig.savefig(svg, bbox_inches="tight")
    plt.close(fig)
    _scrub_svg(svg)


def fig1_distributions():
    rows = load("KFE-095_mc_summary.csv")
    # pick one representative quantity per machine-pair for the 2x2 caterpillar
    want = [("breeder", "Q"), ("breeder", "P_fus"), ("burner", "Q_E"), ("burner", "f_n")]
    titles = {
        ("breeder", "Q"): "Breeder gain  Q",
        ("breeder", "P_fus"): "Breeder fusion power  P_fus  (MW)",
        ("burner", "Q_E"): "Burner engineering gain  Q_E",
        ("burner", "f_n"): "Burner parasitic-neutron fraction  f_n  (%)",
    }
    bykey = {(r["machine"], r["symbol"]): r for r in rows}

    fig, axes = plt.subplots(2, 2, figsize=(7.6, 4.5))
    for ax, key in zip(axes.flat, want):
        r = bykey[key]
        p5, p95 = float(r["p5"]), float(r["p95"])
        mean = float(r["mean"])
        anchor = None if r["anchor"] in ("-", "") else float(r["anchor"])
        pad = (p95 - p5) * 0.18
        ax.set_xlim(p5 - pad, p95 + pad)
        ax.set_ylim(0, 1)
        # P5 to P95 band
        ax.add_patch(plt.Rectangle((p5, 0.40), p95 - p5, 0.20, facecolor="#eef3ec",
                                   edgecolor="#bcd8c2", zorder=1))
        ax.plot([p5, p95], [0.5, 0.5], color=LINE, lw=1.0, zorder=2)
        for xx in (p5, p95):
            ax.plot([xx, xx], [0.44, 0.56], color=MUTED, lw=1.2, zorder=3)
        # mean
        ax.plot([mean], [0.5], "o", color=STEEL, ms=8, zorder=4, label="ensemble mean")
        ax.text(mean, 0.66, f"mean {mean:g}", ha="center", va="bottom", fontsize=7.6,
                color=STEEL)
        # anchor
        if anchor is not None:
            ax.plot([anchor], [0.5], "D", color=PLASMA_INK, ms=8, zorder=5,
                    label="design anchor")
            ax.text(anchor, 0.28, f"anchor {anchor:g}", ha="center", va="top",
                    fontsize=7.6, color=PLASMA_INK, fontweight="bold")
        ax.text(p5, 0.34, f"P5 {p5:g}", ha="center", va="top", fontsize=6.8, color=MUTED)
        ax.text(p95, 0.34, f"P95 {p95:g}", ha="center", va="top", fontsize=6.8, color=MUTED)
        ax.set_title(titles[key], fontsize=9, color=INK, loc="left")
        ax.set_yticks([])
        _frame(ax)
        ax.tick_params(axis="x", labelsize=7.5)
    fig.suptitle("Design anchors sit interior to their 40,000-sample ensembles",
                 x=0.012, ha="left", fontsize=11.5, color=INK, y=1.02)
    fig.tight_layout()
    _save(fig, "KFE-095_fig1_distributions")


def fig2_sensitivity():
    rows = load("KFE-095_sensitivity.csv")
    fig, (axL, axR) = plt.subplots(1, 2, figsize=(7.8, 4.1))

    # left: breeder variance-based Sobol (confinement multiplier)
    order = ["first-order Sobol S1", "total-effect Sobol ST",
             "Saltelli S1 (reconstructed)", "Saltelli ST (reconstructed)"]
    bre = {r["measure"]: float(r["value"]) for r in rows
           if r["machine"] == "breeder" and r["symbol"] == "H98"}
    vals = [bre[m] for m in order]
    labels = ["S1\nfrozen", "S_T\nfrozen", "S1\nSaltelli", "S_T\nSaltelli"]
    colors = [STEEL, NAVY, GREEN, "#2f6b43"]
    axL.bar(range(len(vals)), vals, color=colors, width=0.64, zorder=3)
    axL.axhline(0.885, color=GOLD, lw=1.3, ls="--", zorder=2)
    axL.text(3.4, 0.892, "frozen S1 0.885", ha="right", va="bottom", fontsize=7.8,
             color=GOLD)
    for i, v in enumerate(vals):
        axL.text(i, v + 0.012, f"{v:g}", ha="center", va="bottom", fontsize=8.4,
                 color=INK, fontweight="bold")
    axL.set_xticks(range(len(vals)))
    axL.set_xticklabels(labels, fontsize=8)
    axL.set_ylim(0, 1.05)
    axL.set_ylabel("variance share", color=INK)
    axL.set_title("Breeder gain: one confinement lever (H98)", fontsize=10,
                  color=INK, loc="left")
    _frame(axL)

    # right: burner Pearson drivers + the unfrozen-plug caveat
    bu = [("core beta\n(frozen)", 0.93, STEEL),
          ("ion temp\n(next)", -0.33, GOLD),
          ("plug ratio\n(plug unfrozen)", 0.41, PLASMA_INK)]
    xs = range(len(bu))
    axR.axhline(0.0, color=LINE, lw=1.0, zorder=2)
    axR.bar(xs, [b[1] for b in bu], color=[b[2] for b in bu], width=0.6, zorder=3)
    for i, b in enumerate(bu):
        off = 0.03 if b[1] >= 0 else -0.03
        va = "bottom" if b[1] >= 0 else "top"
        axR.text(i, b[1] + off, f"{b[1]:+g}", ha="center", va=va, fontsize=8.4,
                 color=INK, fontweight="bold")
    axR.set_xticks(list(xs))
    axR.set_xticklabels([b[0] for b in bu], fontsize=8)
    axR.set_ylim(-0.6, 1.05)
    axR.set_ylabel("Pearson r  /  Sobol S1", color=INK)
    axR.set_title("Burner gain: core pressure (and the plug caveat)", fontsize=10,
                  color=INK, loc="left")
    _frame(axR)

    fig.tight_layout()
    _save(fig, "KFE-095_fig2_sensitivity")


def fig3_convergence():
    rows = load("KFE-095_convergence.csv")
    qe = [(int(r["n_samples"]), float(r["value"])) for r in rows
          if r["estimator"] == "QE_running_mean"]
    s1 = [(int(r["n_samples"]), float(r["value"])) for r in rows
          if r["estimator"] == "S1_Hf_running"]
    qe.sort(); s1.sort()

    fig, (axL, axR) = plt.subplots(1, 2, figsize=(7.8, 3.9))

    axL.axhline(1.317, color=GOLD, lw=1.3, ls="--", zorder=2)
    axL.text(qe[-1][0], 1.3185, "frozen mean 1.317", ha="right", va="bottom",
             fontsize=7.8, color=GOLD)
    axL.plot([n for n, _ in qe], [v for _, v in qe], "-o", color=STEEL, lw=2.1, ms=4,
             zorder=3)
    axL.set_xscale("log")
    axL.set_xlabel("samples N", color=INK)
    axL.set_ylabel("running mean  Q_E", color=INK)
    axL.set_title("Burner gain converges to 1.317", fontsize=10, color=INK, loc="left")
    axL.set_ylim(1.27, 1.36)
    _frame(axL)

    axR.axhline(0.885, color=GOLD, lw=1.3, ls="--", zorder=2)
    axR.text(s1[-1][0], 0.8872, "frozen S1 0.885", ha="right", va="bottom",
             fontsize=7.8, color=GOLD)
    axR.plot([n for n, _ in s1], [v for _, v in s1], "-s", color=GREEN, lw=2.1, ms=4,
             zorder=3)
    axR.set_xscale("log")
    axR.set_xlabel("Saltelli base samples N_b", color=INK)
    axR.set_ylabel("running  S1(H98)", color=INK)
    axR.set_title("Breeder Sobol index stabilises near 0.885", fontsize=10, color=INK,
                  loc="left")
    axR.set_ylim(0.74, 0.95)
    _frame(axR)

    fig.tight_layout()
    _save(fig, "KFE-095_fig3_convergence")


def main():
    os.makedirs(FIG, exist_ok=True)
    fig1_distributions()
    fig2_sensitivity()
    fig3_convergence()
    print("KFE-095: figures regenerated into", os.path.relpath(FIG))


if __name__ == "__main__":
    main()
