#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-032 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-032_fig1_ladder.{png,svg}        from  KFE-032_ladder.csv
  Figure 2  KFE-032_fig2_port_penalty.{png,svg}  from  KFE-032_port_penalty.csv
  Figure 3  KFE-032_fig3_economy.{png,svg}       from  KFE-032_economy.csv

Brand palette only: Kronos navy, gold, plasma-pink accent. No gradients / glows / teal.
Only dependency: matplotlib.

Run:  python3 KFE-032_make_figures.py
"""
import csv, os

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
PINKDK = "#9b2f6e"
INK = "#1b2431"
MUTED = "#5a6472"


def load(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _f(x):
    return float(x) if x not in (None, "",) else None


def fig1_ladder():
    rows = load("KFE-032_ladder.csv")
    gate = [r for r in rows if r["kind"] == "gate"][0]
    rungs = [r for r in rows if r["kind"] != "gate"]
    gate_v = float(gate["value"])

    labels = [r["basis"] for r in rungs]
    fig, ax = plt.subplots(figsize=(7.6, 4.3))
    ypos = list(range(len(rungs)))[::-1]
    base = 1.0
    for y, r in zip(ypos, rungs):
        hl = r["highlight"] == "1"
        if r["kind"] == "range":
            lo, hi = float(r["low"]), float(r["high"])
            ax.barh(y, hi - lo, left=lo, height=0.52, color=GOLD, zorder=3)
            ax.text(hi + 0.004, y, f"{lo:.2f}-{hi:.2f}", va="center", fontsize=9, color=INK)
        else:
            v = float(r["value"])
            col = PLASMA if hl else STEEL
            ax.barh(y, v - base, left=base, height=0.52, color=col, zorder=3)
            ax.text(v + 0.004, y, f"{v:.3f}", va="center",
                    fontsize=9.5, color=PINKDK if hl else INK, fontweight="bold" if hl else "normal")
    ax.axvline(gate_v, color="#c0453f", lw=1.5, ls="--", zorder=4)
    ax.text(gate_v, len(rungs) - 0.35, f"self-sufficiency gate {gate_v:g}",
            color="#c0453f", fontsize=8.6, ha="center", va="bottom")
    ax.axvline(base, color="#9aa6b6", lw=1.0, ls=":", zorder=2)
    ax.text(base, -0.9, "unity", color="#6b7686", fontsize=8, ha="center")

    ax.set_yticks(ypos)
    ax.set_yticklabels(labels, fontsize=8.6)
    ax.set_xlim(0.98, 1.30)
    ax.set_xlabel("net tritium-breeding ratio", fontsize=9.5, color=MUTED)
    ax.set_title("Breeding ladder: net TBR by fidelity and recipe",
                 fontsize=11.0, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-032_fig1_ladder.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-032_fig1_ladder.svg"))
    plt.close(fig)


def fig2_port_penalty():
    rows = load("KFE-032_port_penalty.csv")
    gate = [r for r in rows if r["kind"] == "gate"][0]
    bars = [r for r in rows if r["kind"] != "gate"]
    gate_v = float(gate["tbr"])

    labels = [r["config"].replace(" (", "\n(") for r in bars]
    vals = [float(r["tbr"]) for r in bars]
    cols = []
    for r in bars:
        if r["kind"] == "reference":
            cols.append(GOLD)
        elif r["config"].startswith("single"):
            cols.append(PLASMA)
        else:
            cols.append(STEEL)

    fig, ax = plt.subplots(figsize=(7.2, 4.1))
    x = list(range(len(bars)))
    ax.bar(x, vals, width=0.6, color=cols, zorder=3)
    for i, (r, v) in enumerate(zip(bars, vals)):
        ax.text(i, v + 0.006, f"{v:.3f}", ha="center",
                fontsize=10, color=INK, fontweight="bold")
        pen = _f(r.get("penalty"))
        if pen is not None:
            ax.annotate("", xy=(i, v), xytext=(i, 1.262),
                        arrowprops=dict(arrowstyle="<->", color=PINKDK, lw=1.1))
            ax.text(i + 0.07, (v + 1.262) / 2, f"-{pen:.3f}",
                    color=PINKDK, fontsize=8.8, va="center")
    ax.axhline(gate_v, color="#c0453f", lw=1.5, ls="--", zorder=4)
    ax.text(len(bars) - 0.5, gate_v - 0.012, f"self-sufficiency gate {gate_v:g}",
            color="#c0453f", fontsize=8.6, ha="right", va="top")

    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=8.8)
    ax.set_ylim(1.0, 1.30)
    ax.set_ylabel("net tritium-breeding ratio", fontsize=9.5, color=MUTED)
    ax.set_title("The measured cost of real ports and divertor penetrations",
                 fontsize=11.3, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-032_fig2_port_penalty.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-032_fig2_port_penalty.svg"))
    plt.close(fig)


def fig3_economy():
    rows = load("KFE-032_economy.csv")
    d = {r["component"]: float(r["value"]) for r in rows}
    src = d["source neutron"]
    be = d["beryllium (n,2n) multiplication"]
    avail = d["available (M)"]
    tbr = d["tritium breeding (net TBR)"]
    loss = d["parasitic absorption + leakage"]

    fig, ax = plt.subplots(figsize=(7.0, 4.1))
    # Column A: available = source + Be (stacked). Column B: disposition = breeding + loss (stacked).
    xa, xb, w = 0, 1, 0.5
    ax.bar(xa, src, width=w, color=NAVY, zorder=3)
    ax.bar(xa, be, bottom=src, width=w, color=GOLD, zorder=3)
    ax.bar(xb, tbr, width=w, color=PLASMA, zorder=3)
    ax.bar(xb, loss, bottom=tbr, width=w, color="#9aa6b6", zorder=3)

    ax.text(xa, src / 2, f"source neutron\n{src:.3f}",
            ha="center", va="center", fontsize=9, color="#fff", fontweight="bold")
    ax.text(xa, src + be / 2, f"Be (n,2n)\n+{be:.3f}", ha="center", va="center",
            fontsize=9, color="#241a06", fontweight="bold")
    ax.text(xb, tbr / 2, f"tritium breeding\n{tbr:.3f}", ha="center", va="center",
            fontsize=9, color="#2a0a1b", fontweight="bold")
    ax.text(xb, tbr + loss / 2, f"parasitic + leakage\n{loss:g}", ha="center", va="center",
            fontsize=8.6, color="#241a06")
    for xx in (xa, xb):
        ax.text(xx, avail + 0.02, f"M = {avail:g}", ha="center", fontsize=9.5,
                color=PINKDK, fontweight="bold")
    ax.annotate("", xy=(xb - 0.28, avail), xytext=(xa + 0.28, avail),
                arrowprops=dict(arrowstyle="->", color=MUTED, lw=1.1))
    ax.text(0.5, avail + 0.09, "M  =  TBR  +  (parasitic absorption + leakage)",
            ha="center", fontsize=9, color=MUTED, style="italic")

    ax.set_xticks([xa, xb])
    ax.set_xticklabels(["available", "disposition"], fontsize=9.5)
    ax.set_ylim(0, 1.62)
    ax.set_ylabel("neutrons per source neutron", fontsize=9.5, color=MUTED)
    ax.set_title("Per-source-neutron economy (single-null): the balance closes",
                 fontsize=11.3, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-032_fig3_economy.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-032_fig3_economy.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_ladder()
    fig2_port_penalty()
    fig3_economy()
    print("KFE-032 figures regenerated into ../figures/ (png + svg).")
