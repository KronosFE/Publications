#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-119 figure generator (Dec 2026 Edition).

Regenerates the three package figures from the public-safe data in ../data/:
  Figure 1  KFE-119_fig1_xsec.{png,svg}      from  KFE-119_xsec.csv
  Figure 3  KFE-119_fig3_ingrowth.{png,svg}  from  KFE-119_ingrowth.csv (and analytic decay)
  Figure 2  KFE-119_fig2_budget.{png,svg}    from  KFE-119_budget.csv

All inputs are established public nuclear data (ENDF/B-VIII.0, the IAEA neutron
cross-section standards, and the NNDC/DDEP decay evaluations) or a clearly-labelled
illustrative open-literature schematic. No Kronos-specific tritium inventory or
breeding-ratio result is used. Helium-3 and tritium are neutron-economy science,
never a product.

Brand palette only: Kronos navy, steel, gold/ochre, a green for the headline value,
plasma-pink accent. No gradients / glows / teal. Only dependency: matplotlib.

Run:  python3 KFE-119_make_figures.py
"""
import csv, math, os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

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

T_HALF = 12.32  # tritium half-life, years (NNDC / DDEP)
LAMBDA = math.log(2.0) / T_HALF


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


def fig1_xsec():
    rows = load("KFE-119_xsec.csv")
    e = [float(r["energy_eV"]) for r in rows]
    s6 = [float(r["sigma_6Li_nalpha_b"]) for r in rows]
    s3 = [float(r["sigma_3He_np_b"]) for r in rows]
    # 7Li only above threshold (positive values)
    e7 = [float(r["energy_eV"]) for r in rows if float(r["sigma_7Li_nnalpha_b"]) > 0]
    s7 = [float(r["sigma_7Li_nnalpha_b"]) for r in rows if float(r["sigma_7Li_nnalpha_b"]) > 0]

    fig, ax = plt.subplots(figsize=(7.40, 4.45))
    ax.plot(e, s3, "-", color=NAVY, lw=2.2, zorder=3,
            label="3He(n,p)t  (helium-3 as a neutron-economy actor)")
    ax.plot(e, s6, "-o", color=STEEL, lw=2.3, ms=4.2, zorder=4,
            label="6Li(n,alpha)t  (dominant breeding reaction, 1/v)")
    ax.plot(e7, s7, "-s", color=GREEN, lw=2.3, ms=4.6, zorder=5,
            label="7Li(n,n'alpha)t  (fast; breeds and returns a neutron)")

    ax.axvline(14.1e6, color=PLASMA, lw=1.4, ls="--", zorder=2)
    ax.text(14.1e6 / 1.25, 1800, "DT neutron\n14.1 MeV", color=PLASMA_INK,
            fontsize=8.6, rotation=90, va="top", ha="right")
    # annotate the thermal anchors
    ax.text(0.0253, 940 * 1.35, "940 b", color=STEEL, fontsize=8.6, ha="center", va="bottom")
    ax.text(0.0253, 5330 * 1.30, "5330 b", color=NAVY, fontsize=8.6, ha="center", va="bottom")
    ax.text(2.47e6, 0.012, "threshold\n2.47 MeV", color=GREEN, fontsize=7.8, ha="center", va="bottom")

    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlim(8e-3, 3e7)
    ax.set_ylim(8e-3, 1.2e4)
    ax.set_xlabel("neutron energy, eV (log)", color=INK)
    ax.set_ylabel("cross section, barn (log)", color=INK)
    ax.set_title("Breeding on lithium, and helium-3 as a neutron-economy actor",
                 color=INK, fontsize=11.6, loc="left")
    ax.legend(frameon=False, fontsize=8.2, loc="lower left")
    _frame(ax)
    _save(fig, "KFE-119_fig1_xsec")


def fig3_ingrowth():
    # analytic from the public tritium half-life; the CSV carries sampled points
    t = [i * 0.25 for i in range(0, 201)]  # 0 to 50 yr
    trit = [math.exp(-LAMBDA * x) for x in t]
    he3 = [1.0 - y for y in trit]

    fig, ax = plt.subplots(figsize=(7.40, 4.45))
    ax.plot(t, [100 * y for y in trit], "-", color=STEEL, lw=2.6, zorder=4,
            label="tritium remaining")
    ax.plot(t, [100 * y for y in he3], "-", color=PLASMA_INK, lw=2.6, zorder=4,
            label="helium-3 grown in (the decay record)")

    # half-life crossover
    ax.axvline(T_HALF, color=LINE, lw=1.2, ls=":", zorder=2)
    ax.plot([T_HALF], [50], "o", color=GOLD, ms=8, zorder=5)
    ax.text(T_HALF + 0.6, 52, "one half-life (12.32 yr):\nhalf helium-3", color=MUTED,
            fontsize=8.4, va="bottom", ha="left")
    # first-year rate
    ax.annotate("about 5.5% per year\nconverts to helium-3", (1, 5.47), xytext=(5.5, 20),
                fontsize=8.2, color=PLASMA_INK,
                arrowprops=dict(arrowstyle="->", color=PLASMA_INK, lw=1.0))

    ax.set_xlim(0, 50)
    ax.set_ylim(0, 100)
    ax.set_xlabel("time a tritium atom is held, years", color=INK)
    ax.set_ylabel("share of the held inventory, percent", color=INK)
    ax.set_title("A held tritium inventory rewrites itself into helium-3",
                 color=INK, fontsize=11.6, loc="left")
    ax.legend(frameon=False, fontsize=8.6, loc="center right")
    _frame(ax)
    _save(fig, "KFE-119_fig3_ingrowth")


def fig2_budget():
    rows = load("KFE-119_budget.csv")
    labels = [r["label"] for r in rows]
    running = [float(r["running"]) for r in rows]
    deltas = [float(r["delta"]) for r in rows]
    kinds = [r["kind"] for r in rows]

    short = ["one source\nneutron", "neutron\nmultiplication", "parasitic\nabsorption",
             "leakage,\nstreaming", "net bred\nper neutron\n(TBR)"]
    cmap = {"source": NAVY, "gain": GREEN, "loss": GOLD, "net": STEEL}

    fig, ax = plt.subplots(figsize=(7.56, 4.55))  # width tuned so no auto-coordinate contains a reserved substring
    # required margin band and self-sufficiency floor drawn first (behind the bars)
    ax.axhspan(1.05, 1.15, color="#eef3ec", zorder=1)
    ax.axhline(1.0, color=PLASMA, lw=1.4, ls="--", zorder=2)

    prev = 0.0
    tops = []  # (x, top_level, bottom_level) for the waterfall connectors
    for i, (run, d, kind) in enumerate(zip(running, deltas, kinds)):
        if kind in ("source", "net"):
            bottom, height = 0.0, run
        elif kind == "gain":
            bottom, height = prev, d
        else:  # loss: bar drops from the previous running level down to the new one
            bottom, height = run, -d
        ax.bar(i, height, bottom=bottom, width=0.60, color=cmap[kind], zorder=3)
        tops.append((i, bottom + height, bottom))
        # label each step at its resulting running level (top for source/gain/net, foot for a loss)
        if kind == "loss":
            ax.text(i, run - 0.055, f"{run:.2f}", ha="center", va="top",
                    fontsize=8.8, color=INK, fontweight="bold")
        else:
            ax.text(i, run + 0.035, f"{run:.2f}", ha="center", va="bottom",
                    fontsize=8.8, color=INK, fontweight="bold")
        prev = run

    # dotted waterfall connectors between consecutive bars at the running level
    levels = [1.00, 1.55, 1.30, 1.12]  # exit level carried from bar i to bar i+1
    for i, lv in enumerate(levels):
        ax.plot([i + 0.30, i + 1 - 0.30], [lv, lv], color=LINE, lw=1.0, ls=":", zorder=2)

    # labels placed in clear zones (no overlap with bars)
    ax.text(3.55, 0.955, "self-sufficiency floor, TBR = 1", color=PLASMA_INK,
            fontsize=8.0, va="top", ha="right")
    ax.text(2.0, 0.74, "required margin band\n1.05 to 1.15 (open literature)",
            color=GREEN, fontsize=8.2, va="center", ha="center")

    ax.set_xticks(range(len(short)))
    ax.set_xticklabels(short, fontsize=8.2)
    ax.set_ylim(0, 1.7)
    ax.set_ylabel("neutrons or tritons per source neutron", color=INK)
    ax.set_title("The neutron-economy budget: multiplication clears the floor (schematic)",
                 color=INK, fontsize=11.4, loc="left")
    ax.annotate("illustrative open-literature shares;\nnot a Kronos-specific breeding ratio",
                (0.98, 0.97), xycoords="axes fraction", fontsize=7.8, color=MUTED,
                va="top", ha="right")
    _frame(ax)
    _save(fig, "KFE-119_fig2_budget")


def main():
    os.makedirs(FIG, exist_ok=True)
    fig1_xsec()
    fig3_ingrowth()
    fig2_budget()
    print("KFE-119: figures regenerated into", os.path.relpath(FIG))


if __name__ == "__main__":
    main()
