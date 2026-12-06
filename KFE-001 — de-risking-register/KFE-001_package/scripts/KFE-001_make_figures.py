#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-001, figure & data regeneration (Dec 2026 Edition, v2).

Reproduces the register's two quantitative figures from the public-safe data
in ../data/, with no network access and no proprietary inputs:

  Figure 1  The confinement quartet  <- data/KFE-001_confinement_quartet.csv
  Figure 2  The public roster census <- data/KFE-001_gates.csv

Run:  python3 KFE-001_make_figures.py
Outputs (written to ../figures/): PNG + SVG for each figure.

All numbers are frozen public-canon anchors; this script neither re-derives
physics nor changes any value. Pure matplotlib + stdlib.
"""
import csv, os
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.normpath(os.path.join(HERE, "..", "data"))
FIGS = os.path.normpath(os.path.join(HERE, "..", "figures"))
NAVY, GOLD, PLASMA, GREEN, BLUE, SLATE, GREY = (
    "#12233f", "#b8882e", "#F24FAA", "#2f7a44", "#2f5c9e", "#6b6f78", "#9aa3ad")
VCOLOR = {"reproduced": GREEN, "estimated": GOLD, "revised": BLUE, "derived": BLUE,
          "delivered": SLATE, "negative": PLASMA, "positive": GREEN, "logged": GREY}


def read_quartet():
    with open(os.path.join(DATA, "KFE-001_confinement_quartet.csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def read_gates():
    with open(os.path.join(DATA, "KFE-001_gates.csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main():
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        from matplotlib.patches import Rectangle
    except ImportError:
        raise SystemExit("matplotlib is required: pip install matplotlib")

    os.makedirs(FIGS, exist_ok=True)

    # ---- Figure 1: confinement quartet (range bars) ----
    q = read_quartet()
    labels = [r["scale_label"] for r in q]
    lo = [float(r["suppression_low"]) for r in q]
    hi = [float(r["suppression_high"]) for r in q]
    fig, ax = plt.subplots(figsize=(7.4, 2.9))
    y = range(len(q))
    ax.barh(list(y), [1] * len(q), left=0, color="#e9e6df", height=0.5, zorder=1)
    for i, (a, b) in enumerate(zip(lo, hi)):
        ax.barh(i, b - a, left=a, color=PLASMA, height=0.5, zorder=2)
        ax.text(b + 1.5, i, f"{int(a)}–{int(b)}%", va="center",
                fontsize=9, color=NAVY, fontweight="bold")
    ax.set_yticks(list(y)); ax.set_yticklabels(labels, fontsize=9)
    ax.set_xlim(0, 100); ax.set_xlabel("% reduction vs positive-triangularity twin", fontsize=9)
    ax.set_title("The confinement quartet, negative triangularity suppresses turbulence",
                 fontsize=10, color=NAVY, loc="left")
    ax.invert_yaxis(); ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(os.path.join(FIGS, "KFE-001_fig1_confinement_quartet.png"), dpi=200)
    fig.savefig(os.path.join(FIGS, "KFE-001_fig1_confinement_quartet.svg"))
    plt.close(fig)

    # ---- Figure 2: verdict + machine census ----
    gates = read_gates()
    from collections import Counter
    vc = Counter(g["verdict"] for g in gates)
    mc = Counter(g["machine"] for g in gates)
    order_v = ["reproduced", "estimated", "revised", "derived", "logged",
               "delivered", "negative", "positive"]
    order_m = ["breeder", "burner", "shared"]
    fig, axes = plt.subplots(2, 1, figsize=(7.4, 2.4))
    for ax, data, order, cmap, title in (
        (axes[0], vc, order_v, VCOLOR, "By verdict"),
        (axes[1], mc, order_m, {"breeder": NAVY, "burner": GOLD, "shared": SLATE}, "By machine")):
        total = sum(data.values()); left = 0
        for k in order:
            n = data.get(k, 0)
            if not n:
                continue
            ax.barh(0, n, left=left, color=cmap.get(k, GREY), height=0.6)
            if n / total > 0.06:
                ax.text(left + n / 2, 0, f"{round(n/total*100)}%", ha="center", va="center",
                        color="white", fontsize=8, fontweight="bold")
            left += n
        ax.set_xlim(0, total); ax.set_yticks([]); ax.set_title(title, fontsize=9, loc="left", color=NAVY)
        ax.spines[["top", "right", "left", "bottom"]].set_visible(False); ax.set_xticks([])
    fig.suptitle("The public gate roster", fontsize=10, color=NAVY, x=0.02, ha="left")
    fig.tight_layout()
    fig.savefig(os.path.join(FIGS, "KFE-001_fig2_roster_census.png"), dpi=200)
    fig.savefig(os.path.join(FIGS, "KFE-001_fig2_roster_census.svg"))
    plt.close(fig)
    print("Wrote figures to", FIGS)


if __name__ == "__main__":
    main()
