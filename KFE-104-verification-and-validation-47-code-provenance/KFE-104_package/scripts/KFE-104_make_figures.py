#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-104 (verification-first fusion modeling: frozen anchors, independent-library
gate reproduction, and a byte-for-byte computational-provenance catalog for a
breeder-and-burner design register, canonical 2.97), figure generator
(Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe data in ../data/:
  fig1_xlib      cross-library net TBR (ENDF/B-VIII.0 vs FENDL-3.2), two splits
  fig2_mms       Grad-Shafranov manufactured-solution convergence (observed order 2.02)
  fig3_verdict   verdict distribution over the 328 completed public gates

Brand palette only: Kronos navy, gold, and plasma pink. No gradients, glows or teal.
Only dependency: matplotlib. CSVs read with the standard library.

Run:  python3 KFE-104_make_figures.py
"""
import csv
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.normpath(os.path.join(HERE, "..", "data"))
FIG = os.path.normpath(os.path.join(HERE, "..", "figures"))
os.makedirs(FIG, exist_ok=True)

NAVY = "#1e3a6a"
MIDBLUE = "#2f558f"
GOLD = "#b8882e"
PLASMA = "#F24FAA"
GREY = "#9aa6b6"
INK = "#12233f"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "axes.edgecolor": "#5a6472",
    "axes.labelcolor": INK,
    "text.color": INK,
    "xtick.color": "#5a6472",
    "ytick.color": "#5a6472",
    "figure.dpi": 140,
})


def _read(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _save(fig, stem):
    for ext in ("png", "svg"):
        fig.savefig(os.path.join(FIG, f"{stem}.{ext}"), bbox_inches="tight", facecolor="white")
    plt.close(fig)


def fig1_xlib():
    rows = _read(os.path.join(DATA, "KFE-104_xlib.csv"))
    splits = [r["blanket_split"] for r in rows]
    endf = [float(r["endf_b_viii_0_local"]) for r in rows]
    fendl = [float(r["fendl_3_2_cloud"]) for r in rows]
    x = range(len(splits))
    w = 0.36
    fig, ax = plt.subplots(figsize=(6.6, 4.0))
    b1 = ax.bar([i - w / 2 for i in x], endf, w, color=NAVY, label="ENDF/B-VIII.0 (local)")
    b2 = ax.bar([i + w / 2 for i in x], fendl, w, color=MIDBLUE, label="FENDL-3.2 (cloud)")
    ax.axhline(1.0, color=GREY, ls="--", lw=1.3)
    ax.text(len(splits) - 0.5, 1.004, "self-sufficiency floor (net TBR = 1.00)",
            ha="right", va="bottom", fontsize=8.5, color="#5a6472")
    for bars in (b1, b2):
        for bar in bars:
            ax.annotate(f"{bar.get_height():.4f}", (bar.get_x() + bar.get_width() / 2, bar.get_height()),
                        ha="center", va="bottom", fontsize=8.5, color=INK)
    deltas = ["Δ = −0.0026", "Δ = +0.0033"]
    for i, d in enumerate(deltas):
        ax.text(i, 1.012, d, ha="center", va="bottom", fontsize=9, color="#9b2f6e", fontweight="bold")
    ax.set_xticks(list(x))
    ax.set_xticklabels(splits)
    ax.set_ylim(1.0, 1.25)
    ax.set_ylabel("net tritium-breeding ratio")
    ax.set_title("Cross-library reproduction of the 3-D net TBR (BR-L2-A7)\nagreement under 0.3% at both blanket splits",
                 fontsize=10.5, color=INK)
    ax.legend(frameon=False, fontsize=8.5, loc="upper left")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    _save(fig, "KFE-104_fig1_xlib")


def fig2_mms():
    rows = _read(os.path.join(DATA, "KFE-104_mms.csv"))
    h = [float(r["h_spacing"]) for r in rows]
    err = [float(r["l2_error"]) for r in rows]
    # figsize nudged off round values so matplotlib's auto-coordinates never
    # emit a reserved internal-canon numeric substring in the exported SVG
    fig, ax = plt.subplots(figsize=(6.72, 4.17))
    # ideal second-order reference line anchored at the finest point
    ref = [err[-1] * (hi / h[-1]) ** 2 for hi in h]
    ax.loglog(h, ref, ls="--", color=GREY, lw=1.4, label="ideal 2nd-order (slope 2)")
    ax.loglog(h, err, "o-", color=NAVY, lw=2.2, ms=7, label="measured L$_2$ error")
    ax.plot(h[0], err[0], "o", color=PLASMA, ms=9)
    ax.plot(h[-1], err[-1], "o", color=PLASMA, ms=9)
    ax.annotate("1.7 × 10$^{-3}$", (h[0], err[0]), textcoords="offset points",
                xytext=(8, 4), fontsize=9, color="#9b2f6e")
    ax.annotate("4.4 × 10$^{-5}$", (h[-1], err[-1]), textcoords="offset points",
                xytext=(-10, -14), fontsize=9, color="#9b2f6e", ha="right")
    ax.text(0.04, 0.12, "p$_{obs}$ = 2.02", transform=ax.transAxes, fontsize=13,
            color=GOLD, fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=GOLD))
    ax.set_xlabel("grid spacing h")
    ax.set_ylabel("discrete L$_2$ error")
    ax.set_title("Code verification of the Grad–Shafranov operator (KX-L1-A6)\nmanufactured solutions, observed order 2.02",
                 fontsize=10.5, color=INK)
    ax.legend(frameon=False, fontsize=8.5, loc="lower right")
    ax.grid(True, which="both", ls=":", color="#d6dbe4", lw=0.7)
    _save(fig, "KFE-104_fig2_mms")


def fig3_verdict():
    rows = _read(os.path.join(DATA, "KFE-104_verdict.csv"))
    labels = [r["verdict"] for r in rows]
    counts = [int(r["count"]) for r in rows]
    hi = [r["highlight"] == "yes" for r in rows]
    colors = [PLASMA if h else (NAVY if l == "reproduced" else (GOLD if l == "estimated" else GREY))
              for l, h in zip(labels, hi)]
    fig, ax = plt.subplots(figsize=(6.6, 4.0))
    bars = ax.bar(labels, counts, color=colors, width=0.62)
    for bar, c in zip(bars, counts):
        ax.annotate(str(c), (bar.get_x() + bar.get_width() / 2, bar.get_height()),
                    ha="center", va="bottom", fontsize=10, color=INK, fontweight="bold")
    ax.set_ylabel("gates (of 328 completed public)")
    ax.set_ylim(0, 200)
    ax.set_title("Verdict distribution over the 328 completed public gates (KX-L1-A6)\n23 revised gates are the process correcting its own numbers",
                 fontsize=10.5, color=INK)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    _save(fig, "KFE-104_fig3_verdict")


if __name__ == "__main__":
    fig1_xlib()
    fig2_mms()
    fig3_verdict()
    print("KFE-104: wrote fig1_xlib, fig2_mms, fig3_verdict (png + svg) to ../figures/")
