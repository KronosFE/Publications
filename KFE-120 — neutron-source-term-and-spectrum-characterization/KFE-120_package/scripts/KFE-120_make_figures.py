#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-120 figure generator (Dec 2026 Edition).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 2  KFE-120_fig2_spectrum.{png,svg}  from  KFE-120_spectrum.csv
  Figure 3  KFE-120_fig3_windows.{png,svg}   from  KFE-120_reactions.csv
  Figure 4  KFE-120_fig4_position.{png,svg}  from  KFE-120_position.csv

All inputs are established public physics (DT reaction kinematics, the Brysk 1973
birth-line broadening relation, standard neutron transport, and evaluated reaction
thresholds from ENDF/B-VIII.0, the IRDFF-II dosimetry library and the FENDL fusion
library) or a clearly-labelled representative / conceptual shape from that public
physics. No Kronos-specific measured in-vessel flux or spectrum is used.

Brand palette only: Kronos navy, steel, gold/ochre, a green for the headline value,
plasma-pink accent. No gradients / glows / teal. Only dependency: matplotlib.

Run:  python3 KFE-120_make_figures.py
"""
import csv, os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

# keep SVG text as <text> (system fonts), not glyph outlines: smaller files and
# no glyph-coordinate soup (which can incidentally contain reserved substrings).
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
SKY = "#6f88b0"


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


def fig2_spectrum():
    rows = load("KFE-120_spectrum.csv")
    e = [float(r["energy_MeV"]) for r in rows]
    fus = [float(r["fusion_per_lethargy"]) for r in rows]
    ef, fis = [], []
    for r in rows:
        v = r["fission_per_lethargy"].strip()
        if v:
            ef.append(float(r["energy_MeV"]))
            fis.append(float(v))

    fig, ax = plt.subplots(figsize=(7.60, 4.40))
    ax.fill_between(e, fus, 0, color=STEEL, alpha=0.10, zorder=1)
    ax.plot(e, fus, "-", color=STEEL, lw=2.4, zorder=3,
            label="DT fusion source, in-vessel (representative)")
    ax.plot(ef, fis, "--", color=GOLD, lw=2.0, zorder=3,
            label="fission (Watt) birth spectrum")

    ax.axvline(14.1, color=PLASMA, lw=1.4, ls=":", zorder=2)
    ax.text(14.1, 1.045, "14.1 MeV\nDT peak", color=PLASMA_INK, fontsize=8.6,
            ha="center", va="bottom")
    ax.annotate("1/E slowing-down tail\n(flat in lethargy)", (1e-4, 0.12),
                xytext=(2e-6, 0.52), fontsize=8.2, color=MUTED,
                arrowprops=dict(arrowstyle="->", color=LINE, lw=0.9))
    ax.annotate("thermal bump\n(moderated region)", (2.5e-8, 0.38),
                xytext=(5e-8, 0.70), fontsize=8.2, color=MUTED,
                arrowprops=dict(arrowstyle="->", color=LINE, lw=0.9))
    ax.text(3.0, 0.40, "inelastic / elastic\nshoulder", color=STEEL, fontsize=8.2,
            ha="center", va="bottom")
    ax.text(6.0, 0.03, "fission negligible\nabove about 10 MeV", color=GOLD,
            fontsize=8.0, ha="center", va="bottom")

    ax.set_xscale("log")
    ax.set_xlim(1e-8, 20)
    ax.set_ylim(0, 1.22)
    ax.set_xlabel("neutron energy, MeV (log)", color=INK)
    ax.set_ylabel("flux per unit lethargy (normalized)", color=INK)
    ax.set_title("A 14 MeV peak on a moderated tail: the fusion in-vessel spectrum",
                 color=INK, fontsize=11.8, loc="left")
    ax.legend(frameon=False, fontsize=8.6, loc="upper left")
    _frame(ax)
    _save(fig, "KFE-120_fig2_spectrum")


def fig3_windows():
    rows = load("KFE-120_reactions.csv")
    labels = [r["channel"] for r in rows]
    starts = [float(r["window_start_MeV"]) for r in rows]
    ends = [float(r["window_end_MeV"]) for r in rows]
    # highlight the fusion-unique high-threshold channels
    colors = []
    for lab in labels:
        if "2n" in lab:
            colors.append(GREEN)
        elif "3n" in lab:
            colors.append(PLASMA_INK)
        elif "gamma" in lab:
            colors.append(STEEL)
        else:
            colors.append(NAVY)

    fig, ax = plt.subplots(figsize=(7.60, 4.55))
    y = list(range(len(rows)))[::-1]  # first row on top
    for yi, s, en, c, lab in zip(y, starts, ends, colors, labels):
        ax.plot([s, en], [yi, yi], color=c, lw=12, solid_capstyle="butt",
                zorder=3, alpha=0.92)
        ax.text(s, yi + 0.26, lab, color=c, fontsize=9.4, fontweight="bold",
                ha="left", va="bottom")

    # fission-spectrum reach band (labelled low, clear of the bars) and the DT line
    ax.axvspan(0.1, 10, color=GOLD, alpha=0.08, zorder=1)
    ax.text(1.0, -0.52, "fission-spectrum reach", color=GOLD,
            fontsize=8.2, ha="center", va="center")
    ax.axvline(14.1, color=PLASMA, lw=1.5, ls=":", zorder=4)
    ax.text(14.1, len(rows) - 0.30, "14.1 MeV DT line", color=PLASMA_INK,
            fontsize=8.6, ha="center", va="bottom")

    # the payoff, placed in the open left-centre space (no collisions)
    ax.text(3e-6, 1.25,
            "Only a 14.1 MeV DT source reaches the\n(n,2n) and (n,3n) windows; they are closed\nto thermal and fission-spectrum sources.",
            color=GREEN, fontsize=8.8, ha="left", va="center", linespacing=1.4)

    ax.set_xscale("log")
    ax.set_xlim(1e-8, 24)
    ax.set_ylim(-0.9, len(rows) + 0.1)
    ax.set_yticks([])
    ax.set_xlabel("neutron energy, MeV (log)", color=INK)
    ax.set_title("Reaction-energy windows: only a 14 MeV source reaches every channel",
                 color=INK, fontsize=11.6, loc="left")
    _frame(ax)
    _save(fig, "KFE-120_fig3_windows")


def fig4_position():
    rows = load("KFE-120_position.csv")
    regions = [r["region"].replace(" / ", "\n").replace(" ", "\n", 0) for r in rows]
    peak = [float(r["frac_14MeV_peak"]) for r in rows]
    fast = [float(r["frac_fast"]) for r in rows]
    epi = [float(r["frac_epi_thermal"]) for r in rows]
    x = list(range(len(rows)))

    # tidy two-line region labels
    wrap = {"first wall / near source": "first wall\n(near source)",
            "blanket front": "blanket\nfront", "blanket mid": "blanket\nmid",
            "reflector": "reflector", "behind moderator": "behind\nmoderator"}
    xl = [wrap.get(r["region"], r["region"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.60, 4.40))
    w = 0.62
    b1 = ax.bar(x, peak, w, color=GREEN, zorder=3, label="14 MeV peak")
    b2 = ax.bar(x, fast, w, bottom=peak, color=STEEL, zorder=3,
                label="fast shoulder (0.1 to 10 MeV)")
    bot2 = [p + f for p, f in zip(peak, fast)]
    b3 = ax.bar(x, epi, w, bottom=bot2, color=SKY, zorder=3,
                label="epithermal and thermal")

    for xi, p in zip(x, peak):
        if p >= 0.03:
            ax.text(xi, p / 2, f"{p:.2f}", ha="center", va="center",
                    color="white", fontsize=8.2, fontweight="bold")
    # best-channel annotation above each bar
    best = [r["best_channels"] for r in rows]
    for xi, bc in zip(x, best):
        ax.text(xi, 1.03, bc, ha="center", va="bottom", color=MUTED, fontsize=7.6)

    ax.set_xticks(x)
    ax.set_xticklabels(xl, fontsize=8.6)
    ax.set_ylim(0, 1.16)
    ax.set_ylabel("fraction of in-vessel flux (illustrative)", color=INK)
    ax.set_title("Position tailors the spectrum: hard at the wall, thermal behind a moderator",
                 color=INK, fontsize=11.2, loc="left")
    ax.legend(frameon=False, fontsize=8.4, loc="upper center",
              ncol=3, bbox_to_anchor=(0.5, -0.14))
    _frame(ax)
    ax.spines["left"].set_color("#c9d2e0")
    _save(fig, "KFE-120_fig4_position")


def main():
    os.makedirs(FIG, exist_ok=True)
    fig2_spectrum()
    fig3_windows()
    fig4_position()
    print("KFE-120: figures regenerated into", os.path.relpath(FIG))


if __name__ == "__main__":
    main()
