#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-007 (AI & quantum computing for fusion), figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public data in ../data/, with no
network access and no proprietary inputs:

  Figure 1  the certified clamp eliminates safe-set escapes  (../data/KFE-007_cbf_clamp.csv)
  Figure 2  Tier-1 surrogates clear their acceptance bars    (../data/KFE-007_tier1_results.csv)
  Figure 3  the resource-honest quantum ladder               (../data/KFE-007_quantum_resources.csv)

Brand palette only (navy + plasma-pink accent); no gradients, glows, or teal.

Run:  python3 KFE-007_make_figures.py      ->  ../figures/KFE-007_fig*.{png,svg}
Requires: matplotlib (the CSV reads with the standard library).
"""
import csv, os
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


def fig1_clamp():
    r = rows("KFE-007_cbf_clamp.csv")
    labels, unclamped, clamped = [], [], []
    for row in r:
        n = float(row["trajectories"])
        labels.append(f'{row["case"]}\n({int(n)} traj)')
        unclamped.append(100.0 * float(row["escapes_unclamped"]) / n)
        clamped.append(100.0 * float(row["escapes_clamped"]) / n)
    y = list(range(len(r)))[::-1]
    fig, ax = plt.subplots(figsize=(7.4, 2.8))
    h = 0.34
    ax.barh([yi + h / 2 for yi in y], unclamped, color=PLASMA, height=h, zorder=3, label="unclamped")
    ax.barh([yi - h / 2 for yi in y], clamped, color=BLUE, height=h, zorder=3, label="clamped")
    for yi, u, c, row in zip(y, unclamped, clamped, r):
        ax.text(u + 1.5, yi + h / 2, f'{int(float(row["escapes_unclamped"]))}/{int(float(row["trajectories"]))}',
                va="center", fontsize=9, color=INK, weight="bold")
        ax.text(c + 1.5, yi - h / 2, f'{int(float(row["escapes_clamped"]))}/{int(float(row["trajectories"]))}',
                va="center", fontsize=9, color=BLUE, weight="bold")
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=9)
    ax.set_xlim(0, 108)
    ax.set_xlabel("Share of trajectories that leave the certified safe set (%)", fontsize=9)
    ax.set_title("Figure 1 · The certified clamp eliminates safe-set escapes", fontsize=11, color=NAVY, loc="left", weight="bold")
    ax.legend(loc="lower right", fontsize=8, frameon=False)
    ax.grid(axis="x", color=LINE, lw=0.6, zorder=0)
    ax.spines[["top", "right"]].set_visible(False)
    save(fig, "KFE-007_fig1_cbf_clamp")


def fig2_tier1():
    r = [row for row in rows("KFE-007_tier1_results.csv") if row["metric"].startswith(("held-out", "AUC", "AUROC"))]
    labels = [row["capability"] for row in r]
    vals = [float(row["value"]) for row in r]
    y = list(range(len(r)))[::-1]
    fig, ax = plt.subplots(figsize=(7.4, 2.6))
    ax.barh(y, vals, color=BLUE, height=0.54, zorder=3)
    ax.axvline(0.99, color=GOLD, lw=1.4, ls="--", zorder=4)
    ax.text(0.99, len(r) - 0.4, "R² target 0.99", color=GOLD, fontsize=8, ha="center")
    for yi, v in zip(y, vals):
        ax.text(v + 0.0015, yi, f"{v:.3f}", va="center", fontsize=9, color=INK, weight="bold")
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=10)
    ax.set_xlim(0.90, 1.005)
    ax.set_xlabel("Quality metric (R² / AUC / AUROC, higher is better)", fontsize=9)
    ax.set_title("Figure 2 · Tier-1 surrogates clear their acceptance bars", fontsize=11, color=NAVY, loc="left", weight="bold")
    ax.grid(axis="x", color=LINE, lw=0.6, zorder=0)
    ax.spines[["top", "right"]].set_visible(False)
    save(fig, "KFE-007_fig2_tier1_bars")


def fig3_quantum():
    r = [row for row in rows("KFE-007_quantum_resources.csv") if float(row["logical_qubits_high"]) > 0]
    labels = [row["problem"] for row in r]
    lo = [float(row["logical_qubits_low"]) for row in r]
    hi = [float(row["logical_qubits_high"]) for row in r]
    mid = [(a + b) / 2 for a, b in zip(lo, hi)]
    # the one near-term niche (Vlasov) is plasma-pink; the frontier problems navy
    colors = [PLASMA if "Vlasov" in lbl else BLUE for lbl in labels]
    y = list(range(len(r)))[::-1]
    fig, ax = plt.subplots(figsize=(7.4, 2.8))
    ax.barh(y, mid, color=colors, height=0.54, zorder=3)
    for yi, a, b in zip(y, lo, hi):
        if a != b:
            ax.plot([a, b], [yi, yi], color=NAVY, lw=2.0, zorder=4)
    for yi, row, a, b in zip(y, r, lo, hi):
        tag = f"{int(a)}" if a == b else f"{int(a)}–{int(b)}"
        ax.text(b + 4, yi, f'{tag} · {row["horizon"]}', va="center", fontsize=8.5, color=INK, weight="bold")
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=9)
    ax.set_xlim(0, 300)
    ax.set_xlabel("Logical qubits required (no fusion problem shows a crossover this decade)", fontsize=9)
    ax.set_title("Figure 3 · The resource-honest quantum ladder", fontsize=11, color=NAVY, loc="left", weight="bold")
    ax.grid(axis="x", color=LINE, lw=0.6, zorder=0)
    ax.spines[["top", "right"]].set_visible(False)
    save(fig, "KFE-007_fig3_quantum_ladder")


if __name__ == "__main__":
    fig1_clamp()
    fig2_tier1()
    fig3_quantum()
    print("KFE-007 figures written to", FIGS)
