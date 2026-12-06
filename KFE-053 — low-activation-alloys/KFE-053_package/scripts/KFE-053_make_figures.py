#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-053 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-053_fig1_formation.{png,svg}    from  KFE-053_leads.csv
  Figure 2  KFE-053_fig2_gibbs.{png,svg}        from  KFE-053_leads.csv
  Figure 3  KFE-053_fig3_activation.{png,svg}   from  KFE-053_activation.csv

Brand palette only: Kronos navy, gold, plasma-pink accent, a green for the
tantalum-free / clearable value. No gradients / glows / teal. Only dependency:
matplotlib.

Run:  python3 KFE-053_make_figures.py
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
    return (role.replace("refractory HEA (equiatomic)", "refractory HEA")
                .replace("Ta-free ", "Ta-free\n"))


def fig1_formation():
    rows = load("KFE-053_leads.csv")
    labels = [_short(r["role"]) for r in rows]
    ef = [float(r["Ef_eV_per_atom"]) for r in rows]
    fam = [r["family"] for r in rows]

    fig, ax = plt.subplots(figsize=(7.6, 4.0))
    x = list(range(len(ef)))
    colors = [STEEL if f == "Ta-bearing" else GREEN for f in fam]
    # thermal band +/- k_B T at 1000 K (upper edge beyond the visible window; leads sit near zero inside it)
    band = KB * T_SERVICE
    ax.axhspan(-band, band, color="#eef3ec", zorder=0)
    ax.axhline(0, color="#c9d2e0", lw=1.0, zorder=1)
    ax.bar(x, ef, width=0.6, color=colors, zorder=3)
    for xi, v in zip(x, ef):
        ax.text(xi, v + (0.0016 if v >= 0 else -0.0016), ("+%.3f" % v if v >= 0 else "%.3f" % v),
                ha="center", va=("bottom" if v >= 0 else "top"), fontsize=8.2,
                color=(STEEL if v >= 0 else GREEN), fontweight="bold")
    # refuted spurious value
    ax.axhline(-0.172, color=PLASMA, lw=1.4, ls="--", zorder=2)
    ax.text(0.02, -0.172, "refuted spurious screen value -0.172 eV/atom",
            transform=ax.get_yaxis_transform(), va="bottom", fontsize=7.8, color=PLASMA_INK)

    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=7.6)
    ax.set_ylim(-0.19, 0.035)
    ax.set_ylabel("DFT formation energy $E_f$ (eV/atom)", fontsize=9.5, color=MUTED)
    ax.set_title("The near-neutral formation-energy family (BR-L2-A9)",
                 fontsize=10.4, color=INK, fontweight="bold", loc="left", pad=10)
    ax.text(0.985, 0.95, "shaded: thermal band $\\pm k_B T$ (1000 K)", transform=ax.transAxes,
            ha="right", va="top", fontsize=7.6, color=GREEN)
    ax.text(0.015, 0.47, "Quantum ESPRESSO / PBE, coarse 16-atom SQS cell.\nBlue: Ta-bearing leads.  Green: Ta-free variants.",
            transform=ax.transAxes, fontsize=7.6, color=MUTED, va="top")
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-053_fig1_formation.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-053_fig1_formation.svg"))
    plt.close(fig)


def fig2_gibbs():
    rows = load("KFE-053_leads.csv")
    labels = [_short(r["role"]) for r in rows]
    ef = [float(r["Ef_eV_per_atom"]) for r in rows]
    dg = [float(r["dG_mix_eV_per_atom_1000K"]) for r in rows]
    mts = [g - e for e, g in zip(ef, dg)]   # -T dS_mix = dG - Ef

    fig, ax = plt.subplots(figsize=(7.8, 4.1))
    import numpy as np
    x = np.arange(len(ef))
    w = 0.26
    ax.axhline(0, color="#c9d2e0", lw=1.0, zorder=1)
    b1 = ax.bar(x - w, ef, width=w, color=STEEL, zorder=3, label="$E_f$ (formation energy)")
    b2 = ax.bar(x, mts, width=w, color=GOLD, zorder=3, label="$-T\\,\\Delta S_{mix}$ (1000 K)")
    b3 = ax.bar(x + w, dg, width=w, color=PLASMA_INK, zorder=3, label="$\\Delta G_{mix}$ (sum)")

    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=7.4)
    ax.set_ylim(-0.15, 0.04)
    ax.set_ylabel("energy per atom (eV/atom)", fontsize=9.5, color=MUTED)
    ax.set_title("Entropy carries the family to a negative mixing free energy (BR-L2-A9, BR-L2-A35)",
                 fontsize=10.0, color=INK, fontweight="bold", loc="left", pad=10)
    ax.legend(loc="lower left", fontsize=7.8, frameon=False, ncol=3,
              bbox_to_anchor=(0.0, -0.015))
    ax.text(0.985, 0.08, "every near-neutral lead: $\\Delta G_{mix}$ = -0.11 to -0.12 eV/atom",
            transform=ax.transAxes, ha="right", fontsize=8.0, color=GREEN, va="bottom", fontweight="bold")
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-053_fig2_gibbs.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-053_fig2_gibbs.svg"))
    plt.close(fig)


def fig3_activation():
    rows = load("KFE-053_activation.csv")
    series = {}
    for r in rows:
        series.setdefault(r["series"], []).append((float(r["time_yr"]), float(r["specific_activity_rel"])))

    fig, ax = plt.subplots(figsize=(7.6, 4.1))
    styles = {
        "entropy-stabilized HEA family": dict(color=STEEL, marker="o", lw=2.2, label="entropy-stabilized HEA family"),
        "Nb/Zr-bearing reference": dict(color=PLASMA, marker="s", lw=2.0, ls="--", label="Nb/Zr-bearing reference"),
    }
    for name, pts in series.items():
        pts.sort()
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        st = styles.get(name, dict(color=MUTED, marker="o", lw=1.8, label=name))
        ax.plot(xs, ys, **st, zorder=3)

    ax.set_xscale("log")
    ax.set_yscale("log")
    # class thresholds (relative units): ILW/LLW boundary = 100, LLW/clearance boundary = 1
    ax.axhline(100, color=GOLD, lw=1.3, ls=":", zorder=2)
    ax.text(1.05, 120, "ILW / LLW boundary", fontsize=7.6, color=GOLD)
    ax.axhline(1, color=GREEN, lw=1.3, ls=":", zorder=2)
    ax.text(1.05, 1.2, "LLW / clearance boundary", fontsize=7.6, color=GREEN)
    # crossing markers for the HEA family
    ax.axvline(10, color="#c9d2e0", lw=1.0, zorder=1)
    ax.axvline(100, color="#c9d2e0", lw=1.0, zorder=1)
    ax.text(10, 300, "ILW to LLW\n~10 yr", ha="center", fontsize=7.4, color=MUTED)
    ax.text(100, 4, "LLW to clearance\n~100 yr", ha="center", fontsize=7.4, color=MUTED)

    ax.set_xlim(1, 1000)
    ax.set_ylim(0.05, 1e4)
    ax.set_xlabel("time after shutdown (years, log)", fontsize=9.5, color=MUTED)
    ax.set_ylabel("specific activity (relative, log)", fontsize=9.5, color=MUTED)
    ax.set_title("The activation clearance ladder (BR-L2-A37)",
                 fontsize=10.4, color=INK, fontweight="bold", loc="left", pad=10)
    ax.text(0.015, 0.06, "illustrative decay with the frozen class-crossing anchors; HEA long-lived fraction zero.",
            transform=ax.transAxes, fontsize=7.4, color=MUTED, va="bottom")
    ax.legend(loc="upper right", fontsize=7.8, frameon=False)
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-053_fig3_activation.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-053_fig3_activation.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_formation()
    fig2_gibbs()
    fig3_activation()
    print("KFE-053 figures regenerated into ../figures/ (png + svg).")
