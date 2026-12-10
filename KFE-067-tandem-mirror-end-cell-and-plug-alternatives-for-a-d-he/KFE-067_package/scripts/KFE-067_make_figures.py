#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-067 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-067_fig1_stabilizer.{png,svg}  from  KFE-067_stabilizer.csv
  Figure 2  KFE-067_fig2_mirror.{png,svg}      from  KFE-067_mirror_scan.csv
  Figure 3  KFE-067_fig3_expander.{png,svg}    from  KFE-067_expander.csv

Brand palette only: Kronos navy, gold/ochre, plasma-pink accent, a green for the
selected / good value. No gradients / glows / teal. Only dependency: matplotlib.

Run:  python3 KFE-067_make_figures.py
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


def fig1_stabilizer():
    rows = load("KFE-067_stabilizer.csv")
    en = [r for r in rows if r["population"] == "energetic"]
    cold = [r for r in rows if r["population"] == "cold"]
    en.sort(key=lambda r: float(r["f_s"]))
    cold.sort(key=lambda r: float(r["f_s"]))

    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(7.8, 3.5),
                                  gridspec_kw={"width_ratios": [1.15, 1.0]})
    # LEFT: growth rate vs f_s
    xe = [float(r["f_s"]) for r in en]
    ye = [float(r["gamma_over_wci"]) for r in en]
    xc = [float(r["f_s"]) for r in cold]
    yc = [float(r["gamma_over_wci"]) for r in cold]
    ax.plot(xc, yc, "--o", color=STEEL, lw=1.6, ms=4.0, label="cold 3 keV (inert)")
    ax.plot(xe, ye, "-o", color=PLASMA, lw=2.4, ms=5.2, label="energetic 90 keV")
    ax.axvline(0.31, color=GOLD, lw=1.6, ls="--", zorder=1)
    ax.text(0.315, 0.0375, "f_s^crit 0.31", fontsize=7.6, color="#8a6a1e", va="top")
    ax.annotate("suppressed", xy=(0.45, 0.0), xytext=(0.30, 0.004),
                fontsize=7.8, color=GREEN, fontweight="bold")
    for x, y in zip(xe[:3], ye[:3]):
        ax.text(x, y + 0.0015, "%.4f" % y, fontsize=7.2, color=PLASMA_INK, ha="center")
    ax.set_xlim(-0.02, 0.48)
    ax.set_ylim(0, 0.042)
    ax.set_xlabel("stabilizer fraction f_s", fontsize=9.3, color=MUTED)
    ax.set_ylabel("growth rate gamma / omega_ci", fontsize=9.3, color=MUTED)
    ax.set_title("Kinetic stabilizer: the energetic population quenches the mode (AG-CX-03)",
                 fontsize=9.2, color=INK, fontweight="bold", loc="left", pad=8)
    ax.legend(fontsize=7.6, loc="upper right", frameon=False)
    _frame(ax)

    # RIGHT: amplification bars (log)
    amp = [(float(r["f_s"]), float(r["amplification"])) for r in en]
    xs = [a[0] for a in amp]
    ys = [a[1] for a in amp]
    cols = [NAVY, STEEL, "#50708f", GREEN]
    bars = ax2.bar(range(len(ys)), ys, color=cols, width=0.62, zorder=3, log=True)
    for i, v in enumerate(ys):
        ax2.text(i, v * 1.08, "%dx" % int(v), ha="center", va="bottom",
                 fontsize=8.6, color=INK, fontweight="bold")
    ax2.set_xticks(range(len(xs)))
    ax2.set_xticklabels(["%.2f" % x for x in xs], fontsize=8.2)
    ax2.set_ylim(1, 400)
    ax2.set_xlabel("stabilizer fraction f_s", fontsize=9.3, color=MUTED)
    ax2.set_ylabel("saturated amplification E_max / E0", fontsize=9.3, color=MUTED)
    ax2.set_title("amplification 145x to 3x", fontsize=9.2, color=INK,
                  fontweight="bold", loc="left", pad=8)
    _frame(ax2)

    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-067_fig1_stabilizer.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-067_fig1_stabilizer.svg"))
    plt.close(fig)


def fig2_mirror():
    rows = load("KFE-067_mirror_scan.csv")
    rows.sort(key=lambda r: float(r["R_mc"]))
    x = [float(r["R_mc"]) for r in rows]
    y = [float(r["Q_E"]) for r in rows]
    knee = next(r for r in rows if r["knee"] == "yes")
    kx, ky = float(knee["R_mc"]), float(knee["Q_E"])

    fig, ax = plt.subplots(figsize=(7.8, 4.0))
    ax.plot(x, y, "-o", color=NAVY, lw=2.3, ms=4.6, zorder=3)
    ax.plot([kx], [ky], marker="*", ms=19, color=GREEN, mec="#1c4a2b", mew=0.8, zorder=5)
    ax.annotate("design knee  R_mc 4.61 / 17 T / Q_E 1.318", xy=(kx, ky),
                xytext=(4.75, 1.26), fontsize=8.2, color=GREEN, fontweight="bold")
    ax.text(2.98, 1.138, "1.150", fontsize=8.0, color=STEEL, ha="left")
    ax.text(7.07, 1.56, "1.555", fontsize=8.0, color=STEEL, ha="right")
    ax.set_xlim(2.7, 7.3)
    ax.set_ylim(1.12, 1.60)
    ax.set_xlabel("central-cell mirror ratio R_mc  (on-axis mirror field B_m 11 to 26 T)",
                  fontsize=9.3, color=MUTED)
    ax.set_ylabel("engineering gain Q_E", fontsize=9.3, color=MUTED)
    ax.set_title("The mirror-ratio optimum is an interior knee (AG-CX-06)",
                 fontsize=10.0, color=INK, fontweight="bold", loc="left", pad=10)
    ax.text(0.99, 0.05, "gain rises at nearly constant dQ_E/dR_mc 0.099 against a near-linear expander penalty",
            transform=ax.transAxes, fontsize=7.2, color=MUTED, ha="right")
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-067_fig2_mirror.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-067_fig2_mirror.svg"))
    plt.close(fig)


def fig3_expander():
    rows = load("KFE-067_expander.csv")
    rows.sort(key=lambda r: float(r["Lambda"]))
    x = [float(r["Lambda"]) for r in rows]
    y = [float(r["q_end_MWm2"]) for r in rows]
    floor = next(r for r in rows if r["floor"] == "yes")
    fx, fy = float(floor["Lambda"]), float(floor["q_end_MWm2"])

    fig, ax = plt.subplots(figsize=(7.8, 3.9))
    ax.plot(x, y, "-o", color=NAVY, lw=2.3, ms=4.4, zorder=3)
    ax.axhline(2.5, color=PLASMA, lw=1.6, ls="--", zorder=2)
    ax.text(55, 2.9, "2.5 MW/m2 end-wall limit", fontsize=7.8, color=PLASMA_INK, va="bottom")
    ax.plot([fx], [fy], "o", ms=11, mfc="none", mec=PLASMA, mew=2.2, zorder=5)
    ax.annotate("design floor  Lambda 1447x", xy=(fx, fy), xytext=(300, 9),
                fontsize=8.2, color=PLASMA_INK, fontweight="bold")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlim(45, 2800)
    ax.set_ylim(1.2, 90)
    ax.set_xlabel("throat-area flux expansion Lambda (log)", fontsize=9.3, color=MUTED)
    ax.set_ylabel("end-wall heat flux q_end (MW/m2, log)", fontsize=9.3, color=MUTED)
    ax.set_title("The expander floor meets the end-wall limit exactly (AG-CX-11)",
                 fontsize=10.0, color=INK, fontweight="bold", loc="left", pad=10)
    ax.text(0.99, 0.92, "q_end = (P_ax/A_thr) / Lambda ; 2.72 GW through 0.752 m2",
            transform=ax.transAxes, fontsize=7.2, color=MUTED, ha="right")
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-067_fig3_expander.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-067_fig3_expander.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_stabilizer()
    fig2_mirror()
    fig3_expander()
    print("KFE-067 figures regenerated into ../figures/ (png + svg).")
