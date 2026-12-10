#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-005, figure & data regeneration (Dec 2026 Edition, v2).

Reproduces the magnet record's four quantitative figures from the public-safe
data in ../data/, with no network access and no proprietary inputs:

  Figure 1  Field envelope            <- data/KFE-005_field_envelope.csv
  Figure 2  Magnetic pressure + t_req <- data/KFE-005_pmag_reinforcement.csv
  Figure 3  Strain-first envelope     <- data/KFE-005_strain_envelope.csv
  Figure 4  Temperature-margin load   <- data/KFE-005_loadline.csv

Run:  python3 KFE-005_make_figures.py
Outputs (written to ../figures/): PNG + SVG for each figure.

All numbers are frozen public-canon anchors. The only modelled curve is the
strain envelope between fields, which follows the stated p_mag proportional to
B^2 scaling anchored to the frozen 26.49 T points (SC-BR-4); nothing is
re-derived and no anchor value is changed. Pure matplotlib + stdlib.
"""
import csv, os
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.normpath(os.path.join(HERE, "..", "data"))
FIGS = os.path.normpath(os.path.join(HERE, "..", "figures"))
NAVY, GOLD, PLASMA, GREEN, BLUE, SLATE, GREY = (
    "#12233f", "#b8882e", "#F24FAA", "#2f7a44", "#2f5c9e", "#6b6f78", "#9aa3ad")


def rows(name):
    with open(os.path.join(DATA, name), encoding="utf-8") as f:
        return [r for r in csv.DictReader(f) if not r[next(iter(r))].startswith("#")]


def main():
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        raise SystemExit("matplotlib is required: pip install matplotlib")
    os.makedirs(FIGS, exist_ok=True)

    def save(fig, stem):
        fig.savefig(os.path.join(FIGS, stem + ".png"), dpi=200)
        fig.savefig(os.path.join(FIGS, stem + ".svg"))
        plt.close(fig)

    # ---- Figure 1: field envelope (operating / capability vs demonstrated vs limit) ----
    fe = rows("KFE-005_field_envelope.csv")
    oper = [(r["label"], float(r["field_T"])) for r in fe if r["kind"] in ("operating", "capability")]
    dem = [(r["label"], float(r["field_T"])) for r in fe if r["kind"] == "demonstrated"]
    fig, ax = plt.subplots(figsize=(7.4, 3.0))
    y = range(len(oper))
    colors = {"Breeder centrepost": NAVY, "Burner plug (design)": GOLD, "Conductor capability": SLATE}
    for i, (lab, f) in enumerate(oper):
        ax.barh(i, f, color=colors.get(lab, SLATE), height=0.55, zorder=3)
        ax.text(f + 1.2, i, f"{f:g} T", va="center", fontsize=9, color=NAVY, fontweight="bold")
    ax.set_yticks(list(y)); ax.set_yticklabels([o[0] for o in oper], fontsize=9)
    ax.axvline(100, color=PLASMA, lw=2, zorder=2)
    ax.text(100, len(oper) - 0.4, "  B_c2 > 100 T (material limit)", color=PLASMA,
            fontsize=9, fontweight="bold", va="top")
    for lab, f in dem:
        ax.axvline(f, color=GREY, ls="--", lw=1, zorder=1)
        ax.text(f, -0.7, f"{lab}\n{f:g} T", color=SLATE, fontsize=7.5, ha="center", va="top")
    ax.set_xlim(0, 110); ax.set_ylim(-1.4, len(oper) - 0.4)
    ax.set_xlabel("field (T)", fontsize=9)
    ax.set_title("Field envelope: what the conductor enables", fontsize=10, color=NAVY, loc="left")
    ax.invert_yaxis(); ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout(); save(fig, "KFE-005_fig1_field_envelope")

    # ---- Figure 2: magnetic pressure B^2/2mu0 + reinforcement ----
    pr = rows("KFE-005_pmag_reinforcement.csv")
    import math
    mu0 = 4e-7 * math.pi
    Bs = [b * 0.1 for b in range(0, 321)]           # 0..32 T
    pm = [(B * B / (2 * mu0)) / 1e6 for B in Bs]      # MPa
    fig, ax = plt.subplots(figsize=(7.4, 3.2))
    ax.plot(Bs, pm, color=GOLD, lw=2.5, zorder=2, label="p_mag = B^2/2µ0")
    ax.axhline(667, color=PLASMA, lw=2, ls="--", zorder=1)
    ax.text(0.5, 667, " σ_allow 667 MPa", color=PLASMA, fontsize=9, fontweight="bold", va="bottom")
    for r in pr:
        B, p = float(r["field_T"]), float(r["p_mag_MPa"])
        c = PLASMA if abs(B - 26.49) < 0.01 else (NAVY if B < 20 else GOLD)
        ax.scatter([B], [p], color=c, zorder=3, s=36)
        ax.text(B, p + 18, f"{p:g}\n({r['t_req_m']} m)", ha="center", fontsize=8,
                color=NAVY, fontweight="bold")
    ax.axvline(16.84, color=NAVY, ls=":", lw=1, alpha=0.5)
    ax.text(16.84, 30, " centrepost 16.84 T", fontsize=7.5, color=NAVY, rotation=90, va="bottom")
    ax.set_xlim(0, 32); ax.set_ylim(0, 720)
    ax.set_xlabel("field (T)", fontsize=9); ax.set_ylabel("magnetic pressure (MPa)", fontsize=9)
    ax.set_title("Magnetic pressure and reinforcement budget", fontsize=10, color=NAVY, loc="left")
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout(); save(fig, "KFE-005_fig2_pmag_reinforcement")

    # ---- Figure 3: strain-first envelope (B^2 model anchored to the frozen 26.49 T points) ----
    se = {r["quantity"]: r for r in rows("KFE-005_strain_envelope.csv")}
    s_no = float(se["reference_no_preload"]["strain_pct"])    # 0.595 at 26.49 T
    s_gr = float(se["reference_graded"]["strain_pct"])        # 0.283 at 26.49 T
    irr = float(se["irreversible_limit"]["strain_pct"])       # 0.40
    Bref = 26.49
    Bs = [10 + 0.2 * i for i in range(0, 101)]                # 10..30 T
    curve_no = [s_no * (B / Bref) ** 2 for B in Bs]
    curve_gr = [s_gr * (B / Bref) ** 2 for B in Bs]
    fig, ax = plt.subplots(figsize=(7.4, 3.2))
    ax.plot(Bs, curve_no, color=GREY, lw=2.2, ls="--", label="no pre-load")
    ax.plot(Bs, curve_gr, color=GOLD, lw=2.5, label="graded per-turn pre-load")
    ax.axhline(irr, color=PLASMA, lw=2, zorder=1)
    ax.text(10, irr, " ε_irr 0.40 % irreversible limit", color=PLASMA, fontsize=9,
            fontweight="bold", va="bottom")
    ax.scatter([Bref], [s_gr], color=GOLD, s=42, zorder=4)
    ax.text(Bref, s_gr - 0.03, f"{s_gr} %", ha="center", va="top", fontsize=9, color=NAVY, fontweight="bold")
    ax.scatter([Bref], [s_no], color=GREY, s=36, zorder=4)
    ax.text(Bref, s_no + 0.015, f"{s_no} %", ha="center", va="bottom", fontsize=8.5, color=SLATE)
    ax.annotate("", xy=(27.6, s_gr), xytext=(27.6, s_no), arrowprops=dict(arrowstyle="<->", color=PLASMA))
    ax.text(28.0, (s_no + s_gr) / 2, "52.4 % cut", color=PLASMA, fontsize=8.5, fontweight="bold", va="center")
    ax.axvline(Bref, color=GOLD, ls=":", lw=1, alpha=0.5)
    ax.set_xlim(10, 30.5); ax.set_ylim(0, 0.72)
    ax.set_xlabel("field (T)", fontsize=9); ax.set_ylabel("peak hoop strain (%)", fontsize=9)
    ax.set_title("Strain-first envelope and the graded pre-load", fontsize=10, color=NAVY, loc="left")
    ax.legend(fontsize=8, loc="upper left", frameon=False)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout(); save(fig, "KFE-005_fig3_strain_envelope")

    # ---- Figure 4: temperature-margin load line ----
    ll = rows("KFE-005_loadline.csv")
    fig, ax = plt.subplots(figsize=(7.4, 3.0))
    for r in ll:
        lam, dT = float(r["load_fraction"]), float(r["dT_K"])
        c = NAVY if "centrepost" in r["magnet"].lower() else GOLD
        ax.scatter([lam], [dT], color=c, s=120, zorder=3)
        ax.text(lam, dT + 1.6, f"{r['magnet']}\n{dT:g} K @ λ {lam:g}", ha="center", fontsize=8.5,
                color=NAVY, fontweight="bold")
    ax.set_xlim(0, 0.6); ax.set_ylim(0, 60)
    ax.set_xlabel("load fraction  I_op / I_c", fontsize=9)
    ax.set_ylabel("current-sharing margin ΔT (K)", fontsize=9)
    ax.set_title("Temperature-margin load line: both magnets keep tens of K", fontsize=10, color=NAVY, loc="left")
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout(); save(fig, "KFE-005_fig4_loadline")

    print("Wrote 4 figures (PNG + SVG) to", FIGS)


if __name__ == "__main__":
    main()
