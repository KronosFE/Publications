#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-077 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-077_fig1_authority_envelope.{png,svg}  from  KFE-077_authority_envelope.csv
  Figure 2  KFE-077_fig2_membership.{png,svg}          from  KFE-077_membership.csv
  Figure 3  KFE-077_fig3_pcmm_matrix.{png,svg}         from  KFE-077_pcmm_matrix.csv

Brand palette only: Kronos navy and steel, gold/ochre, plasma-pink accent, a green
for the in-band value. No gradients / glows / teal. Only dependency: matplotlib.

Run:  python3 KFE-077_make_figures.py
"""
import csv, os

import matplotlib
matplotlib.use("Agg")
# Emit real <text> elements (searchable, few coordinates) rather than per-glyph
# <use> advances, so the SVG carries no long glyph-advance decimals.
matplotlib.rcParams["svg.fonttype"] = "none"
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap, BoundaryNorm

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

# four discrete PCMM fidelity tiers, navy family only (no teal)
TIER_COLORS = ["#eef2f8", "#b9c7de", "#5f7fb0", "#12233f"]
TIER_NAMES = ["representative", "characterized", "converged", "machine-validated"]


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


def fig1_authority_envelope():
    rows = load("KFE-077_authority_envelope.csv")
    mu = [float(r["mu"]) for r in rows]
    a = [float(r["a_bar"]) for r in rows]
    rr = [float(r["r_bar"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.2, 4.1))
    # tier bands along the maturity axis
    ax.axvspan(0.00, 0.25, color="#f3f5f9", zorder=0)
    ax.axvspan(0.25, 0.50, color="#eef2f8", zorder=0)
    ax.axvspan(0.50, 0.75, color="#e7ecf4", zorder=0)
    ax.axvspan(0.75, 1.00, color="#eef3ec", zorder=0)
    for x, lab in [(0.125, "3D"), (0.375, "shadow"), (0.625, "twin"), (0.875, "autonomy")]:
        ax.text(x, 1.04, lab, ha="center", fontsize=8, color=MUTED)
    ax.plot(mu, a, "-o", color=STEEL, lw=2.3, ms=5, zorder=3, label="magnitude authority  a_bar(mu)")
    ax.plot(mu, rr, "-s", color=GOLD, lw=2.3, ms=5, zorder=3, label="rate authority  r_bar(mu)")
    ax.axvline(0.75, color=PLASMA, lw=1.2, ls=":", zorder=2)
    ax.text(0.76, 0.12, "irreversible actions\nunlock at mu* = 0.75", fontsize=8, color=PLASMA_INK)
    ax.set_xlabel("effective maturity  mu = m_s x T(x)", color=INK)
    ax.set_ylabel("permitted authority (normalised)", color=INK)
    ax.set_title("Authority is monotone in evidence", color=INK, fontsize=12, loc="left")
    ax.set_xlim(0, 1.0)
    ax.set_ylim(0, 1.1)
    ax.legend(frameon=False, fontsize=8.5, loc="upper left")
    _frame(ax)
    _save(fig, "KFE-077_fig1_authority_envelope")


def fig2_membership():
    rows = load("KFE-077_membership.csv")
    r = [float(x["r_over_q"]) for x in rows]
    m = [float(x["M"]) for x in rows]

    fig, ax = plt.subplots(figsize=(7.2, 4.1))
    ax.axvspan(0.0, 1.0, color="#eef3ec", zorder=0)
    ax.text(0.5, 0.06, "inside the validated envelope", ha="center", fontsize=8, color=GREEN)
    ax.plot(r, m, "-", color=STEEL, lw=2.4, zorder=3)
    ax.axvline(1.0, color=PLASMA, lw=1.2, ls=":", zorder=2)
    ax.plot([1.0], [0.5], "o", color=PLASMA_INK, ms=7, zorder=4)
    ax.annotate("conformal quantile\nM = 0.5 at r = q", (1.0, 0.5), xytext=(1.08, 0.60),
                fontsize=8, color=PLASMA_INK)
    ax.set_xlabel("calibrated nonconformity distance  r(x) / q_(1-alpha)", color=INK)
    ax.set_ylabel("runtime membership  M(x)", color=INK)
    ax.set_title("Authority contracts as the state leaves the validated envelope",
                 color=INK, fontsize=12, loc="left")
    ax.set_xlim(0, 2.5)
    ax.set_ylim(-0.03, 1.05)
    _frame(ax)
    _save(fig, "KFE-077_fig2_membership")


def fig3_pcmm_matrix():
    rows = load("KFE-077_pcmm_matrix.csv")
    axes_cols = ["a1_representation", "a2_physics", "a3_code_verification",
                 "a4_solution_verification", "a5_model_validation", "a6_uncertainty"]
    axes_labels = ["represent.", "physics", "code\nverif.", "soln\nverif.",
                   "model\nvalid.", "UQ"]
    subs = [r["subsystem"] for r in rows]
    grid = [[int(r[c]) for c in axes_cols] for r in rows]

    cmap = ListedColormap(TIER_COLORS)
    norm = BoundaryNorm([-0.5, 0.5, 1.5, 2.5, 3.5], cmap.N)

    fig, ax = plt.subplots(figsize=(7.4, 4.3))
    ax.imshow(grid, cmap=cmap, norm=norm, aspect="auto")
    ax.set_xticks(range(len(axes_labels)))
    ax.set_xticklabels(axes_labels, fontsize=8.5, color=INK)
    ax.set_yticks(range(len(subs)))
    ax.set_yticklabels(subs, fontsize=8.5, color=INK)
    # annotate each cell with its tier; ring the one open-gate cell (NV model validation = 0)
    for i, row in enumerate(grid):
        for j, v in enumerate(row):
            txt = str(v)
            tc = "#ffffff" if v == 3 else INK
            ax.text(j, i, txt, ha="center", va="center", fontsize=9, color=tc, fontweight="bold")
            if subs[i].startswith("in-winding") and axes_cols[j] == "a5_model_validation":
                ax.add_patch(plt.Rectangle((j - 0.5, i - 0.5), 1, 1, fill=False,
                                           edgecolor=PLASMA, lw=2.4))
                ax.text(j, i - 0.42, "open gate", ha="center", va="bottom",
                        fontsize=7.2, color=PLASMA_INK)
    ax.set_title("PCMM credibility profile: subsystem x axis (tier 0 to 3)",
                 color=INK, fontsize=12, loc="left")
    ax.set_xticks([x - 0.5 for x in range(1, 6)], minor=True)
    ax.set_yticks([y - 0.5 for y in range(1, 6)], minor=True)
    ax.grid(which="minor", color="#ffffff", lw=2)
    ax.tick_params(which="both", length=0)
    # discrete legend
    handles = [plt.Line2D([0], [0], marker="s", ls="", ms=10, mfc=TIER_COLORS[k],
                          mec="#c9d2e0", label=f"{k}  {TIER_NAMES[k]}") for k in range(4)]
    ax.legend(handles=handles, frameon=False, fontsize=7.6, loc="upper left",
              bbox_to_anchor=(1.01, 1.0), handletextpad=0.4)
    _save(fig, "KFE-077_fig3_pcmm_matrix")


def main():
    os.makedirs(FIG, exist_ok=True)
    fig1_authority_envelope()
    fig2_membership()
    fig3_pcmm_matrix()
    print("KFE-077: figures regenerated into", os.path.relpath(FIG))


if __name__ == "__main__":
    main()
