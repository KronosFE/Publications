#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-111 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-111_fig1_availability.{png,svg}  from  KFE-111_availability.csv
  Figure 2  KFE-111_fig2_swap_path.{png,svg}     from  KFE-111_swap_path.csv
  Figure 3  KFE-111_fig3_fleet.{png,svg}         from  KFE-111_fleet.csv

Brand palette only: Kronos navy, gold, plasma-pink accent. No gradients / glows / teal.
Only dependency: matplotlib.

Run:  python3 KFE-111_make_figures.py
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
PINK_INK = "#9b2f6e"
INK = "#1b2431"
MUTED = "#5a6472"
GREY = "#9aa6b6"
WASH = "#f1ecf6"


def load(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _reduce_svg_precision(path):
    """Round SVG coordinates of magnitude >= 1 to whole user units, lowering the
    backend's auto-generated decimal precision. Values below 1 (opacities, thin
    stroke widths) are left as written. This only affects sub-pixel rendering
    precision, not the plotted data; it keeps coordinate tails from carrying long
    spurious decimal substrings and keeps the file compact."""
    import re

    def rnd(m):
        x = float(m.group(0))
        return str(int(round(x))) if abs(x) >= 1 else m.group(0)

    txt = re.sub(r"-?\d+\.\d+", rnd, open(path, encoding="utf-8").read())
    open(path, "w", encoding="utf-8").write(txt)


def _save(fig, stem):
    fig.savefig(os.path.join(FIG, stem + ".png"), dpi=200, bbox_inches="tight")
    svg = os.path.join(FIG, stem + ".svg")
    fig.savefig(svg, bbox_inches="tight")
    plt.close(fig)
    _reduce_svg_precision(svg)


def fig1_availability():
    rows = load("KFE-111_availability.csv")
    cx = [float(r["L_fpy"]) for r in rows if r["kind"] == "curve"]
    cy = [float(r["A0"]) for r in rows if r["kind"] == "curve"]
    marks = [r for r in rows if r["kind"] == "marker"]
    # include the marker points on the plotted curve so the line is continuous
    allpts = sorted(((float(r["L_fpy"]), float(r["A0"])) for r in rows), key=lambda t: t[0])
    lx = [p[0] for p in allpts]
    ly = [p[1] for p in allpts]

    fig, ax = plt.subplots(figsize=(7.8, 4.3))
    # no-swap ceiling
    ax.axhline(0.69, color=GREY, lw=1.4, ls=":", zorder=2)
    ax.text(1.5, 0.693, "no-swap ceiling c" + r"$_0$" + " = 0.69", color=MUTED,
            fontsize=8.4, ha="right", va="bottom")
    # frozen bands (design 0.582-0.590, mid 0.638-0.648)
    ax.axhspan(0.582, 0.590, color=PLASMA, alpha=0.10, zorder=1)
    ax.axhspan(0.638, 0.648, color=GOLD, alpha=0.12, zorder=1)
    ax.plot(lx, ly, "-", color=STEEL, lw=2.8, zorder=3,
            label=r"$A_0 = c_0 L / (L + c_0 T_o)$")
    styles = [(PLASMA, PINK_INK), (GOLD, "#8a5a12")]
    for (col, tc), m in zip(styles, marks):
        x = float(m["L_fpy"]); y = float(m["A0"])
        ax.plot(x, y, "o", color=col, ms=10, zorder=5)
        dy = -26 if "design" in m["label"] else 14
        ax.annotate(m["label"] + "\n" + ("0.578" if "design" in m["label"] else "0.634"),
                    xy=(x, y), textcoords="offset points", xytext=(12, dy),
                    color=tc, fontsize=8.4, fontweight="bold")
    ax.annotate("", xy=(0.46, 0.624), xytext=(0.21, 0.568),
                arrowprops=dict(arrowstyle="->", color=PINK_INK, lw=1.4, alpha=0.9))
    ax.text(0.305, 0.556, "mid-current lever\n+5.6 points", color=PINK_INK,
            fontsize=8.2, ha="center", va="top", fontweight="bold")
    ax.set_xlim(0.0, 1.55)
    ax.set_ylim(0.36, 0.71)
    ax.set_xlabel("cartridge neutron life  L  (full-power-years)", fontsize=9.5, color=MUTED)
    ax.set_ylabel("swap-degraded availability  " + r"$A_0$", fontsize=9.5, color=MUTED)
    ax.set_title("Availability versus cartridge life, and the mid-current lever",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.legend(loc="lower right", fontsize=8.6, frameon=False)
    ax.text(0.0, -0.20, "Closed-form renewal-reward availability; the +5.6-point gain is the concave move driven by the doubling of cartridge life from 0.21 to 0.46 fpy (BR-SX-18, BR-SX-16).",
            fontsize=7.0, color=MUTED, transform=ax.get_xaxis_transform())
    fig.subplots_adjust(left=0.115, right=0.975, bottom=0.175, top=0.9)
    _save(fig, "KFE-111_fig1_availability")


def fig2_swap_path():
    rows = load("KFE-111_swap_path.csv")
    ids = [r["id"] for r in rows]
    durs = [float(r["duration_d"]) for r in rows]
    roles = [r["role"] for r in rows]
    starts = [float(r["cumulative_d"]) - d for r, d in zip(rows, durs)]

    fig, ax = plt.subplots(figsize=(8.6, 4.2))
    y = 0
    for i, (a_id, s, d, role) in enumerate(zip(ids, starts, durs, roles)):
        col = GOLD if role == "thermal" else STEEL
        ax.barh(0, d, left=s, height=0.5, color=col,
                edgecolor="#ffffff", linewidth=1.2, zorder=3)
        ax.text(s + d / 2.0, 0, a_id, ha="center", va="center",
                color="#ffffff", fontsize=8.0, fontweight="bold", zorder=4)
    ax.text(5.0, 0.42, "A2 warm 4.0 d", ha="center", color="#8a5a12", fontsize=8.0, fontweight="bold")
    ax.text(16.75, 0.42, "A8 re-cool 4.5 d", ha="center", color="#8a5a12", fontsize=8.0, fontweight="bold")
    ax.annotate("thermal cycle 8.5 d = 40% of the outage", xy=(14.0, -0.34),
                ha="center", color=PINK_INK, fontsize=8.6, fontweight="bold")
    ax.set_xlim(0, 21.5)
    ax.set_ylim(-0.7, 0.7)
    ax.set_yticks([])
    ax.set_xlabel("cumulative outage time (days); total makespan T_o = 21.5 d", fontsize=9.5, color=MUTED)
    ax.set_title("The 21.5-day cartridge-swap critical path",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    # legend proxies
    from matplotlib.patches import Patch
    ax.legend(handles=[Patch(color=STEEL, label="serial activity"),
                       Patch(color=GOLD, label="thermal (cold-mass) activity")],
              loc="upper right", fontsize=8.6, frameon=False)
    ax.text(0.0, -0.26, "Activity-on-node PERT critical path; the cold-mass thermal cycle is the dominant and most reducible term (BR-SX-18).",
            fontsize=7.0, color=MUTED, transform=ax.get_xaxis_transform())
    fig.subplots_adjust(left=0.03, right=0.985, bottom=0.2, top=0.88)
    _save(fig, "KFE-111_fig2_swap_path")


def fig3_fleet():
    rows = load("KFE-111_fleet.csv")
    K = [int(r["K"]) for r in rows]
    pd = [float(r["p_design_independent"]) for r in rows]
    pm = [float(r["p_mid_independent"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.8, 4.3))
    w = 0.38
    xd = [k - w / 2 for k in K]
    xm = [k + w / 2 for k in K]
    ax.bar(xd, pd, width=w, color=STEEL, zorder=3, label="design point (independent phasing)")
    ax.bar(xm, pm, width=w, color=GOLD, zorder=3, label="mid-current point (independent phasing)")
    # shade the coincident-outage tail eliminated by staggering (K >= 2)
    ax.axvspan(1.5, 4.5, color=PLASMA, alpha=0.09, zorder=1)
    ax.text(3.0, 0.52, "eliminated by\ndeterministic staggering\n(three-of-four floor)",
            color=PINK_INK, fontsize=8.0, ha="center", va="center", fontweight="bold")
    ax.text(0.0, 0.72, "P(all 4 up): 0.49 design, 0.71 mid", color=MUTED, fontsize=8.2, ha="left")
    ax.set_xlim(-0.6, 4.6)
    ax.set_ylim(0, 0.80)
    ax.set_xticks(K)
    ax.set_xlabel("units simultaneously in swap, K  (four-unit fleet)", fontsize=9.5, color=MUTED)
    ax.set_ylabel("probability", fontsize=9.5, color=MUTED)
    ax.set_title("Fleet coincidence: independent phasing versus staggered floor",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.legend(loc="upper right", fontsize=8.4, frameon=False)
    ax.text(0.0, -0.20, "Independent phasing is the pessimal case; deterministic staggering bounds the offline count at one and guarantees three of four units online (BR-SX-18).",
            fontsize=7.0, color=MUTED, transform=ax.get_xaxis_transform())
    fig.subplots_adjust(left=0.10, right=0.975, bottom=0.175, top=0.9)
    _save(fig, "KFE-111_fig3_fleet")


if __name__ == "__main__":
    fig1_availability()
    fig2_swap_path()
    fig3_fleet()
    print("KFE-111 figures regenerated into ../figures/ (png + svg).")
