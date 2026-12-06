#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-036 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-036_fig1_activity.{png,svg}      from  KFE-036_activity.csv
  Figure 2  KFE-036_fig2_waste_index.{png,svg}   from  KFE-036_waste_index.csv
  Figure 3  KFE-036_fig3_clearance.{png,svg}     from  KFE-036_clearance.csv

Brand palette only: Kronos navy, gold, plasma-pink accent. No gradients / glows / teal.
Only dependency: matplotlib.

Run:  python3 KFE-036_make_figures.py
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
GREY = "#9aa6b6"


def load(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def fig1_activity():
    rows = load("KFE-036_activity.csv")
    # cooling-time grid in seconds for a log x axis
    t = {"shutdown": 1.0, "1d": 86400.0, "1yr": 3.156e7, "100yr": 3.156e9}
    xs = [t["shutdown"], t["1d"], t["1yr"], t["100yr"]]

    def series(stream):
        r = [x for x in rows if x["stream"] == stream and x["quantity"] == "activity"][0]
        ys, xx = [], []
        for key, xv in zip(("shutdown", "1d", "1yr", "100yr"), xs):
            v = r.get(key, "").strip()
            if v:
                ys.append(float(v)); xx.append(xv)
        return xx, ys

    fig, ax = plt.subplots(figsize=(7.4, 4.0))
    x1, y1 = series("FW_2fpy")
    x2, y2 = series("breeder_ex_tritium")
    ax.plot(x1, y1, "-o", color=STEEL, lw=2.6, ms=6, zorder=4, label="first wall (2 fpy)")
    ax.plot(x2, y2, "-o", color=GOLD, lw=2.4, ms=5, zorder=3, label="breeder zone, ex-tritium")
    ax.annotate("3.13 x 10$^{14}$", (x1[0], y1[0]), textcoords="offset points",
                xytext=(6, 8), color=STEEL, fontsize=9, fontweight="bold")
    ax.annotate("4.97 x 10$^{7}$", (x1[-1], y1[-1]), textcoords="offset points",
                xytext=(-10, 8), color=STEEL, fontsize=9, fontweight="bold", ha="right")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlim(0.5, 6e9)
    ax.set_ylim(1e6, 1e15)
    ax.set_xticks([t["shutdown"], t["1d"], t["1yr"], t["100yr"]])
    ax.set_xticklabels(["shutdown", "1 d", "1 yr", "100 yr"])
    ax.set_ylabel("specific activity  (Bq kg$^{-1}$, log scale)", fontsize=9.5, color=MUTED)
    ax.set_title("Specific-activity decay after shutdown (2 fpy exposure)",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.legend(loc="upper right", fontsize=8.6, frameon=False)
    ax.text(0.5, -0.22, "The structural inventory decays about seven decades to clearance scale by one hundred years (gates BR-L1-A10, BR-L2-A23).",
            fontsize=7.4, color=MUTED, transform=ax.get_xaxis_transform())
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-036_fig1_activity.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-036_fig1_activity.svg"))
    plt.close(fig)


def fig2_waste_index():
    rows = load("KFE-036_waste_index.csv")
    order = ["Be multiplier", "blanket EUROFER", "first wall (EUROFER)", "ceramic breeder"]
    cmap = {
        "Be multiplier": GREY,
        "blanket EUROFER": "#2f558f",
        "first wall (EUROFER)": STEEL,
        "ceramic breeder": GOLD,
    }
    data = {r["component"]: float(r["class_c_index"]) for r in rows}
    labels = [l for l in order if l in data]
    vals = [data[l] for l in labels]
    cols = [cmap[l] for l in labels]

    fig, ax = plt.subplots(figsize=(7.4, 3.9))
    ypos = list(range(len(vals)))
    ax.barh(ypos, vals, height=0.6, color=cols, zorder=3)
    ax.set_xscale("log")
    ax.set_xlim(1e-4, 2.0)
    ax.axvline(1.0, color=PLASMA, lw=1.8, ls="--", zorder=4)
    ax.text(0.82, 0.30, "greater-than-Class-C\nboundary = 1", color="#9b2f6e",
            fontsize=8.6, ha="right", va="center", fontweight="bold")
    ax.set_yticks(ypos)
    ax.set_yticklabels(labels, fontsize=8.8)
    for y, v in zip(ypos, vals):
        ax.text(v * 1.3, y, f"{v:.2g}", va="center", fontsize=9, color=INK)
    # two-order margin bracket in the empty right region (clear of the title and bars)
    ymid = 1.5
    ax.annotate("", xy=(1.0, ymid), xytext=(9.4e-3, ymid),
                arrowprops=dict(arrowstyle="<->", color="#9b2f6e", lw=1.1))
    ax.text(9.5e-2, ymid + 0.22, "~2 orders of margin", color="#9b2f6e",
            fontsize=9, fontweight="bold", ha="center")
    ax.set_xlabel("Class-C sum-of-fractions index  (log scale)", fontsize=9.5, color=MUTED)
    ax.set_title("NRC 10 CFR 61 Class-C waste index by component",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-036_fig2_waste_index.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-036_fig2_waste_index.svg"))
    plt.close(fig)


def fig3_clearance():
    rows = load("KFE-036_clearance.csv")
    # map waste classes to a descending numeric level: ILW=3, LLW=2, clearable=1
    level = {"intermediate-level (ILW)": 3, "intermediate-level": 3,
             "low-level (LLW)": 2, "clearable": 1}
    times = [1, 10, 100]
    hea = [level[r["kronos_hea_class"]] for r in rows]
    dirty = [level[r["dirty_reference_class"]] for r in rows]

    fig, ax = plt.subplots(figsize=(7.3, 3.9))
    ax.step(times, hea, where="post", color=STEEL, lw=2.8, zorder=4, label="Kronos HEA  (f$_{LL}$ = 0)")
    ax.plot(times, hea, "o", color=STEEL, ms=7, zorder=5)
    ax.step(times, dirty, where="post", color=GREY, lw=2.2, ls="--", zorder=3,
            label=r"conventional alloy  (f$_{LL}\to$1)")
    ax.plot(100, 1, "o", color=PLASMA, ms=9, zorder=6)
    ax.annotate("clearable", (100, 1), textcoords="offset points", xytext=(-6, 10),
                color="#9b2f6e", fontsize=9.2, fontweight="bold", ha="right")
    ax.set_xscale("log")
    ax.set_xlim(0.8, 160)
    ax.set_ylim(0.5, 3.6)
    ax.set_xticks(times)
    ax.set_xticklabels(["1 yr", "10 yr", "100 yr"])
    ax.set_yticks([1, 2, 3])
    ax.set_yticklabels(["clearable", "low-level", "intermediate"])
    ax.set_xlabel("cooling time  (log scale)", fontsize=9.5, color=MUTED)
    ax.set_title("Waste-class descent of the low-activation structure",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.legend(loc="upper right", fontsize=8.6, frameon=False)
    ax.text(0.8, -0.22, "The qualified alloy clears within a century; the conventional reference stays intermediate-level (gate ENV-A2).",
            fontsize=7.4, color=MUTED, transform=ax.get_xaxis_transform())
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-036_fig3_clearance.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-036_fig3_clearance.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_activity()
    fig2_waste_index()
    fig3_clearance()
    print("KFE-036 figures regenerated into ../figures/ (png + svg).")
