#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-029 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-029_fig1_loadladder.{png,svg}  from  KFE-029_loadcases.csv
  Figure 2  KFE-029_fig2_hierarchy.{png,svg}   from  KFE-029_hierarchy.csv
  Figure 3  KFE-029_fig3_fracture.{png,svg}    from  KFE-029_fracture.csv

Brand palette only: Kronos navy, gold, plasma-pink accent. No gradients / glows / teal.
Only dependency: matplotlib.

Run:  python3 KFE-029_make_figures.py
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
PLASMA = "#F24FAA"
INK = "#1b2431"
MUTED = "#5a6472"
ALLOW = "#9aa6b6"


def load(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def fig1_loadladder():
    rows = load("KFE-029_loadcases.csv")
    # the four stress load cases that share the MPa / 800 MPa allowable axis
    order = [
        ("electromagnetic\nself-field", 84, "9.5x", STEEL),
        ("fast-detected\nquench (63 K)", 245, "3.3x", GOLD),
        ("unmitigated\nquench (200 K)", 476, "1.7x", "#9aa6b6"),
        ("real-CAD\nstructural jacket", 579, "1.38x", PLASMA),
    ]
    labels = [o[0] for o in order]
    vals = [o[1] for o in order]
    sfs = [o[2] for o in order]
    cols = [o[3] for o in order]

    fig, ax = plt.subplots(figsize=(7.4, 3.9))
    x = list(range(len(vals)))
    bars = ax.bar(x, vals, width=0.62, color=cols, zorder=3)
    ax.axhline(800, color=STEEL, lw=1.6, ls="--", zorder=2)
    ax.text(len(vals) - 0.5, 812, "800 MPa structural allowable", color=STEEL,
            fontsize=9, ha="right", va="bottom", fontweight="bold")
    for xi, v, sf in zip(x, vals, sfs):
        ax.text(xi, v + 14, f"{v} MPa", ha="center", fontsize=9.5, color=INK, fontweight="bold")
        ax.text(xi, v / 2, sf, ha="center", va="center", fontsize=11, color="#ffffff", fontweight="bold")
    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=8.6)
    ax.set_ylim(0, 880)
    ax.set_ylabel("von Mises equivalent stress  (MPa)", fontsize=9.5, color=MUTED)
    ax.set_title("Centrepost structural load-case ladder against the 800 MPa allowable",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.text(0, -0.30, "Safety factors (allowable / von Mises) annotated in white; detection speed sets the transient rung.",
            fontsize=7.4, color=MUTED, transform=ax.get_xaxis_transform())
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-029_fig1_loadladder.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-029_fig1_loadladder.svg"))
    plt.close(fig)


def fig2_hierarchy():
    rows = load("KFE-029_hierarchy.csv")
    # smallest first for the log hierarchy
    data = [(r["load"], float(r["value"])) for r in rows]
    data.sort(key=lambda t: t[1])
    labels = [d[0] for d in data]
    vals = [d[1] for d in data]
    # colour: seismic grey, disruption components steel/gold, vertical envelope plasma, full VDE navy
    cmap = {
        "design-basis seismic base shear": ALLOW,
        "disruption eddy force": STEEL,
        "disruption sideways force": GOLD,
        "disruption halo vertical envelope": PLASMA,
        "full vessel-and-support VDE/halo": NAVY,
    }
    cols = [cmap.get(l, STEEL) for l in labels]

    fig, ax = plt.subplots(figsize=(7.4, 3.9))
    ypos = list(range(len(vals)))
    ax.barh(ypos, vals, height=0.6, color=cols, zorder=3)
    ax.set_xscale("log")
    ax.set_xlim(0.1, 80)
    ax.set_yticks(ypos)
    ax.set_yticklabels(labels, fontsize=8.6)
    for y, v in zip(ypos, vals):
        ax.text(v * 1.15, y, f"{v:g} MN", va="center", fontsize=9, color=INK)
    # 115x bracket between seismic (0.20) and the halo vertical envelope (23)
    yb = ypos[labels.index("disruption halo vertical envelope")]
    ax.annotate("", xy=(23, yb + 0.42), xytext=(0.20, yb + 0.42),
                arrowprops=dict(arrowstyle="<->", color="#9b2f6e", lw=1.2))
    ax.text(2.1, yb + 0.6, "~115x", color="#9b2f6e", fontsize=10, fontweight="bold", ha="center")
    ax.set_xlabel("faulted mechanical load on the support  (MN, log scale)",
                  fontsize=9.5, color=MUTED)
    ax.set_title("Governing-load hierarchy on the support (logarithmic axis)",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-029_fig2_hierarchy.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-029_fig2_hierarchy.svg"))
    plt.close(fig)


def fig3_fracture():
    rows = load("KFE-029_fracture.csv")
    curve = [(float(r["stress_MPa"]), float(r["a_c_mm"])) for r in rows
             if r["quantity"] == "critical_flaw" and r["stress_MPa"]]
    curve.sort()
    xs = [c[0] for c in curve]
    ys = [c[1] for c in curve]
    insp = [float(r["a_c_mm"]) for r in rows if r["quantity"] == "inspection_threshold"][0]

    fig, ax = plt.subplots(figsize=(7.2, 3.9))
    ax.plot(xs, ys, "-", color=STEEL, lw=2.6, zorder=3,
            label=r"critical flaw $a_c \propto \sigma^{-2}$")
    # anchor markers
    ax.plot([151], [333], "o", ms=10, color=PLASMA, zorder=5)
    ax.text(151, 333 * 1.18, "333 mm at\n151 MPa operating", color="#9b2f6e",
            fontsize=8.8, ha="center", fontweight="bold")
    ax.plot([800], [12], "s", ms=9, color=GOLD, zorder=5)
    ax.text(800, 12 * 1.5, "12 mm at\n800 MPa allowable", color=GOLD, fontsize=8.6, ha="right")
    ax.axhline(insp, color="#9aa6b6", lw=1.4, ls="--", zorder=2)
    ax.text(105, insp * 1.12, "2 mm inspection threshold", color="#6b7686", fontsize=8.8)
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlim(95, 900)
    ax.set_ylim(1, 1100)
    ax.set_xlabel(r"remote stress  $\sigma$  (MPa, log scale)", fontsize=9.5, color=MUTED)
    ax.set_ylabel("critical flaw size  $a_c$  (mm, log scale)", fontsize=9.5, color=MUTED)
    ax.set_title("Leak-before-break of the 316LN jacket at 4 K",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.legend(loc="upper right", fontsize=8.5, frameon=False)
    ax.text(95, -0.26, "K_IC 170 MPa.m^0.5; both critical flaws far exceed the 2 mm inspection threshold (QS-16).",
            fontsize=7.4, color=MUTED, transform=ax.get_xaxis_transform())
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-029_fig3_fracture.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-029_fig3_fracture.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_loadladder()
    fig2_hierarchy()
    fig3_fracture()
    print("KFE-029 figures regenerated into ../figures/ (png + svg).")
