#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-010 (medical-isotope mission), figure generator (Dec 2026 Edition, v2).

Regenerates the four package figures from the public data in ../data/, with no
network access and no proprietary inputs:

  Figure 1  molybdenum-99 build-up to saturation      (../data/KFE-010_mo99_buildup.csv)
  Figure 2  flux-scaling of the saturation activity   (../data/KFE-010_flux_scaling.csv)
  Figure 3  materials-qualification capability         (../data/KFE-010_materials_capability.csv)
  Figure 4  source-strength / centrepost-life trade    (../data/KFE-010_source_trade.csv)

Brand palette only (navy + gold, plasma-pink accent); no gradients, glows, or teal.

Run:  python3 KFE-010_make_figures.py      ->  ../figures/KFE-010_fig*.{png,svg}
Requires: matplotlib (the CSV reads with the standard library).
"""
import csv, math, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.normpath(os.path.join(HERE, "..", "data"))
FIGS = os.path.normpath(os.path.join(HERE, "..", "figures"))

NAVY = "#12233f"
BLUE = "#1e3a6a"
GOLD = "#b8882e"
PLASMA = "#F24FAA"
GREEN = "#2e7d52"
INK = "#101724"
MUTED = "#5a6472"
LINE = "#d9dce2"

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "text.color": INK, "axes.edgecolor": MUTED, "axes.labelcolor": INK,
    "xtick.color": MUTED, "ytick.color": MUTED, "figure.facecolor": "white",
    "axes.facecolor": "white", "savefig.facecolor": "white",
})


def rows(name):
    return list(csv.DictReader(open(os.path.join(DATA, name), encoding="utf-8")))


def save(fig, stem):
    for ext in ("png", "svg"):
        fig.savefig(os.path.join(FIGS, f"{stem}.{ext}"), dpi=150, bbox_inches="tight")
    plt.close(fig)


def fig1_buildup():
    r = [x for x in rows("KFE-010_mo99_buildup.csv") if float(x["t_days"]) <= 21]
    t = [float(x["t_days"]) for x in r]
    a = [float(x["activity_Ci"]) for x in r]
    fig, ax = plt.subplots(figsize=(7.2, 3.1))
    ax.plot(t, a, color=BLUE, lw=2.6, zorder=3)
    ax.axhline(2041, color=GOLD, lw=1.4, ls=(0, (4, 3)))
    ax.text(21, 2060, "saturation ≈ 2,041 Ci", color=GOLD, ha="right", va="bottom", fontsize=9)
    ax.scatter([14], [1981], color=GREEN, s=48, zorder=4)
    ax.annotate("14 d · 1,981 Ci\n97.1% of saturation", (14, 1981),
                xytext=(9.3, 1150), color=INK, fontsize=9,
                arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.8))
    ax.axvline(14, color=LINE, lw=1, ls=(0, (3, 3)))
    ax.set_xlim(0, 21); ax.set_ylim(0, 2200)
    ax.set_xlabel("Irradiation time (days)")
    ax.set_ylabel("$^{99}$Mo activity (Ci / 100 g natural Mo)")
    ax.set_title("Molybdenum-99 build-up under the frozen first-wall flux", fontsize=11, color=NAVY, loc="left")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    save(fig, "KFE-010_fig1_mo99_buildup")


def fig2_flux():
    r = rows("KFE-010_flux_scaling.csv")
    fig, ax = plt.subplots(figsize=(7.2, 2.5))
    y = [1, 0]
    for i, row in enumerate(r):
        lo, hi = float(row["flux_low"]), float(row["flux_high"])
        color = NAVY if "Breeder" in row["source"] else LINE
        if hi > lo:
            ax.barh(y[i], math.log10(hi) - math.log10(lo), left=math.log10(lo),
                    height=0.42, color=color, zorder=3)
            ax.text((math.log10(lo) + math.log10(hi)) / 2, y[i], "", va="center")
        else:
            ax.barh(y[i], math.log10(hi) - 12, left=12, height=0.42, color=color, zorder=3)
            ax.text(math.log10(hi) - 0.1, y[i], "7.0e14", va="center", ha="right",
                    color="white", fontsize=9, fontweight="bold")
    ax.set_yticks(y); ax.set_yticklabels([r[0]["source"], r[1]["source"]])
    ax.set_xlim(12, 15.2)
    ax.set_xticks([12, 13, 14, 15])
    ax.set_xticklabels([r"$\mathdefault{10^{12}}$", r"$\mathdefault{10^{13}}$",
                        r"$\mathdefault{10^{14}}$", r"$\mathdefault{10^{15}}$"])
    ax.set_xlabel("First-wall fast flux (n cm$^{-2}$ s$^{-1}$, log scale)")
    ax.set_title("The flux advantage: A$_{sat}$ is linear in flux", fontsize=11, color=NAVY, loc="left")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    save(fig, "KFE-010_fig2_flux_scaling")


def fig3_capability():
    r = rows("KFE-010_materials_capability.csv")
    labels = ["Full-rate capability\nvs reference facility",
              "≥10 dpa/fpy volume\nvs IFMIF",
              "≥10 dpa/fpy volume\nvs IFMIF-DONES"]
    vals = [float(x["ratio"]) for x in r]
    colors = [BLUE, BLUE, GOLD]
    fig, ax = plt.subplots(figsize=(7.2, 2.7))
    y = range(len(vals))[::-1]
    for yi, v, c in zip(y, vals, colors):
        ax.barh(yi, math.log10(v), height=0.5, color=c, zorder=3)
        ax.text(math.log10(v) + 0.03, yi, f"{int(v)}×", va="center", fontsize=10, fontweight="bold", color=INK)
    ax.set_yticks(list(y)); ax.set_yticklabels(labels, fontsize=9)
    ax.set_xlim(0, 3.1)
    ax.set_xticks([0, 1, 2, 3])
    ax.set_xticklabels(["1×", "10×", "100×", "1000×"])
    ax.set_xlabel("Capability ratio vs reference facility (log scale)")
    ax.set_title("Materials-qualification capability (true 14 MeV spectrum)", fontsize=11, color=NAVY, loc="left")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    save(fig, "KFE-010_fig3_materials_capability")


def fig4_trade():
    r = rows("KFE-010_source_trade.csv")
    sn = [float(x["S_n"]) / 1e19 for x in r]
    wl = [float(x["wall_load"]) for x in r]
    fig, ax = plt.subplots(figsize=(7.2, 3.0))
    ax.plot(sn, wl, color=BLUE, lw=2.6, zorder=2)
    ax.axhspan(0, 3.6, xmin=(5.39 / 6.0), xmax=1.0, color=PLASMA, alpha=0.08, zorder=0)
    ax.axhline(1.0, color=LINE, lw=1, ls=(0, (3, 3)))
    ax.text(0.1, 1.08, "≥10 dpa fpy$^{-1}$ qualification floor", color=MUTED, fontsize=9)
    ax.axvline(5.39, color=PLASMA, lw=1.4, ls=(0, (4, 3)))
    ax.scatter([3.01], [1.885], color=GREEN, s=48, zorder=4)
    ax.annotate("design point\n1.885 MW m$^{-2}$ · inside band", (3.01, 1.885),
                xytext=(0.2, 2.6), color=INK, fontsize=9,
                arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.8))
    ax.scatter([5.39], [3.374], color=PLASMA, s=48, zorder=4)
    ax.annotate("1.79× peak\nleaves the duty band", (5.39, 3.374),
                xytext=(3.7, 3.35), color=INK, fontsize=9,
                arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.8))
    ax.set_xlim(0, 6.0); ax.set_ylim(0, 3.7)
    ax.set_xlabel("Source strength S$_n$ ($\\times10^{19}$ n s$^{-1}$)")
    ax.set_ylabel("Neutron wall load (MW m$^{-2}$)")
    ax.set_title("The source-strength / centrepost-life trade", fontsize=11, color=NAVY, loc="left")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    save(fig, "KFE-010_fig4_source_trade")


def main():
    os.makedirs(FIGS, exist_ok=True)
    fig1_buildup()
    fig2_flux()
    fig3_capability()
    fig4_trade()
    print("KFE-010: regenerated 4 figures -> ../figures/KFE-010_fig*.{png,svg}")


if __name__ == "__main__":
    main()
