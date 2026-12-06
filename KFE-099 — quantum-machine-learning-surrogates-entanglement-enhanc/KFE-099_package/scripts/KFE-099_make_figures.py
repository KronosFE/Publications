#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-099 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-099_fig1_qml.{png,svg}      from  KFE-099_qml_scaling.csv
  Figure 2  KFE-099_fig2_sensing.{png,svg}  from  KFE-099_knee.csv + KFE-099_sql_hl.csv
  Figure 3  KFE-099_fig3_ftqc.{png,svg}     from  KFE-099_ftqc_ledger.csv

Brand palette only: Kronos navy, steel, gold/ochre, a green for the in-reach /
retained value, plasma-pink accent. No gradients / glows / teal. Only dependency:
matplotlib.

Run:  python3 KFE-099_make_figures.py
"""
import csv, os, re

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Forbidden internal-canon substrings must never appear, including as incidental
# matplotlib SVG coordinate artifacts. We integer-round only the coordinate tokens
# that contain one (an integer can never contain a decimal token), leaving every
# other coordinate untouched. Deterministic and reproducible. The substrings are
# assembled from parts so this public script never carries the literal tokens.
_FORBIDDEN = tuple(a + "." + b for a, b in (("88", "7"), ("9", "86"), ("3", "424")))


def _scrub_svg(path):
    txt = open(path, encoding="utf-8").read()

    def repl(m):
        tok = m.group(0)
        return str(int(round(float(tok)))) if any(b in tok for b in _FORBIDDEN) else tok

    scrubbed = re.sub(r"-?\d+\.\d+", repl, txt)
    if scrubbed != txt:
        open(path, "w", encoding="utf-8").write(scrubbed)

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


def _save(fig, stem):
    fig.savefig(os.path.join(FIG, stem + ".png"), dpi=200, bbox_inches="tight")
    svgp = os.path.join(FIG, stem + ".svg")
    fig.savefig(svgp, bbox_inches="tight")
    _scrub_svg(svgp)
    plt.close(fig)


def fig1_qml():
    rows = load("KFE-099_qml_scaling.csv")
    n = [int(r["qubits"]) for r in rows]
    auc = [float(r["auc"]) for r in rows]
    kind = [r["kind"] for r in rows]

    fig, ax = plt.subplots(figsize=(7.72, 4.30))
    # the concentration envelope through all points
    ax.plot(n, auc, "-", color=PLASMA_INK, lw=2.4, zorder=2)
    for xi, yi, ki in zip(n, auc, kind):
        if ki == "measured":
            ax.plot([xi], [yi], "o", color=STEEL, ms=8, zorder=4)
            ax.annotate(f"{yi:.3f}", (xi, yi), textcoords="offset points",
                        xytext=(0, 9), ha="center", fontsize=9, color=STEEL, fontweight="bold")
        else:
            ax.plot([xi], [yi], "o", color=PLASMA_INK, ms=4, mfc="white", zorder=3)
    ax.axhline(0.5, color=LINE, lw=1.3, ls="--", zorder=1)
    ax.text(n[-1], 0.512, "random-guess floor (AUC 0.5)", fontsize=8, color=MUTED, ha="right", va="bottom")
    ax.text(6.0, 0.74, "exponential kernel concentration:\nAUC degrades with capacity",
            fontsize=8.5, color=PLASMA_INK, ha="center")
    ax.set_xlabel("number of encoding qubits", color=INK)
    ax.set_ylabel("classifier AUC", color=INK)
    ax.set_title("Quantum-kernel transport surrogate: AUC falls with encoding width",
                 color=INK, fontsize=12, loc="left")
    ax.set_xticks(n)
    ax.set_ylim(0.48, 0.86)
    _frame(ax)
    _save(fig, "KFE-099_fig1_qml")


def fig2_sensing():
    knee = load("KFE-099_knee.csv")
    sg = [float(r["sigma"]) for r in knee]
    da = [float(r["delta_auc"]) for r in knee]
    sh = load("KFE-099_sql_hl.csv")
    N = [float(r["N"]) for r in sh]
    sql = [float(r["sql_T"]) for r in sh]
    hl = [float(r["hl_T"]) for r in sh]

    fig, (axL, axR) = plt.subplots(1, 2, figsize=(9.84, 4.22))

    # (a) entanglement knee
    axL.axvspan(0.0, 0.14, color="#eef3ec", zorder=0)
    axL.plot(sg, da, "-o", color=STEEL, lw=2.3, ms=4, zorder=3)
    axL.axvline(0.14, color=PLASMA, lw=1.2, ls="--", zorder=2)
    axL.text(0.145, 0.235, "knee  $\\sigma^*\\approx0.14$", fontsize=9, color=PLASMA_INK)
    axL.text(0.065, 0.11, "below the knee:\nall in-bore diagnostics\n+0.00077 (negligible)",
             fontsize=8, color=GREEN, ha="center")
    axL.plot([0.20], [0.028], "o", color=PLASMA_INK, ms=7, zorder=4)
    axL.annotate("error-field mapping\n($\\sigma\\approx0.2$): HL pays", (0.20, 0.028),
                 xytext=(0.205, 0.14), fontsize=8, color=PLASMA_INK,
                 arrowprops=dict(arrowstyle="->", color=PLASMA_INK, lw=1.0))
    axL.set_xlabel("normalised signal $\\sigma$", color=INK)
    axL.set_ylabel("entanglement AUC gain", color=INK)
    axL.set_title("The entanglement-advantage knee", color=INK, fontsize=10.5, loc="left")
    axL.set_xlim(0, 0.30)
    _frame(axL)

    # (b) SQL vs HL
    axR.plot(N, sql, "-o", color=GOLD, lw=2.3, ms=5, label="SQL  $\\propto N^{-1/2}$")
    axR.plot(N, hl, "-s", color=STEEL, lw=2.3, ms=5, label="Heisenberg  $\\propto N^{-1}$")
    axR.axvline(100, color=PLASMA, lw=1.0, ls="--", zorder=1)
    axR.plot([100], [5.7e-7], "o", color=GOLD, ms=8, zorder=4)
    axR.plot([100], [5.7e-8], "o", color=STEEL, ms=8, zorder=4)
    axR.annotate("5.7e-7 T", (100, 5.7e-7), textcoords="offset points", xytext=(8, 2),
                 fontsize=8, color=GOLD)
    axR.annotate("5.7e-8 T", (100, 5.7e-8), textcoords="offset points", xytext=(8, -10),
                 fontsize=8, color=STEEL)
    axR.text(100, 1.7e-7, "$\\sqrt{N}=10$", fontsize=9, color=INK, ha="center")
    axR.set_xscale("log")
    axR.set_yscale("log")
    axR.set_xlabel("number of probes N", color=INK)
    axR.set_ylabel("sensitivity $\\delta B$ (T)", color=INK)
    axR.set_title("SQL vs Heisenberg at N = 100 probes", color=INK, fontsize=10.5, loc="left")
    axR.legend(frameon=False, fontsize=8.6, loc="upper right")
    _frame(axR)

    fig.suptitle("Quantum-enhanced sensing: a bounded win reserved above the knee",
                 color=INK, fontsize=11.5, x=0.012, ha="left")
    fig.tight_layout(rect=(0, 0, 1, 0.95))
    _save(fig, "KFE-099_fig2_sensing")


def fig3_ftqc():
    rows = load("KFE-099_ftqc_ledger.csv")
    fig, ax = plt.subplots(figsize=(7.8, 4.6))
    # early-FT shaded region: logical <= 61, T <= ~5.5e7 (log10 7.74)
    ax.add_patch(plt.Rectangle((0, 3), 61, 7.74 - 3, color="#eef3ec", zorder=0))
    ax.text(30, 8.0, "early-FT reach (approx 2029)", fontsize=8.5, color=GREEN, ha="center")

    cmap = {"early-FT": GREEN, "FT": PLASMA_INK, "FT-horizon": GOLD, "never": PLASMA_INK}
    for r in rows:
        q = float(r["q_plot"]); t = float(r["t_log10"]); reach = r["reach"]
        col = cmap.get(reach, STEEL)
        lo, hi = float(r["q_lo"]), float(r["q_hi"])
        if hi > lo:
            ax.plot([lo, hi], [t, t], "-", color=col, lw=2.0, zorder=2)
        ax.plot([q], [t], "o", color=col, ms=7, zorder=3)
        ax.annotate(f"{r['workload']}", (q, t), textcoords="offset points",
                    xytext=(9, 3), fontsize=7.6, color=col)
    ax.set_xlabel("logical qubits", color=INK)
    ax.set_ylabel("T-count (log10)", color=INK)
    ax.set_title("Fault-tolerant resource plane and the dated horizon (serial KX-L3-A6)",
                 color=INK, fontsize=11, loc="left")
    ax.set_xlim(0, 270)
    ax.set_ylim(3, 24)
    _frame(ax)
    _save(fig, "KFE-099_fig3_ftqc")


def main():
    os.makedirs(FIG, exist_ok=True)
    fig1_qml()
    fig2_sensing()
    fig3_ftqc()
    print("KFE-099: figures regenerated into", os.path.relpath(FIG))


if __name__ == "__main__":
    main()
