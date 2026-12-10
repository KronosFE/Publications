#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-082 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-082_fig1_cbf.{png,svg}       from  KFE-082_cbf.csv
  Figure 2  KFE-082_fig2_margins.{png,svg}   from  KFE-082_margins.csv
  Figure 3  KFE-082_fig3_vsgrowth.{png,svg}  from  KFE-082_vsgrowth.csv

Brand palette only: Kronos navy, steel, gold/ochre, a green for the in-target /
retained value, plasma-pink accent. No gradients / glows / teal. Only dependency:
matplotlib.

Run:  python3 KFE-082_make_figures.py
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


def fig1_cbf():
    rows = load("KFE-082_cbf.csv")
    by = {r["policy"]: r for r in rows}
    limit = float(by["safe-set limit"]["peak_betaN"])
    policies = ["unclamped", "CBF-clamped"]
    peak = [float(by[p]["peak_betaN"]) for p in policies]
    viol = [float(by[p]["violations_per_100"]) for p in policies]
    pcol = [GOLD, GREEN]

    fig, (axp, axv) = plt.subplots(1, 2, figsize=(7.6, 4.2))

    # (a) peak normalized pressure
    axp.bar(policies, peak, color=pcol, width=0.6, zorder=3)
    axp.axhline(limit, color=LINE, lw=1.3, ls="--", zorder=2)
    axp.text(1.4, limit + 0.03, f"safe set betaN = {limit}", fontsize=8,
             color=MUTED, ha="right", va="bottom")
    for i, v in enumerate(peak):
        axp.text(i, v + 0.04, f"{v:.3f}", ha="center", va="bottom",
                 fontsize=9, color=INK, fontweight="bold")
    axp.set_ylabel("peak normalized pressure", color=INK)
    axp.set_title("(a) peak normalized pressure (KX-L1-A13)",
                  color=INK, fontsize=10, loc="left")
    axp.set_ylim(0, 4.6)
    _frame(axp)

    # (b) limit violations / 100 episodes
    axv.bar(policies, viol, color=pcol, width=0.6, zorder=3)
    for i, v in enumerate(viol):
        axv.text(i, v + 0.6, f"{int(v)}", ha="center", va="bottom",
                 fontsize=9, color=INK, fontweight="bold")
    axv.set_ylabel("limit violations / 100 episodes", color=INK)
    axv.set_title("(b) forward-invariance outcome",
                  color=INK, fontsize=10, loc="left")
    axv.set_ylim(0, 58)
    _frame(axv)

    fig.suptitle("The certified clamp holds the limit with zero violations",
                 color=INK, fontsize=12, x=0.02, ha="left")
    fig.tight_layout(rect=(0, 0, 1, 0.95))
    _save(fig, "KFE-082_fig1_cbf")


def fig2_margins():
    rows = load("KFE-082_margins.csv")
    by = {r["kind"]: r for r in rows}
    ladder_kinds = ["operating", "nowall", "ideal"]
    ladder_lbl = ["operating", "no-wall", "ideal / safe set"]
    ladder = [float(by[k]["value"]) for k in ladder_kinds]
    lcol = [GREEN, GOLD, STEEL]
    klo = float(by["kink_lo"]["value"])
    khi = float(by["kink_hi"]["value"])
    margin = float(by["margin"]["value"])

    fig, (axl, axk) = plt.subplots(1, 2, figsize=(7.6, 4.2))

    # (a) pressure-limit ladder
    axl.bar(ladder_lbl, ladder, color=lcol, width=0.62, zorder=3)
    for i, v in enumerate(ladder):
        axl.text(i, v + 0.04, f"{v}", ha="center", va="bottom",
                 fontsize=9, color=INK, fontweight="bold")
    axl.annotate(f"{margin}x margin", xy=(0, ladder[0]), xytext=(0.0, ladder[2] + 0.25),
                 fontsize=8.5, color=GOLD, ha="center",
                 arrowprops=dict(arrowstyle="<->", color=GOLD, lw=1.0))
    axl.set_ylabel("normalized beta / Troyon coeff.", color=INK)
    axl.set_title("(a) pressure-limit ladder (BR-L1-A12)",
                  color=INK, fontsize=10, loc="left")
    axl.set_ylim(0, 4.2)
    _frame(axl)

    # (b) binding external-kink margin band
    axk.axhspan(klo, khi, color="#eef3ec", zorder=0)
    axk.axhline(klo, color=GREEN, lw=1.6, zorder=3)
    axk.axhline(khi, color=GREEN, lw=1.6, zorder=3)
    axk.axhline(1.0, color=LINE, lw=1.2, ls="--", zorder=2)
    axk.text(0.5, 1.005, "no-wall limit (marginal)", fontsize=8, color=MUTED,
             ha="center", va="bottom")
    axk.text(0.5, (klo + khi) / 2, f"external-kink margin\n{klo} to {khi}x",
             fontsize=9.5, color=GREEN, ha="center", va="center", fontweight="bold")
    axk.set_xlim(0, 1)
    axk.set_ylim(0.95, 1.45)
    axk.set_xticks([])
    axk.set_ylabel("x no-wall limit", color=INK)
    axk.set_title("(b) binding external-kink margin (BR-L2-A19)",
                  color=INK, fontsize=10, loc="left")
    _frame(axk)

    fig.suptitle("Reproduced stability margins", color=INK, fontsize=12, x=0.02, ha="left")
    fig.tight_layout(rect=(0, 0, 1, 0.95))
    _save(fig, "KFE-082_fig2_margins")


def fig3_vsgrowth():
    rows = load("KFE-082_vsgrowth.csv")
    k = [float(r["elongation"]) for r in rows]
    g = [float(r["growth_norm"]) for r in rows]
    ceiling = 6.5

    fig, ax = plt.subplots(figsize=(7.4, 4.2))
    ax.axhline(ceiling, color=LINE, lw=1.3, ls="--", zorder=2)
    ax.text(1.02, ceiling + 0.08, "control-coil authority ceiling (BR-003, BR-051)",
            fontsize=8, color=MUTED, va="bottom")
    ax.plot(k, g, "-", color=STEEL, lw=2.4, zorder=3)
    for r in rows:
        if r["marker"] == "design":
            kk, gg = float(r["elongation"]), float(r["growth_norm"])
            ax.plot([kk], [gg], "o", color=GREEN, ms=8, zorder=4)
            ax.annotate(f"design kappa = {kk}", (kk, gg), xytext=(kk - 0.55, gg + 1.0),
                        fontsize=8.5, color=GREEN,
                        arrowprops=dict(arrowstyle="->", color=GREEN, lw=1.0))
        if r["marker"] == "free-boundary":
            kk, gg = float(r["elongation"]), float(r["growth_norm"])
            ax.plot([kk], [gg], "o", color=PLASMA_INK, ms=8, zorder=4)
            ax.annotate(f"free-boundary kappa = {kk}", (kk, gg), xytext=(kk - 1.15, gg + 0.3),
                        fontsize=8.5, color=PLASMA_INK,
                        arrowprops=dict(arrowstyle="->", color=PLASMA_INK, lw=1.0))
    ax.set_xlabel("elongation kappa", color=INK)
    ax.set_ylabel("normalized growth rate", color=INK)
    ax.set_title("Vertical-stability growth vs elongation (derived rigid-mode model)",
                 color=INK, fontsize=11.5, loc="left")
    ax.set_xlim(1.0, 2.8)
    ax.set_ylim(0, 8)
    _frame(ax)
    _save(fig, "KFE-082_fig3_vsgrowth")


def main():
    os.makedirs(FIG, exist_ok=True)
    fig1_cbf()
    fig2_margins()
    fig3_vsgrowth()
    print("KFE-082: figures regenerated into", os.path.relpath(FIG))


if __name__ == "__main__":
    main()
