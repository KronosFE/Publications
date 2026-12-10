#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-003 (Aegis forward-base burner), figure & data regeneration (Dec 2026 Edition, v2).

Reproduces the record's four quantitative figures from the public-safe data in
../data/, with no network access and no proprietary inputs:

  Figure 1  The low-neutron advantage        <- data/KFE-003_fuel_neutron.csv
  Figure 2  The binding gate (plug potential) <- data/KFE-003_mirror_record.csv
  Figure 3  The converter lever               <- data/KFE-003_converter_ladder.csv
  Figure 4  The forward-base envelope         <- data/KFE-003_availability.csv

Run:  python3 KFE-003_make_figures.py
Outputs (written to ../figures/): PNG + SVG for each figure.

All numbers are frozen public-canon anchors; this script neither re-derives
physics nor changes any value. Pure matplotlib + stdlib.
"""
import csv, math, os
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

    # ---- Figure 1: low-neutron advantage (neutron fraction bars) ----
    fn = rows("KFE-003_fuel_neutron.csv")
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
    fig.savefig(os.path.join(FIGS, "KFE-003_fig1_fuel_neutron.png"), dpi=200)
    fig.savefig(os.path.join(FIGS, "KFE-003_fig1_fuel_neutron.svg"))
    plt.close(fig)

    # ---- Figure 2: the binding gate (plug potential, log scale) ----
    mr = rows("KFE-003_mirror_record.csv")
    fig, ax = plt.subplots(figsize=(7.4, 2.7))
    for i, r in enumerate(mr):
        p = float(r["plug_potential_keV"])
        req = r["class"] == "requirement"
        ax.scatter([p], [i], s=140 if req else 90, color=PLASMA if req else (NAVY if i == 0 else SLATE), zorder=3)
        ax.text(p * (1.25 if not req else 0.7), i, f"{r['machine']}  ({p:g} keV)",
                va="center", ha="left" if not req else "right", fontsize=9,
                color=PLASMA if req else NAVY, fontweight="bold" if req else "normal")
    ax.set_xscale("log"); ax.set_xlim(0.2, 1500)
    ax.set_yticks(range(len(mr))); ax.set_yticklabels(["" for _ in mr])
    ax.set_xlabel("ion-confining potential (keV, log scale)", fontsize=9)
    ax.set_title("The binding gate: plug potential vs the demonstrated mirror record",
                 fontsize=10, color=NAVY, loc="left")
    ax.invert_yaxis(); ax.spines[["top", "right", "left"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(os.path.join(FIGS, "KFE-003_fig2_plug_gate.png"), dpi=200)
    fig.savefig(os.path.join(FIGS, "KFE-003_fig2_plug_gate.svg"))
    plt.close(fig)

    # ---- Figure 3: the converter lever (Q_E linear in eta) ----
    cl = rows("KFE-003_converter_ladder.csv")
    etas = [float(r["eta"]) for r in cl]
    qes = [float(r["Q_E"]) for r in cl]
    # line through the two canon anchors: break-even (0.52,1.0) and basis (0.70,1.318)
    slope = (1.318 - 1.0) / (0.70 - 0.52)
    xs = [0.30, 0.90]
    ys = [1.0 + slope * (x - 0.52) for x in xs]
    fig, ax = plt.subplots(figsize=(7.4, 3.0))
    ax.plot(xs, ys, color=PLASMA, lw=2.5, zorder=2)
    ax.axhline(1.0, color=GREY, ls="--", lw=1, zorder=1)
    ax.text(0.885, 1.03, "Q_E = 1 (net break-even)", ha="right", fontsize=8, color=SLATE)
    for r in cl:
        e, q = float(r["eta"]), float(r["Q_E"])
        canon = r["class"] == "canon"
        ax.scatter([e], [q], s=90 if canon else 60,
                   color=GOLD if r["label"] != "net break-even" else NAVY, zorder=3)
        ax.annotate(r["label"], (e, q), textcoords="offset points", xytext=(0, 8),
                    ha="center", fontsize=8, color=NAVY)
    ax.set_xlim(0.30, 0.90); ax.set_ylim(0, 2)
    ax.set_xlabel("direct-converter efficiency, eta", fontsize=9)
    ax.set_ylabel("engineering gain, Q_E", fontsize=9)
    ax.set_title("The converter lever: gain is linear in efficiency", fontsize=10, color=NAVY, loc="left")
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(os.path.join(FIGS, "KFE-003_fig3_converter_ladder.png"), dpi=200)
    fig.savefig(os.path.join(FIGS, "KFE-003_fig3_converter_ladder.svg"))
    plt.close(fig)

    # ---- Figure 4: the forward-base envelope (availability bars) ----
    av = rows("KFE-003_availability.csv")
    fig, ax = plt.subplots(figsize=(7.4, 2.5))
    for i, r in enumerate(av):
        lo, hi = float(r["cf_p10"]), float(r["cf_p90"])
        ax.barh(i, hi - lo, left=lo, color=GREEN, height=0.5, alpha=0.55 + 0.2 * i, zorder=2)
        ax.text(hi + 1, i, f"avail {r['availability_pct']}%", va="center", fontsize=9,
                color=NAVY, fontweight="bold")
    ax.set_yticks(range(len(av)))
    ax.set_yticklabels([f"{r['tier']} ({r['redundancy']})" for r in av], fontsize=9)
    ax.set_xlim(50, 100); ax.set_xlabel("fleet capacity factor, P10-P90 (%)", fontsize=9)
    ax.set_title("The forward-base envelope: firm, islanded power by redundancy tier",
                 fontsize=10, color=NAVY, loc="left")
    ax.invert_yaxis(); ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(os.path.join(FIGS, "KFE-003_fig4_availability.png"), dpi=200)
    fig.savefig(os.path.join(FIGS, "KFE-003_fig4_availability.svg"))
    plt.close(fig)

    print("Wrote 4 figures (PNG + SVG) to", FIGS)


if __name__ == "__main__":
    main()
