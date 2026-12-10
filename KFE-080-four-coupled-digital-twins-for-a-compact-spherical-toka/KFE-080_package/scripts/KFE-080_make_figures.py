#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-080 figure generator (Dec 2026 Edition, v2).

Regenerates the four package figures from the public-safe CSVs in ../data/:
  Figure A  KFE-080_fig1_gs_convergence.{png,svg}  from  KFE-080_gs_convergence.csv
  Figure B  KFE-080_fig2_multirate_defect.{png,svg} from KFE-080_multirate_defect.csv
  Figure C  KFE-080_fig3_coverage.{png,svg}        from  KFE-080_coverage.csv
  Figure D  KFE-080_fig4_roc.{png,svg}             from  KFE-080_roc_indices.csv

Brand palette only: Kronos navy/steel, gold/ochre, plasma-pink accent, a green for
the demonstrated / calibrated value. No gradients / glows / teal. Only dependency:
matplotlib. The ROC curves are drawn from the equal-variance detection indices with
the standard-library error function, so no scientific stack beyond matplotlib is needed.

Run:  python3 KFE-080_make_figures.py
"""
import csv, math, os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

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


def load(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _frame(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)


def _norm_cdf(x):
    return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))


def _norm_ppf(p):
    # Acklam's rational approximation to the inverse normal CDF.
    a = [-3.969683028665376e+01, 2.209460984245205e+02, -2.759285104469687e+02,
         1.383577518672690e+02, -3.066479806614716e+01, 2.506628277459239e+00]
    b = [-5.447609879822406e+01, 1.615858368580409e+02, -1.556989798598866e+02,
         6.680131188771972e+01, -1.328068155288572e+01]
    c = [-7.784894002430293e-03, -3.223964580411365e-01, -2.400758277161838e+00,
         -2.549732539343734e+00, 4.374664141464968e+00, 2.938163982698783e+00]
    d = [7.784695709041462e-03, 3.224671290700398e-01, 2.445134137142996e+00,
         3.754408661907416e+00]
    plow, phigh = 0.02425, 1 - 0.02425
    if p < plow:
        q = math.sqrt(-2 * math.log(p))
        return (((((c[0]*q+c[1])*q+c[2])*q+c[3])*q+c[4])*q+c[5]) / ((((d[0]*q+d[1])*q+d[2])*q+d[3])*q+1)
    if p > phigh:
        q = math.sqrt(-2 * math.log(1 - p))
        return -(((((c[0]*q+c[1])*q+c[2])*q+c[3])*q+c[4])*q+c[5]) / ((((d[0]*q+d[1])*q+d[2])*q+d[3])*q+1)
    q = p - 0.5
    r = q * q
    return (((((a[0]*r+a[1])*r+a[2])*r+a[3])*r+a[4])*r+a[5])*q / (((((b[0]*r+b[1])*r+b[2])*r+b[3])*r+b[4])*r+1)


def fig1_gs_convergence():
    rows = load("KFE-080_gs_convergence.csv")
    h = [float(r["h_m"]) for r in rows]
    rms = [float(r["rms_psi"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.2, 4.1))
    # order-2 reference anchored at the coarsest point
    ref = [rms[0] * (hi / h[0]) ** 2 for hi in h]
    ax.plot(h, ref, color=LINE, lw=1.4, ls="--", zorder=2, label="second-order reference (slope 2)")
    ax.plot(h, rms, "-o", color=STEEL, lw=2.4, markersize=7, zorder=3, label="measured RMS ψ error")
    ax.axhline(5e-3, color=GREEN, lw=1.2, ls=":", zorder=2)
    ax.text(h[0], 5.3e-3, "0.5% equilibrium acceptance bar (C2)", color=GREEN, fontsize=8.0, va="bottom", ha="right")
    ax.annotate("fitted order 1.97", xy=(h[2], rms[2]), xytext=(h[2]*1.7, rms[2]*3.2),
                color=GREEN, fontsize=8.8, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=GREEN, lw=1.3))
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.invert_xaxis()
    ax.set_xlabel("grid spacing h (m, log; coarse → fine)", fontsize=9.5, color=MUTED)
    ax.set_ylabel("relative RMS ψ error (log)", fontsize=9.5, color=MUTED)
    ax.set_title("Grad-Shafranov convergence: demonstrated second order (KFE-CF-SH-031, C2)",
                 fontsize=9.6, color=INK, fontweight="bold", loc="left", pad=10)
    ax.legend(loc="lower left", fontsize=8.0, frameon=False)
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-080_fig1_gs_convergence.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-080_fig1_gs_convergence.svg"))
    plt.close(fig)


def fig2_multirate_defect():
    rows = load("KFE-080_multirate_defect.csv")
    dt = [float(r["dt_macro"]) for r in rows]
    de = [float(r["energy_defect"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.2, 4.1))
    ref = [de[-1] * (d / dt[-1]) ** 1 for d in dt]   # slope-1 reference anchored at the smallest step
    ax.plot(dt, ref, color=LINE, lw=1.4, ls="--", zorder=2, label="first-order reference (slope 1)")
    ax.plot(dt, de, "-o", color=PLASMA_INK, lw=2.4, markersize=7, zorder=3, label="energy defect |ΔE|/E₀")
    ax.annotate("fitted order 0.94", xy=(dt[2], de[2]), xytext=(dt[2]*1.5, de[2]*0.45),
                color=PLASMA_INK, fontsize=8.8, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=PLASMA_INK, lw=1.3))
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlabel("macro-step Δt (log)", fontsize=9.5, color=MUTED)
    ax.set_ylabel("energy defect |ΔE|/E₀ (log)", fontsize=9.5, color=MUTED)
    ax.set_title("Co-simulation energy defect closes as O(Δt): the gate is always reachable (KFE-CF-SH-096, C4)",
                 fontsize=9.1, color=INK, fontweight="bold", loc="left", pad=10)
    ax.legend(loc="upper left", fontsize=8.0, frameon=False)
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-080_fig2_multirate_defect.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-080_fig2_multirate_defect.svg"))
    plt.close(fig)


def fig3_coverage():
    rows = load("KFE-080_coverage.csv")
    nom = [float(r["nominal"]) for r in rows]
    m16 = [float(r["emp_M16"]) for r in rows]
    m64 = [float(r["emp_M64"]) for r in rows]
    m256 = [float(r["emp_M256"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.0, 4.2))
    # +/-3% band around the diagonal
    xs = [0, 1]
    ax.fill_between(xs, [x - 0.03 for x in xs], [x + 0.03 for x in xs], color="#eef3ec", zorder=1,
                    label="±3% acceptance band (C3)")
    ax.plot(xs, xs, color=LINE, lw=1.4, ls="--", zorder=2, label="perfect calibration")
    ax.plot(nom, m256, "-o", color=GREEN, lw=2.6, markersize=6, zorder=4, label="M = 256 (calibrated)")
    ax.plot(nom, m64, "-o", color=STEEL, lw=2.0, markersize=5, zorder=3, label="M = 64")
    ax.plot(nom, m16, "-o", color=PLASMA_INK, lw=2.0, markersize=5, zorder=3, label="M = 16 (over-confident)")
    ax.set_xlim(0, 1); ax.set_ylim(0, 1)
    ax.set_xlabel("nominal credible level", fontsize=9.5, color=MUTED)
    ax.set_ylabel("empirical coverage", fontsize=9.5, color=MUTED)
    ax.set_title("Ensemble coverage is verified, not asserted (KFE-CF-SH-027/095, C3)",
                 fontsize=9.6, color=INK, fontweight="bold", loc="left", pad=10)
    ax.legend(loc="upper left", fontsize=7.8, frameon=False)
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-080_fig3_coverage.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-080_fig3_coverage.svg"))
    plt.close(fig)


def fig4_roc():
    rows = load("KFE-080_roc_indices.csv")
    styles = {"fibre-Bragg strain-rate": (LINE, 2.0), "magnetization": (STEEL, 2.2),
              "fused (strain-rate + magnetization)": (GREEN, 2.8)}
    # log-spaced false-positive grid
    fpr = [10 ** (x / 100.0) for x in range(-400, 0)]   # 1e-4 .. ~0.98 (stay below 1 for the inverse normal)

    fig, ax = plt.subplots(figsize=(7.4, 4.3))
    for r in rows:
        ch = r["channel"]; d = float(r["d_prime"]); auc = float(r["auc"]); tpr1 = float(r["tpr_1pct"])
        col, lw = styles.get(ch, (STEEL, 2.0))
        tpr = [_norm_cdf(_norm_ppf(f) + d) for f in fpr]
        label = f"{ch.split(' (')[0]} (AUC {auc:g})"
        ax.plot(fpr, tpr, color=col, lw=lw, zorder=3, label=label)
        ax.scatter([0.01], [tpr1], s=60, color=col, zorder=5)
    ax.axvline(0.01, color=LINE, lw=1.3, ls=":", zorder=2)
    ax.text(0.01, 1.02, "1% false-positive (trip point)", transform=ax.get_xaxis_transform(),
            fontsize=7.8, color=MUTED, ha="center", va="bottom")
    ax.set_xscale("log")
    ax.set_xlim(1e-4, 1); ax.set_ylim(0, 1.0)
    ax.set_xlabel("false-positive rate (log)", fontsize=9.5, color=MUTED)
    ax.set_ylabel("true-positive rate", fontsize=9.5, color=MUTED)
    ax.set_title("The fused precursor dominates where a trip is decided (KX-L1-A20)",
                 fontsize=9.6, color=INK, fontweight="bold", loc="left", pad=16)
    ax.legend(loc="lower right", fontsize=8.0, frameon=False)
    _frame(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-080_fig4_roc.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-080_fig4_roc.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_gs_convergence()
    fig2_multirate_defect()
    fig3_coverage()
    fig4_roc()
    print("KFE-080 figures regenerated into ../figures/ (png + svg).")
