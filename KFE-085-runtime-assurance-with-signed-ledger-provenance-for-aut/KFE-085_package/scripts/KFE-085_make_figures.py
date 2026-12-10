#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-085: Runtime Assurance with Signed-Ledger Provenance.
Regenerate the three package figures (PNG + SVG) from the frozen CSVs in ../data/.

Brand palette only: navy, gold, plasma-pink; no gradients, glows or teal.
Run KFE-085_make_data.py first so ../data/ is populated.

Usage:  python3 -I KFE-085_make_figures.py
"""
import csv, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import ScalarFormatter

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.normpath(os.path.join(HERE, "..", "data"))
FIG = os.path.normpath(os.path.join(HERE, "..", "figures"))
os.makedirs(FIG, exist_ok=True)

NAVY = "#12233f"; GOLD = "#b8882e"; PLASMA = "#F24FAA"
INK = "#101724"; MUTED = "#5a6472"; GREEN = "#2f7a44"; LINE = "#c9d2e0"

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 10, "axes.edgecolor": MUTED,
    "axes.labelcolor": INK, "text.color": INK, "xtick.color": MUTED,
    "ytick.color": MUTED, "axes.titlesize": 11, "figure.dpi": 150,
})


def load(name):
    with open(os.path.join(DATA, name), encoding="utf-8") as f:
        return list(csv.reader(f))[1:]


def save(fig, stem):
    fig.savefig(os.path.join(FIG, stem + ".png"), bbox_inches="tight", facecolor="white")
    fig.savefig(os.path.join(FIG, stem + ".svg"), bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"  wrote figures/{stem}.png + .svg")


def fig1_breeder_clamp():
    rows = load("KFE-085_breeder_clamp_trace.csv")
    step = [int(r[0]) for r in rows]
    unc = [float(r[1]) for r in rows]
    cl = [float(r[2]) for r in rows]
    fig, ax = plt.subplots(figsize=(7.2, 3.9))
    ax.axhspan(3.5, 4.35, color="#fdeef7", zorder=0)  # unsafe band
    ax.axhline(3.5, color=PLASMA, lw=1.4, ls="--", zorder=2)
    ax.plot(step, unc, color=GOLD, lw=1.8, label="uncertified greedy (50/100 violations)")
    ax.plot(step, cl, color=GREEN, lw=2.2, label="certified CBF clamp (0/100 violations)")
    ax.annotate(r"peak $\beta_N$ = 4.200", xy=(70, 4.200), xytext=(44, 4.15),
                color=GOLD, fontsize=9,
                arrowprops=dict(arrowstyle="->", color=GOLD, lw=1))
    ax.text(2, 3.56, "barrier  " + r"$\beta_N \leq 3.5$", color=PLASMA, fontsize=8.5)
    ax.set_xlabel("control step"); ax.set_ylabel(r"normalised pressure $\beta_N$")
    ax.set_title("Certified backbone on the breeder (KX-L1-A13)", color=NAVY, loc="left")
    ax.set_ylim(1.4, 4.35); ax.set_xlim(0, 99)
    ax.legend(loc="lower right", frameon=False, fontsize=8.5)
    ax.grid(axis="y", color=LINE, lw=0.6)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    save(fig, "KFE-085_fig1_breeder_clamp")


def fig2_burner_map():
    rows = load("KFE-085_burner_beta_qe_map.csv")
    Ti = [float(r[0]) for r in rows]
    bc = [float(r[1]) for r in rows]
    qe = [float(r[2]) for r in rows]
    fig, ax = plt.subplots(figsize=(7.5, 4.05))
    ax.axhspan(0.60, 0.74, color="#fdeef7", zorder=0)
    ax.axhline(0.60, color=PLASMA, lw=1.4, ls="--", zorder=2)
    ax.plot(Ti, bc, color=NAVY, lw=2.2, label=r"toolkit $\beta_c(T_i)$ map")
    ax.plot(105.2, 0.60, "o", color=PLASMA, ms=6, zorder=5)
    ax.annotate("crossing 105.2 keV", xy=(105.2, 0.60), xytext=(108, 0.555),
                color=MUTED, fontsize=8.5,
                arrowprops=dict(arrowstyle="->", color=MUTED, lw=1))
    ax.plot(128, 0.702, "s", color=GOLD, ms=6, zorder=5)
    ax.text(120, 0.712, r"greedy $\beta_c$=0.702", color=GOLD, fontsize=8.5)
    ax.text(71, 0.61, r"barrier $\beta_c \leq 0.60$", color=PLASMA, fontsize=8.5)
    ax.set_xlabel(r"ion temperature $T_i$  (keV)")
    ax.set_ylabel(r"central-cell $\beta_c$", color=NAVY)
    ax.set_title("Certified backbone on the burner (KX-L1-A13-BU)", color=NAVY, loc="left")
    ax.set_ylim(0.50, 0.74); ax.set_xlim(70, 130)
    ax.grid(axis="y", color=LINE, lw=0.6)
    ax2 = ax.twinx()
    ax2.plot(Ti, qe, color=GOLD, lw=1.8, ls="-.", label=r"engineering gain $Q_E(T_i)$")
    ax2.set_ylabel(r"engineering gain $Q_E$", color=GOLD)
    ax2.tick_params(axis="y", colors=GOLD)
    ax2.set_ylim(0.6, 1.45)
    ax.text(91, 0.552, "design point\n(90 keV, 0.55)", color=MUTED, fontsize=8)
    for s in ("top",):
        ax.spines[s].set_visible(False); ax2.spines[s].set_visible(False)
    lines = ax.get_lines()[:1] + ax2.get_lines()[:1]
    ax.legend(lines, [l.get_label() for l in lines], loc="upper left",
              frameon=False, fontsize=8.5)
    save(fig, "KFE-085_fig2_burner_map")


def fig3_postdiction():
    rows = load("KFE-085_extrapolation_postdiction.csv")
    names = [r[0] for r in rows]
    rd = [float(r[1]) for r in rows]
    y = list(range(len(rows)))
    fig, ax = plt.subplots(figsize=(7.2, 4.1))
    ax.axvspan(0.85, 1.15, color="#eef3ec", zorder=0,
               label="IPB98(y,2) ±15% fit scatter")
    ax.axvline(1.0, color=MUTED, lw=1.0, ls=":")
    ax.axvline(1.19, color=NAVY, lw=1.6, label=r"mean $R_d$ = 1.19 ± 0.21")
    ax.scatter(rd, y, color=GOLD, s=46, zorder=5, edgecolor=NAVY, lw=0.8)
    ax.set_yticks(y); ax.set_yticklabels(names, fontsize=8.5)
    ax.set_xlabel(r"experiment / prediction confinement ratio  $R_d$")
    ax.set_title("Extrapolation ledger post-diction (KX-L1-A7)", color=NAVY, loc="left")
    ax.set_xlim(0.8, 1.55)
    ax.invert_yaxis()
    ax.legend(loc="lower right", frameon=False, fontsize=8.5)
    ax.grid(axis="x", color=LINE, lw=0.6)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    save(fig, "KFE-085_fig3_extrapolation_postdiction")


def figures_index():
    idx = [
        ["figure", "file", "source_data", "serial", "caption"],
        ["fig1", "KFE-085_fig1_breeder_clamp.png", "KFE-085_breeder_clamp_trace.csv",
         "KX-L1-A13", "Breeder beta_N clamp trace: uncertified 50/100 vs certified 0/100, peak 4.200."],
        ["fig2", "KFE-085_fig2_burner_map.png", "KFE-085_burner_beta_qe_map.csv",
         "KX-L1-A13-BU", "Burner beta_c(T_i) and Q_E(T_i) map; barrier 0.60 crossed at 105.2 keV."],
        ["fig3", "KFE-085_fig3_extrapolation_postdiction.png", "KFE-085_extrapolation_postdiction.csv",
         "KX-L1-A7", "Nine-device post-diction: R_d = 1.19 +/- 0.21 within the IPB98(y,2) +/-15% band."],
    ]
    with open(os.path.join(FIG, "KFE-085_figures_index.csv"), "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows(idx)
    print("  wrote figures/KFE-085_figures_index.csv")


if __name__ == "__main__":
    print("KFE-085: regenerating package figures")
    fig1_breeder_clamp()
    fig2_burner_map()
    fig3_postdiction()
    figures_index()
    print("done.")
