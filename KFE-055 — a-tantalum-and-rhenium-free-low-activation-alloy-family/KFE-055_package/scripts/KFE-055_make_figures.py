#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-055 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-055_fig1_formation.{png,svg}    from  KFE-055_leads.csv
  Figure 2  KFE-055_fig2_gibbs.{png,svg}        from  KFE-055_leads.csv
  Figure 3  KFE-055_fig3_activation.{png,svg}   from  KFE-055_activation.csv

Brand palette only: Kronos navy, gold, plasma-pink accent, a green for the
tantalum-free / clearable value. No gradients / glows / teal. Only dependency:
matplotlib.

Run:  python3 KFE-055_make_figures.py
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

KB = 8.617333e-5  # eV/K
T_SERVICE = 1000.0


def load(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _frame(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)


def _short(role):
    return (role.replace("equiatomic refractory HEA", "refractory\nHEA ref")
                .replace("blanket quinary (Ta-bearing)", "blanket\n(Ta)")
                .replace(" (Ta-bearing)", "\n(Ta)")
                .replace(" (Ta-free)", "\n(Ta-free)")
                .replace("DEC electrode", "DEC elec."))


def fig1_formation():
    rows = load("KFE-055_leads.csv")
    labels = [_short(r["role"]) for r in rows]
    ef = [float(r["Ef_eV_per_atom"]) for r in rows]
    fam = [r["family"] for r in rows]

    fig, ax = plt.subplots(figsize=(7.8, 4.1))
    x = list(range(len(ef)))
    colors = [STEEL if f == "Ta-bearing" else GREEN for f in fam]
    # thermal band +/- k_B T at 1000 K; the family sits near zero inside it
    band = KB * T_SERVICE
    ax.axhspan(-band, band, color="#eef3ec", zorder=0)
    ax.axhline(0, color="#c9d2e0", lw=1.0, zorder=1)
    ax.bar(x, ef, width=0.62, color=colors, zorder=3)
    for xi, v in zip(x, ef):
        ax.text(xi, v + (0.0015 if v >= 0 else -0.0015), ("+%.3f" % v if v >= 0 else "%.3f" % v),
                ha="center", va=("bottom" if v >= 0 else "top"), fontsize=8.0,
                color=(STEEL if v >= 0 else GREEN), fontweight="bold")

    # paired no-penalty arrows: Ta-bearing -> Ta-free, by duty
    def _idx(role):
        return [i for i, r in enumerate(rows) if r["role"] == role][0]
    pairs = [("divertor (Ta-bearing)", "divertor (Ta-free)", "-0.017"),
             ("first wall (Ta-bearing)", "first wall (Ta-free)", "-0.009")]
    for ta, free, d in pairs:
        i, j = _idx(ta), _idx(free)
        ax.annotate("", xy=(j, ef[j]), xytext=(i, ef[i]),
                    arrowprops=dict(arrowstyle="->", color=PLASMA_INK, lw=1.3,
                                    connectionstyle="arc3,rad=-0.25"))
        ax.text((i + j) / 2.0, max(ef[i], ef[j]) + 0.004, "dEf " + d,
                ha="center", fontsize=7.4, color=PLASMA_INK, fontweight="bold")

    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=7.2)
    ax.set_ylim(-0.026, 0.035)
    ax.set_ylabel("DFT formation energy $E_f$ (eV/atom)", fontsize=9.5, color=MUTED)
    ax.set_title("Removing tantalum costs no stability (BR-L2-A37)",
                 fontsize=10.4, color=INK, fontweight="bold", loc="left", pad=10)
    ax.text(0.985, 0.95, "shaded: thermal band $\\pm k_B T$ (1000 K)", transform=ax.transAxes,
            ha="right", va="top", fontsize=7.6, color=GREEN)
    ax.text(0.015, 0.14, "Quantum ESPRESSO / PBE, 16-atom BCC SQS cell.\nNavy: Ta-bearing.  Green: Ta- and Re-free family.",
            transform=ax.transAxes, fontsize=7.6, color=MUTED, va="bottom")
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-055_fig1_formation.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-055_fig1_formation.svg"))
    plt.close(fig)


def fig2_gibbs():
    rows = [r for r in load("KFE-055_leads.csv") if r["family"] == "Ta-free"]
    labels = [_short(r["role"]) for r in rows]
    ef = [float(r["Ef_eV_per_atom"]) for r in rows]
    mts = [float(r["minusTdS_eV_1000K"]) for r in rows]
    dg = [float(r["dG_mix_eV_per_atom_1000K"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.4, 4.1))
    import numpy as np
    x = np.arange(len(ef))
    w = 0.26
    ax.axhline(0, color="#c9d2e0", lw=1.0, zorder=1)
    ax.bar(x - w, ef, width=w, color=STEEL, zorder=3, label="$E_f$ (formation energy)")
    ax.bar(x, mts, width=w, color=GOLD, zorder=3, label="$-T\\,\\Delta S_{mix}$ (1000 K)")
    ax.bar(x + w, dg, width=w, color=PLASMA_INK, zorder=3, label="$\\Delta G_{mix}$ (sum)")

    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=8.0)
    ax.set_ylim(-0.15, 0.03)
    ax.set_ylabel("energy per atom (eV/atom)", fontsize=9.5, color=MUTED)
    ax.set_title("Entropy stabilises the family (BR-L2-A37)",
                 fontsize=10.4, color=INK, fontweight="bold", loc="left", pad=10)
    ax.legend(loc="lower center", fontsize=7.8, frameon=False, ncol=3,
              bbox_to_anchor=(0.5, -0.02))
    ax.text(0.985, 0.08, "$-T\\Delta S_{mix}$ = -0.10 to -0.13 eV/atom dwarfs the few-meV enthalpy",
            transform=ax.transAxes, ha="right", fontsize=7.8, color=GREEN, va="bottom", fontweight="bold")
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-055_fig2_gibbs.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-055_fig2_gibbs.svg"))
    plt.close(fig)


def fig3_activation():
    rows = load("KFE-055_activation.csv")
    series = {}
    for r in rows:
        series.setdefault(r["series"], []).append((float(r["time_yr"]), float(r["specific_activity_rel"])))

    fig, ax = plt.subplots(figsize=(7.6, 4.1))
    styles = {
        "tantalum-free family": dict(color=GREEN, marker="o", lw=2.2, label="tantalum- and rhenium-free family"),
        "tantalum-bearing analogue": dict(color=PLASMA, marker="s", lw=2.0, ls="--", label="tantalum-bearing analogue"),
    }
    for name, pts in series.items():
        pts.sort()
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        st = styles.get(name, dict(color=MUTED, marker="o", lw=1.8, label=name))
        ax.plot(xs, ys, **st, zorder=3)

    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.axhline(100, color=GOLD, lw=1.3, ls=":", zorder=2)
    ax.text(1.05, 120, "ILW / LLW boundary", fontsize=7.6, color=GOLD)
    ax.axhline(1, color=GREEN, lw=1.3, ls=":", zorder=2)
    ax.text(1.05, 1.2, "LLW / clearance boundary", fontsize=7.6, color=GREEN)
    ax.axvline(100, color="#c9d2e0", lw=1.0, zorder=1)
    ax.text(100, 4, "Ta-free clears\n~100 yr", ha="center", fontsize=7.4, color=MUTED)

    ax.set_xlim(1, 1000)
    ax.set_ylim(0.05, 1e4)
    ax.set_xlabel("time after shutdown (years, log)", fontsize=9.5, color=MUTED)
    ax.set_ylabel("specific activity (relative, log)", fontsize=9.5, color=MUTED)
    ax.set_title("The activation motivation: the tantalum-182 shoulder (BR-L2-A37)",
                 fontsize=10.0, color=INK, fontweight="bold", loc="left", pad=10)
    ax.text(0.015, 0.06, "illustrative of the qualitative effect, not a computed dose; the Ta-free family has no long-lived gamma shoulder.",
            transform=ax.transAxes, fontsize=7.2, color=MUTED, va="bottom")
    ax.legend(loc="upper right", fontsize=7.8, frameon=False)
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-055_fig3_activation.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-055_fig3_activation.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_formation()
    fig2_gibbs()
    fig3_activation()
    print("KFE-055 figures regenerated into ../figures/ (png + svg).")
