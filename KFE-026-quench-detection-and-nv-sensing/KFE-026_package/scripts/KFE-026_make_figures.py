#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-026 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-026_fig1_roc.{png,svg}        from  KFE-026_roc.csv
  Figure 2  KFE-026_fig2_nv.{png,svg}         from  KFE-026_nvsensor.csv
  Figure 3  KFE-026_fig3_retention.{png,svg}  from  KFE-026_retention.csv

The receiver-operating characteristic (Figure 1) is the closed-form Gaussian ROC
of the frozen window-statistic means in the data: TPR(a) = Phi(mu_z - Phi^{-1}(1-a)),
AUC = Phi(mu_z / sqrt(2)). The 1% false-positive operating points are the frozen
register values from the data file.

Brand palette only: Kronos navy, steel, gold, plasma-pink accent. No gradients / glows / teal.
Only dependency: matplotlib (the CSVs read with the standard library).

Run:  python3 KFE-026_make_figures.py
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
PLASMA = "#F24FAA"
PINKINK = "#9b2f6e"
INK = "#1b2431"
MUTED = "#5a6472"


def load(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


# --- standard normal CDF and its inverse (no scipy dependency) ---
def Phi(x):
    return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))


def Phi_inv(p):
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
        return (((((c[0]*q+c[1])*q+c[2])*q+c[3])*q+c[4])*q+c[5]) / \
               ((((d[0]*q+d[1])*q+d[2])*q+d[3])*q+1)
    if p > phigh:
        q = math.sqrt(-2 * math.log(1 - p))
        return -(((((c[0]*q+c[1])*q+c[2])*q+c[3])*q+c[4])*q+c[5]) / \
               ((((d[0]*q+d[1])*q+d[2])*q+d[3])*q+1)
    q = p - 0.5
    r = q * q
    return (((((a[0]*r+a[1])*r+a[2])*r+a[3])*r+a[4])*r+a[5]) * q / \
           (((((b[0]*r+b[1])*r+b[2])*r+b[3])*r+b[4])*r+1)


def fig1_roc():
    rows = load("KFE-026_roc.csv")
    # log false-positive grid resolving the trip-relevant corner
    fpr = [10**(-3 + 3 * i / 240.0) for i in range(240)]  # 1e-3 .. ~0.97 (excludes 1.0)
    styles = {
        "fibre-Bragg strain-rate": (GOLD, "strain-rate (AUC 0.921)", 0.372),
        "magnetization (NV)": (STEEL, "magnetization / NV (AUC 0.976)", 0.671),
        "fused (strain-rate + magnetization)": (PLASMA, "fused (AUC 0.992)", 0.857),
    }
    fig, ax = plt.subplots(figsize=(7.2, 4.0))
    for r in rows:
        mu = float(r["window_mean"])
        color, label, tpr1 = styles[r["channel"]]
        lw = 2.8 if color == PLASMA else 2.2
        tpr = [Phi(mu - Phi_inv(1 - a)) for a in fpr]
        ax.plot(fpr, tpr, "-", color=color, lw=lw, zorder=4, label=label)
        # frozen 1% false-positive operating point from the data
        ax.plot([0.01], [tpr1], "o", ms=8, color=color, zorder=6,
                markeredgecolor="white", markeredgewidth=0.8)
    ax.axvline(0.01, color=MUTED, lw=1.0, ls=":", zorder=2)
    ax.text(0.0108, 0.06, "1% FPR\n(trip)", color=MUTED, fontsize=8)
    ax.set_xscale("log")
    ax.set_xlim(1e-3, 1.0)
    ax.set_ylim(0, 1.0)
    ax.set_xlabel("false-positive rate (log scale)", fontsize=9.5, color=MUTED)
    ax.set_ylabel("true-positive rate", fontsize=9.5, color=MUTED)
    ax.set_title("Fused quench-precursor detection (weak-fault regime)",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.legend(loc="lower right", fontsize=8.5, frameon=False)
    ax.text(1e-3, -0.185,
            "Markers: frozen TPR at 1% FPR: fused 0.857, magnetization 0.671, strain 0.372 (KX-L1-A20).",
            fontsize=7.6, color=MUTED, transform=ax.get_xaxis_transform())
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-026_fig1_roc.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-026_fig1_roc.svg"))
    plt.close(fig)


def fig2_nv():
    rows = load("KFE-026_nvsensor.csv")
    n = [float(r["N_NV"]) for r in rows]
    db = [float(r["dB_pT_per_rtHz"]) for r in rows]
    op = [(float(r["N_NV"]), float(r["dB_pT_per_rtHz"])) for r in rows if r["kind"] == "operating"][0]

    # level diagram: the 100 mT quench step vs the per-shot floor from the operating sensitivity
    sens_T_rtHz = op[1] * 1e-12              # 0.189 pT/sqrt(Hz) -> T/sqrt(Hz)
    bw = 125e3                               # 125 kHz
    floor_T = sens_T_rtHz * math.sqrt(bw)    # per-shot noise floor
    step_T = 0.100                           # 100 mT full-turn shed
    snr = step_T / floor_T

    fig, (axa, axb) = plt.subplots(1, 2, figsize=(7.8, 3.9))

    # (a) signal-vs-noise level diagram
    axa.bar([0], [step_T], width=0.5, color=PLASMA, zorder=3)
    axa.bar([1], [floor_T], width=0.5, color=STEEL, zorder=3)
    axa.set_yscale("log")
    axa.set_ylim(1e-11, 1.0)
    axa.set_xticks([0, 1])
    axa.set_xticklabels(["quench step\n100 mT", "per-shot floor\n125 kHz"], fontsize=8.5)
    axa.text(0, step_T * 1.6, "100 mT", ha="center", fontsize=9, color=PINKINK, fontweight="bold")
    axa.text(1, floor_T * 1.6, "~67 pT", ha="center", fontsize=9, color=STEEL)
    axa.annotate("", xy=(0.5, step_T), xytext=(0.5, floor_T),
                 arrowprops=dict(arrowstyle="<->", color=PINKINK, lw=1.3))
    axa.text(0.56, math.sqrt(step_T * floor_T), "~1.5e9", color=PINKINK,
             fontsize=10, fontweight="bold", va="center")
    axa.set_ylabel("field (T, log scale)", fontsize=9, color=MUTED)
    axa.set_title("(a) signal vs per-shot noise", fontsize=10, color=INK,
                  fontweight="bold", loc="left", pad=8)
    for s in ("top", "right"):
        axa.spines[s].set_visible(False)
    axa.spines["left"].set_color("#c9d2e0")
    axa.spines["bottom"].set_color("#c9d2e0")
    axa.tick_params(colors=MUTED)

    # (b) sensitivity scaling dB ~ N_NV^(-1/2)
    axb.plot(n, db, "-o", color=STEEL, lw=2.2, ms=5, zorder=3)
    axb.plot([op[0]], [op[1]], "o", ms=11, color=PLASMA, zorder=5,
             markeredgecolor="white", markeredgewidth=0.8)
    axb.annotate("operating point\n0.189 pT Hz$^{-1/2}$", xy=op, xytext=(op[0] * 0.03, op[1] * 7),
                 fontsize=8.5, color=PINKINK,
                 arrowprops=dict(arrowstyle="->", color=PINKINK, lw=1.0))
    axb.set_xscale("log")
    axb.set_yscale("log")
    axb.set_xlabel(r"NV ensemble size $N_{NV}$", fontsize=9, color=MUTED)
    axb.set_ylabel(r"sensitivity $\delta B$ (pT Hz$^{-1/2}$)", fontsize=9, color=MUTED)
    axb.set_title(r"(b) shot-noise scaling $\delta B \propto N_{NV}^{-1/2}$",
                  fontsize=10, color=INK, fontweight="bold", loc="left", pad=8)
    for s in ("top", "right"):
        axb.spines[s].set_visible(False)
    axb.spines["left"].set_color("#c9d2e0")
    axb.spines["bottom"].set_color("#c9d2e0")
    axb.tick_params(colors=MUTED)

    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-026_fig2_nv.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-026_fig2_nv.svg"))
    plt.close(fig)


def fig3_retention():
    rows = load("KFE-026_retention.csv")
    labels = [r["configuration"] for r in rows]
    vals = [float(r["auc"]) for r in rows]
    cmap = {"operating": PLASMA, "fallback": GOLD, "backup": STEEL, "floor": NAVY}
    colors = [cmap[r["kind"]] for r in rows]

    fig, ax = plt.subplots(figsize=(7.6, 4.0))
    ypos = list(range(len(vals)))[::-1]
    ax.barh(ypos, vals, height=0.6, color=colors, zorder=3)
    ax.set_xlim(0.85, 1.0)
    ax.set_yticks(ypos)
    ax.set_yticklabels(labels, fontsize=8.8)
    for y, v in zip(ypos, vals):
        ax.text(v - 0.004, y, f"{v:.3f}", va="center", ha="right",
                fontsize=9, color="white", fontweight="bold")
    ax.axvline(0.95, color=PINKINK, lw=1.6, ls="--", zorder=4)
    ax.text(0.9485, 0.04, "protective floor 0.95", color=PINKINK, fontsize=8.3,
            rotation=90, va="bottom", ha="right", transform=ax.get_xaxis_transform())
    ax.set_xlabel("area under the ROC (AUC)", fontsize=9.5, color=MUTED)
    ax.set_title("Protective performance under NV degradation",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.text(0.0, -0.20,
            "Model-fusion backup (KFE-CF-SH-037) holds AUC >= 0.95 at up to 39x NV degradation.",
            fontsize=7.6, color=MUTED, transform=ax.transAxes)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-026_fig3_retention.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-026_fig3_retention.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_roc()
    fig2_nv()
    fig3_retention()
    print("KFE-026 figures regenerated into ../figures/ (png + svg).")
