#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-004 (MetroVolt data-center burner), figure & data regeneration (Dec 2026 Edition, v2).

Reproduces the record's four quantitative figures from the public-safe data in
../data/, with no network access and no proprietary inputs:

  Figure 1  Source-to-chip delivery       <- data/KFE-004_source_to_chip.csv
  Figure 2  The low-neutron advantage      <- data/KFE-004_fuel_neutron.csv
  Figure 3  The binding gate (plug)        <- data/KFE-004_mirror_record.csv
  Figure 4  The facility-efficiency path    <- data/KFE-004_pue_pathway.csv

Run:  python3 KFE-004_make_figures.py
Outputs (written to ../figures/): PNG + SVG for each figure.

All numbers are frozen public-canon anchors; this script neither re-derives
physics nor changes any value. Pure matplotlib + stdlib.
"""
import csv, os
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.normpath(os.path.join(HERE, "..", "data"))
FIGS = os.path.normpath(os.path.join(HERE, "..", "figures"))
NAVY, GOLD, PLASMA, GREEN, SLATE, GREY = (
    "#12233f", "#b8882e", "#F24FAA", "#2f7a44", "#6b6f78", "#9aa3ad")


def rows(name):
    with open(os.path.join(DATA, name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main():
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        raise SystemExit("matplotlib is required: pip install matplotlib")

    os.makedirs(FIGS, exist_ok=True)

    # ---- Figure 1: source-to-chip delivery efficiency (fewer stages win) ----
    sc = rows("KFE-004_source_to_chip.csv")
    labels = [r["path"] for r in sc]
    vals = [float(r["delivery_efficiency_pct"]) for r in sc]
    stages = [r["stages"] for r in sc]
    colors = [GREEN, NAVY]
    fig, ax = plt.subplots(figsize=(7.4, 2.6))
    y = range(len(sc))
    ax.barh(list(y), [100] * len(sc), color="#e9e6df", height=0.5, zorder=1)
    for i, (v, c, st) in enumerate(zip(vals, colors, stages)):
        ax.barh(i, v, color=c, height=0.5, zorder=2)
        ax.text(v + 1.5, i, f"{v:g}%", va="center", fontsize=9, color=NAVY, fontweight="bold")
        ax.text(2, i, f"{st} stages", va="center", fontsize=8.5, color="#ffffff", fontweight="bold")
    ax.set_yticks(list(y)); ax.set_yticklabels(labels, fontsize=9)
    ax.set_xlim(0, 100); ax.set_xlabel("source-to-chip delivery efficiency (%)", fontsize=9)
    ax.set_title("Source-to-chip delivery: fewer conversion stages win (higher is better)",
                 fontsize=10, color=NAVY, loc="left")
    ax.invert_yaxis(); ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(os.path.join(FIGS, "KFE-004_fig1_source_to_chip.png"), dpi=200)
    fig.savefig(os.path.join(FIGS, "KFE-004_fig1_source_to_chip.svg"))
    plt.close(fig)

    # ---- Figure 2: the low-neutron advantage (neutron fraction bars) ----
    fn = rows("KFE-004_fuel_neutron.csv")
    labels = [r["fuel"] for r in fn]
    vals = [float(r["neutron_fraction_pct"]) for r in fn]
    colors = [PLASMA, PLASMA, NAVY]
    alphas = [1.0, 0.55, 1.0]
    fig, ax = plt.subplots(figsize=(7.4, 2.7))
    y = range(len(fn))
    ax.barh(list(y), [100] * len(fn), color="#e9e6df", height=0.5, zorder=1)
    for i, (v, c, a) in enumerate(zip(vals, colors, alphas)):
        ax.barh(i, v, color=c, height=0.5, zorder=2, alpha=a)
        ax.text(v + 1.5, i, f"{v:g}%", va="center", fontsize=9, color=NAVY, fontweight="bold")
    ax.set_yticks(list(y)); ax.set_yticklabels(labels, fontsize=9)
    ax.set_xlim(0, 100); ax.set_xlabel("neutron fraction of total fusion power (%)", fontsize=9)
    ax.set_title("The low-neutron advantage (lower is better for siting)",
                 fontsize=10, color=NAVY, loc="left")
    ax.invert_yaxis(); ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(os.path.join(FIGS, "KFE-004_fig2_fuel_neutron.png"), dpi=200)
    fig.savefig(os.path.join(FIGS, "KFE-004_fig2_fuel_neutron.svg"))
    plt.close(fig)

    # ---- Figure 3: the binding gate (plug potential, log scale) ----
    mr = rows("KFE-004_mirror_record.csv")
    fig, ax = plt.subplots(figsize=(7.4, 2.7))
    for i, r in enumerate(mr):
        p = float(r["plug_potential_kV"])
        req = r["class"] == "requirement"
        ax.scatter([p], [i], s=140 if req else 90,
                   color=PLASMA if req else (NAVY if r["machine"].startswith("GAMMA") else SLATE), zorder=3)
        ax.text(p * (0.62 if req else 1.3), i, f"{r['machine']}  ({p:g} kV)",
                va="center", ha="right" if req else "left", fontsize=9,
                color=PLASMA if req else NAVY, fontweight="bold" if req else "normal")
    ax.set_xscale("log"); ax.set_xlim(0.2, 1500)
    ax.set_yticks(range(len(mr))); ax.set_yticklabels(["" for _ in mr])
    ax.set_xlabel("ion-confining potential (kV, log scale)", fontsize=9)
    ax.set_title("The binding gate: plug potential vs the demonstrated mirror record",
                 fontsize=10, color=NAVY, loc="left")
    ax.invert_yaxis(); ax.spines[["top", "right", "left"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(os.path.join(FIGS, "KFE-004_fig3_plug_gate.png"), dpi=200)
    fig.savefig(os.path.join(FIGS, "KFE-004_fig3_plug_gate.svg"))
    plt.close(fig)

    # ---- Figure 4: the facility-efficiency pathway (PUE waterfall) ----
    pw = rows("KFE-004_pue_pathway.csv")
    fig, ax = plt.subplots(figsize=(7.4, 3.0))
    prev = None
    for i, r in enumerate(pw):
        pue = float(r["pue_after"])
        if i == 0:
            ax.bar(i, pue - 1.0, bottom=1.0, width=0.6, color=NAVY, zorder=2)
            ax.text(i, pue + 0.01, f"{pue:g}", ha="center", fontsize=10, color=NAVY, fontweight="bold")
        elif i == len(pw) - 1:
            ax.bar(i, pue - 1.0, bottom=1.0, width=0.6, color=GOLD, zorder=2)
            ax.text(i, pue + 0.01, f"{pue:g}", ha="center", fontsize=10, color=GOLD, fontweight="bold")
        else:
            d = float(r["delta"])
            ax.bar(i, -d, bottom=pue, width=0.6, color=GREEN, alpha=0.45 + 0.13 * i, zorder=2)
            ax.text(i, prev + 0.005, f"{d:+g}", ha="center", fontsize=8.5, color=NAVY)
        prev = pue
        ax.text(i, 0.985, r["label"].replace(" ", "\n"), ha="center", va="top", fontsize=7.6, color=SLATE)
    ax.set_ylim(1.0, 1.4)
    ax.set_xticks([]); ax.set_ylabel("power-usage effectiveness (PUE)", fontsize=9)
    ax.set_title("The facility-efficiency pathway: baseline 1.35 to 1.17 (lower is better)",
                 fontsize=10, color=NAVY, loc="left")
    ax.spines[["top", "right", "bottom"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(os.path.join(FIGS, "KFE-004_fig4_pue_pathway.png"), dpi=200)
    fig.savefig(os.path.join(FIGS, "KFE-004_fig4_pue_pathway.svg"))
    plt.close(fig)

    print("Wrote 4 figures (PNG + SVG) to", FIGS)


if __name__ == "__main__":
    main()
