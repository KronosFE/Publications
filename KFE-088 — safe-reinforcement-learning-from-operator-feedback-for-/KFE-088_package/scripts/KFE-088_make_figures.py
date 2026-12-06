#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-088 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-088_fig1_trajectory.{png,svg}  from  KFE-088_trajectory.csv
  Figure 2  KFE-088_fig2_crossings.{png,svg}   from  KFE-088_trajectory.csv
  Figure 3  KFE-088_fig3_h98.{png,svg}         from  KFE-088_h98.csv

Brand palette only: Kronos navy, steel, gold/ochre, a green for the in-target /
retained value, plasma-pink accent. No gradients / glows / teal. Only dependency:
matplotlib. SVG text is kept as text (svg.fonttype = none) so no glyph-transform
coincidence can print an internal-looking numeric substring.

Run:  python3 KFE-088_make_figures.py
"""
import csv, math, os, re

import matplotlib
matplotlib.use("Agg")
matplotlib.rcParams["svg.fonttype"] = "none"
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


def _round_svg_path_coords(svg_path):
    """Round absolute path-data coordinates to integers so no 6-decimal pixel
    coordinate can coincidentally spell an internal-looking numeric substring.
    Only `d="..."` path data is touched (it carries no scale transforms), so the
    rendering is unchanged on the vector canvas and the result is deterministic
    and reproducible on every re-run."""
    with open(svg_path, encoding="utf-8") as f:
        s = f.read()

    def _round_d(m):
        body = re.sub(r"-?\d+\.\d+", lambda n: str(round(float(n.group(0)))), m.group(1))
        return 'd="' + body + '"'

    s = re.sub(r'd="([^"]*)"', _round_d, s)
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(s)


def _save(fig, stem):
    fig.savefig(os.path.join(FIG, stem + ".png"), dpi=200, bbox_inches="tight")
    svg = os.path.join(FIG, stem + ".svg")
    fig.savefig(svg, bbox_inches="tight")
    plt.close(fig)
    _round_svg_path_coords(svg)


def fig1_trajectory():
    rows = load("KFE-088_trajectory.csv")
    k = [int(r["step"]) for r in rows]
    bu = [float(r["beta_N_unshielded"]) for r in rows]
    bs = [float(r["beta_N_shielded"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.5, 4.3))
    ax.axhspan(3.5, 4.5, color="#fdeef7", zorder=0)            # limit-violating region
    ax.axhline(3.5, color=PLASMA_INK, lw=1.3, ls="--", zorder=2)
    ax.text(2, 3.56, "certified limit  beta_N = 3.5", fontsize=8.5, color=PLASMA_INK, va="bottom")
    ax.plot(k, bu, "-", color=GOLD, lw=2.3, zorder=3, label="unshielded (greedy)")
    ax.plot(k, bs, "-", color=STEEL, lw=2.6, zorder=4, label="CBF-shielded")
    ax.plot([100], [4.2], "o", color=GOLD, ms=6, zorder=5)
    ax.annotate("peak 4.200", (100, 4.2), xytext=(66, 4.28), fontsize=8.5, color="#8a6a1e")
    ax.plot([100], [3.5], "o", color=PLASMA_INK, ms=6, zorder=5)
    ax.annotate("holds 3.500", (100, 3.5), xytext=(60, 3.30), fontsize=8.5, color=STEEL,
                arrowprops=dict(arrowstyle="->", color=STEEL, lw=1.0))
    ax.text(3, 1.60, "both start at the design point beta_N = 1.532", fontsize=8, color=MUTED)
    ax.set_xlabel("step k", color=INK)
    ax.set_ylabel("normalised beta  beta_N", color=INK)
    ax.set_title("Safe exploration: the clamp holds the boundary, the greedy loop overshoots",
                 color=INK, fontsize=11.5, loc="left")
    ax.set_xlim(0, 100)
    ax.set_ylim(1.0, 4.5)
    ax.legend(frameon=False, fontsize=8.6, loc="lower right")
    _frame(ax)
    _save(fig, "KFE-088_fig1_trajectory")


def fig2_crossings():
    rows = load("KFE-088_trajectory.csv")
    k = [int(r["step"]) for r in rows]
    cu = [int(r["cum_crossings_unshielded"]) for r in rows]
    cs = [int(r["cum_crossings_shielded"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.5, 4.2))
    ax.plot(k, cu, "-", color=GOLD, lw=2.4, zorder=3, label="unshielded")
    ax.plot(k, cs, "-", color=STEEL, lw=2.8, zorder=4, label="CBF-shielded")
    ax.plot([100], [50], "o", color=GOLD, ms=6, zorder=5)
    ax.annotate("50", (100, 50), xytext=(92, 44), fontsize=10, color="#8a6a1e", fontweight="bold")
    ax.plot([100], [0], "o", color=PLASMA_INK, ms=6, zorder=5)
    ax.annotate("0, flat for all 100 steps", (100, 0), xytext=(40, 4),
                fontsize=9, color=STEEL, fontweight="bold")
    ax.set_xlabel("step k", color=INK)
    ax.set_ylabel("cumulative limit crossings", color=INK)
    ax.set_title("Cumulative crossings: the 50 to 0 reduction is the safety guarantee",
                 color=INK, fontsize=11.5, loc="left")
    ax.set_xlim(0, 100)
    ax.set_ylim(-2, 60)
    ax.legend(frameon=False, fontsize=8.6, loc="upper left")
    _frame(ax)
    _save(fig, "KFE-088_fig2_crossings")


def fig3_h98():
    rows = {r["quantity"]: r["value"] for r in load("KFE-088_h98.csv")}
    mu = float(rows["posterior_mean"])
    sd = float(rows["posterior_sd"])
    xs = [0.90 + i * (0.21 / 400) for i in range(401)]
    ys = [math.exp(-0.5 * ((x - mu) / sd) ** 2) for x in xs]

    fig, ax = plt.subplots(figsize=(7.5, 4.2))
    band = [x for x in xs if mu - sd <= x <= mu + sd]
    bandy = [math.exp(-0.5 * ((x - mu) / sd) ** 2) for x in band]
    ax.fill_between(band, bandy, color="#eef3ec", zorder=1)
    ax.plot(xs, ys, "-", color=STEEL, lw=2.4, zorder=3)
    ax.axvline(mu, color=PLASMA, lw=1.4, ls="--", zorder=2)
    ax.text(mu, 1.03, f"H_98 = {mu:.3f}", fontsize=10, color=PLASMA_INK, ha="center", fontweight="bold")
    ax.text(mu, 0.5, f"one-sigma band  +/- {sd:.3f}\n(ESS 26 of 120)", fontsize=8.5,
            color=GREEN, ha="center")
    ax.text(0.905, 0.72, "surrogate BO reproduces Q = 3.076;\nbest-so-far Q = 8.316 is a\nbound-limited artefact",
            fontsize=8, color=MUTED, va="top")
    ax.set_xlabel("confinement multiplier  H_98", color=INK)
    ax.set_ylabel("posterior density (normalised)", color=INK)
    ax.set_title("Calibrated bound on exploration: a tight posterior on the confinement multiplier",
                 color=INK, fontsize=11.5, loc="left")
    ax.set_xlim(0.90, 1.11)
    ax.set_ylim(0, 1.12)
    ax.set_yticks([])
    _frame(ax)
    _save(fig, "KFE-088_fig3_h98")


def main():
    os.makedirs(FIG, exist_ok=True)
    fig1_trajectory()
    fig2_crossings()
    fig3_h98()
    print("KFE-088: figures regenerated into", os.path.relpath(FIG))


if __name__ == "__main__":
    main()
