#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-006 (Direct Energy Conversion for a D-3He tandem-mirror burner), figure
regeneration (Dec 2026 Edition, v2).

Reproduces the record's four quantitative figures from the public-safe data in
../data/, with no network access and no proprietary inputs:

  Figure 1  The charged-power feedstock       <- data/KFE-006_charged_feedstock.csv
  Figure 2  The electron-dominant axial exit   <- data/KFE-006_axial_split.csv
  Figure 3  The direct-converter efficiency ladder <- data/KFE-006_converter_ladder.csv
  Figure 4  The power-balance chain to net     <- data/KFE-006_power_balance.csv

Run:  python3 KFE-006_make_figures.py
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

    # ---- Figure 1: the charged-power feedstock (stacked split bar) ----
    fd = rows("KFE-006_charged_feedstock.csv")
    charged = float(fd[0]["fraction_pct"])
    neutron = float(fd[1]["fraction_pct"])
    fig, ax = plt.subplots(figsize=(7.4, 2.1))
    ax.barh(0, charged, color=NAVY, height=0.5, zorder=2)
    ax.barh(0, neutron, left=charged, color=PLASMA, height=0.5, zorder=2)
    ax.text(charged / 2, 0, f"charged (DEC feedstock)  {charged:g}%", va="center", ha="center",
            fontsize=10, color="#ffffff", fontweight="bold")
    ax.text(charged + neutron / 2, 0.52, f"neutron {neutron:g}%", va="center", ha="center",
            fontsize=9, color=PLASMA, fontweight="bold")
    ax.set_xlim(0, 100); ax.set_ylim(-0.6, 0.9)
    ax.set_yticks([]); ax.set_xlabel("share of total fusion power, 4298.5 MW (%)", fontsize=9)
    ax.set_title("The charged-power feedstock for direct conversion", fontsize=10, color=NAVY, loc="left")
    ax.spines[["top", "right", "left"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(os.path.join(FIGS, "KFE-006_fig1_charged_feedstock.png"), dpi=200)
    fig.savefig(os.path.join(FIGS, "KFE-006_fig1_charged_feedstock.svg"))
    plt.close(fig)

    # ---- Figure 2: the electron-dominant axial exit (two bars) ----
    ax_rows = rows("KFE-006_axial_split.csv")
    labels = [r["channel"].split("(")[0].strip() for r in ax_rows]
    vals = [float(r["share_pct"]) for r in ax_rows]
    colors = [PLASMA, NAVY]
    fig, ax = plt.subplots(figsize=(7.4, 2.4))
    for i, (v, c) in enumerate(zip(vals, colors)):
        ax.barh(i, v, color=c, height=0.5, zorder=2)
        ax.text(v + 1.2, i, f"{v:g}%", va="center", fontsize=10, color=NAVY, fontweight="bold")
    ax.axvline(50, color=GREY, ls="--", lw=1, zorder=1)
    ax.text(50, 1.65, "one half", ha="center", fontsize=8, color=SLATE)
    ax.set_yticks(range(len(ax_rows))); ax.set_yticklabels(labels, fontsize=9)
    ax.set_xlim(0, 70); ax.set_xlabel("share of the thermalized axial loss (%)", fontsize=9)
    ax.set_title("The axial loss is a directed electron stream (holds 20-200 keV)",
                 fontsize=10, color=NAVY, loc="left")
    ax.invert_yaxis(); ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(os.path.join(FIGS, "KFE-006_fig2_axial_split.png"), dpi=200)
    fig.savefig(os.path.join(FIGS, "KFE-006_fig2_axial_split.svg"))
    plt.close(fig)

    # ---- Figure 3: the efficiency ladder (marked rungs on an eta axis) ----
    cl = rows("KFE-006_converter_ladder.csv")
    fig, ax = plt.subplots(figsize=(7.4, 2.7))
    ax.axhline(0, color=SLATE, lw=1.2, zorder=1)
    cls_color = {"anchor": PLASMA, "canon": GOLD, "declared": SLATE, "reproduced": NAVY}
    up = True
    for r in cl:
        e = float(r["eta"]); cl_ = r["class"]
        col = cls_color.get(cl_, NAVY)
        big = cl_ in ("anchor", "canon")
        ax.scatter([e], [0], s=150 if big else 70, color=col, zorder=3)
        dy = 0.42 if up else -0.42
        va = "bottom" if up else "top"
        ax.annotate(f"{r['rung']}\n{e:g}", (e, 0), textcoords="offset points",
                    xytext=(0, 20 if up else -20), ha="center", va=va, fontsize=7.4,
                    color=col, fontweight="bold" if big else "normal")
        up = not up
    ax.set_xlim(0.44, 0.90); ax.set_ylim(-1.1, 1.1)
    ax.set_yticks([]); ax.set_xlabel("direct-converter module efficiency, eta_dec", fontsize=9)
    ax.set_title("The efficiency ladder: anchor below the knee, design well above",
                 fontsize=10, color=NAVY, loc="left")
    ax.spines[["top", "right", "left"]].set_visible(False)
    fig.text(0.5, 0.02, "design 0.70 closes the balance at Q_E 1.318 / net +850.0 MWe;  "
             "gain sensitivity dQ_E/dη = 1.018 (bounded, one-signed)",
             ha="center", fontsize=7.6, color=SLATE)
    fig.tight_layout(rect=(0, 0.06, 1, 1))
    fig.savefig(os.path.join(FIGS, "KFE-006_fig3_efficiency_ladder.png"), dpi=200)
    fig.savefig(os.path.join(FIGS, "KFE-006_fig3_efficiency_ladder.svg"))
    plt.close(fig)

    # ---- Figure 4: the power-balance chain to net ----
    pb = {r["term"]: r for r in rows("KFE-006_power_balance.csv")}
    direct = float(pb["direct-converted electric"]["value"])
    thermal = float(pb["thermal-path electric"]["value"])
    gross = float(pb["gross plant electric"]["value"])
    recirc = float(pb["recirculating input"]["value"])
    net = 850.0
    fig, ax = plt.subplots(figsize=(7.4, 2.9))
    # gross composition stacked
    ax.barh(2, direct, color=NAVY, height=0.55, zorder=2)
    ax.barh(2, thermal, left=direct, color=GOLD, height=0.55, zorder=2)
    ax.text(direct / 2, 2, f"direct {direct:g}", va="center", ha="center", color="#fff", fontsize=9, fontweight="bold")
    ax.text(direct + thermal / 2, 2, f"thermal {thermal:g}", va="center", ha="center", color="#201400", fontsize=9)
    ax.text(gross + 60, 2, f"gross {gross:g} MWe", va="center", fontsize=9, color=NAVY, fontweight="bold")
    # recirc input
    ax.barh(1, recirc, color=SLATE, height=0.55, zorder=2, alpha=0.8)
    ax.text(recirc + 60, 1, f"recirculating in {recirc:g} MWe", va="center", fontsize=9, color=NAVY)
    # net
    ax.barh(0, net, color=GREEN, height=0.55, zorder=2)
    ax.text(net + 60, 0, f"net +{net:g} MWe  (ε = 0.759)", va="center", fontsize=9, color=NAVY, fontweight="bold")
    ax.set_yticks([2, 1, 0]); ax.set_yticklabels(["gross electric", "recirculating", "net electric"], fontsize=9)
    ax.set_xlim(0, 4300); ax.set_xlabel("electric power (MWe), 440 m design unit", fontsize=9)
    ax.set_title("The power-balance chain: 54.1% direct, the rest thermal", fontsize=10, color=NAVY, loc="left")
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(os.path.join(FIGS, "KFE-006_fig4_power_balance.png"), dpi=200)
    fig.savefig(os.path.join(FIGS, "KFE-006_fig4_power_balance.svg"))
    plt.close(fig)

    print("Wrote 4 figures (PNG + SVG) to", FIGS)


if __name__ == "__main__":
    main()
