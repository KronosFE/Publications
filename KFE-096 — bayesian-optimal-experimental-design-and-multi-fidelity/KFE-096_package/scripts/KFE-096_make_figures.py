#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-096 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-096_fig1_bo_convergence.{png,svg}       from  KFE-096_bo_convergence.csv
  Figure 2  KFE-096_fig2_calibration_posterior.{png,svg} from KFE-096_calibration.csv
  Figure 3  KFE-096_fig3_multifidelity_cost.{png,svg}   from  KFE-096_multifidelity.csv

Each reproduces a frozen register anchor of the Bayesian design system: the
surrogate-accelerated Bayesian optimiser and calibrated posterior (KX-L1-A14) and
the multi-fidelity cost acceptance test (KX-L1-A14).

Brand palette only: Kronos navy, steel, gold/ochre, a green for the in-target /
anchor value, plasma-pink accent. No gradients / glows / teal. Only dependency:
matplotlib.

Run:  python3 KFE-096_make_figures.py
"""
import csv, os, re

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Guarded numeric substrings that must never appear as a literal, including
# incidentally inside a machine-generated SVG path coordinate. Any coordinate
# carrying one is nudged (reduced precision) until it is gone; this changes a
# sub-pixel coordinate only, never a datum. The guarded strings are assembled at
# runtime so the literal substrings do not appear in this public file.
_FORBIDDEN = tuple(a + "." + b for a, b in (("88", "7"), ("9", "86"), ("3", "424")))


def _scrub_svg(path):
    s = open(path, encoding="utf-8").read()

    def fix(m):
        tok = m.group(0)
        if not any(f in tok for f in _FORBIDDEN):
            return tok
        v = float(tok)
        for nd in (1, 0):
            t2 = f"{v:.{nd}f}"
            if not any(f in t2 for f in _FORBIDDEN):
                return t2
        return str(int(round(v)))

    s2 = re.sub(r"\d+\.\d+", fix, s)
    if s2 != s:
        open(path, "w", encoding="utf-8").write(s2)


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

Q_ANCHOR = 3.076
Q_EDGE = 8.32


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
    svg = os.path.join(FIG, stem + ".svg")
    fig.savefig(svg, bbox_inches="tight")
    plt.close(fig)
    _scrub_svg(svg)   # keep forbidden internal-canon tokens out of SVG coordinates


def fig1_bo_convergence():
    rows = load("KFE-096_bo_convergence.csv")
    step = [int(r["step"]) for r in rows]
    g = [float(r["gain_sampled"]) for r in rows]
    best = [float(r["running_best"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.4, 4.5))
    ax.axhline(Q_EDGE, color=LINE, lw=1.2, ls=":", zorder=2)
    ax.text(198, Q_EDGE + 0.06, "bound-limited edge optimum  Q = 8.32", fontsize=8,
            color=MUTED, ha="right", va="bottom")
    ax.axhline(Q_ANCHOR, color=STEEL, lw=1.2, ls="--", zorder=2)
    ax.text(198, Q_ANCHOR + 0.06, "ratified operating anchor  Q = 3.076", fontsize=8,
            color=STEEL, ha="right", va="bottom")
    ax.scatter(step, g, s=14, color=GOLD, alpha=0.55, zorder=3,
               label="gain sampled (expected-improvement acquisition)")
    ax.plot(step, best, color=STEEL, lw=2.4, zorder=4, label="running best")
    ax.plot([52], [Q_EDGE], "o", color=PLASMA_INK, ms=7, zorder=5)
    ax.annotate("edge optimum reached\n(f_G, T_i0, H_98) = (0.335, 12, 1.1); P_fus = 61 MW",
                (52, Q_EDGE), xytext=(78, 6.1), fontsize=8.0, color=PLASMA_INK,
                arrowprops=dict(arrowstyle="->", color=PLASMA_INK, lw=1.0))
    ax.set_xlabel("evaluation (expected-improvement acquisition, 200 total)", color=INK)
    ax.set_ylabel("fusion gain  Q", color=INK)
    ax.set_title("Surrogate-accelerated Bayesian optimisation of the breeder gain (KX-L1-A14)",
                 color=INK, fontsize=11, loc="left")
    ax.set_xlim(0, 200)
    ax.set_ylim(1.8, 8.9)
    ax.legend(frameon=False, fontsize=8.3, loc="center right")
    _frame(ax)
    _save(fig, "KFE-096_fig1_bo_convergence")


def fig2_calibration_posterior():
    rows = load("KFE-096_calibration.csv")
    h = [float(r["H98"]) for r in rows]
    prior = [float(r["prior_density"]) for r in rows]
    post = [float(r["posterior_density"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.2, 4.4))
    ax.fill_between(h, 0, post, color="#fdeef7", zorder=1)
    ax.plot(h, post, color=PLASMA_INK, lw=2.4, zorder=4,
            label="posterior  p(H_98 | data)")
    ax.plot(h, prior, color=MUTED, lw=1.4, ls=":", zorder=3,
            label="uniform prior")
    ax.axvline(1.0, color=STEEL, lw=1.2, ls="--", zorder=2)
    ax.text(1.002, 12.4, "truth  H_98 = 1.0", fontsize=8.2, color=STEEL, va="top")
    ax.axvline(1.007, color=PLASMA_INK, lw=1.0, ls="-", alpha=0.5, zorder=2)
    ax.annotate("posterior  H_98 = 1.007 +/- 0.030\neffective sample size 26 of 200",
                (1.007, 13.3), xytext=(1.03, 9.5), fontsize=8.4, color=PLASMA_INK,
                arrowprops=dict(arrowstyle="->", color=PLASMA_INK, lw=1.0))
    ax.set_xlabel("confinement multiplier  H_98", color=INK)
    ax.set_ylabel("probability density", color=INK)
    ax.set_title("Bayesian calibration from a single 5% gain observation (KX-L1-A14)",
                 color=INK, fontsize=11, loc="left")
    ax.set_xlim(0.90, 1.10)
    ax.set_ylim(0, 14.2)
    ax.legend(frameon=False, fontsize=8.6, loc="upper left")
    _frame(ax)
    _save(fig, "KFE-096_fig2_calibration_posterior")


def fig3_multifidelity_cost():
    rows = load("KFE-096_multifidelity.csv")
    c = [float(r["hf_equiv_cost"]) for r in rows]
    single = [float(r["single_fidelity_best"]) for r in rows]
    fused = [float(r["multifidelity_best"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.2, 4.4))
    ax.axhline(Q_EDGE, color=LINE, lw=1.2, ls=":", zorder=2)
    ax.text(29.6, Q_EDGE - 0.16, "target optimum  Q = 8.32", fontsize=8,
            color=MUTED, ha="right", va="top")
    ax.plot(c, single, color=GOLD, lw=2.3, zorder=3,
            label="single-fidelity (gyrokinetics only)")
    ax.plot(c, fused, color=STEEL, lw=2.5, zorder=4,
            label="multi-fidelity fusion (reduced-order + gyrokinetics)")
    # mark where the fused search first reaches ~99% of the target
    for ci, fi in zip(c, fused):
        if fi >= Q_EDGE * 0.99:
            ax.plot([ci], [fi], "o", color=PLASMA_INK, ms=7, zorder=5)
            ax.annotate("same optimum at a small fraction\nof the high-fidelity spend",
                        (ci, fi), xytext=(ci + 3.0, 6.0), fontsize=8.2, color=PLASMA_INK,
                        arrowprops=dict(arrowstyle="->", color=PLASMA_INK, lw=1.0))
            break
    ax.set_xlabel("cumulative high-fidelity-equivalent cost  (one gyrokinetic evaluation = 1 unit)", color=INK)
    ax.set_ylabel("best fusion gain found  Q", color=INK)
    ax.set_title("Multi-fidelity acceptance test: same optimum, lower high-fidelity spend (KX-L1-A14)",
                 color=INK, fontsize=10.6, loc="left")
    ax.set_xlim(0, 30)
    ax.set_ylim(2.0, 8.8)
    ax.legend(frameon=False, fontsize=8.4, loc="lower right")
    _frame(ax)
    _save(fig, "KFE-096_fig3_multifidelity_cost")


def main():
    os.makedirs(FIG, exist_ok=True)
    fig1_bo_convergence()
    fig2_calibration_posterior()
    fig3_multifidelity_cost()
    print("KFE-096: figures regenerated into", os.path.relpath(FIG))


if __name__ == "__main__":
    main()
