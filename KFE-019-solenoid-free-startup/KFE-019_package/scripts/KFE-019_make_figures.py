#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-019 (breeder solenoid-free startup & disruption-free ramp, canonical 2.12),
figure generator for the Dec 2026 Edition data package.

Regenerates the three package figures from the frozen public-canon CSVs in ../data/,
in the Kronos brand palette (navy/gold ground, plasma-pink the single accent; no
gradients, glows, or teal). Each figure is written as both PNG (share/preview) and
SVG (vector). The paper's live inline figures are hand-built SVG in the HTML; these
are the archival, regenerable copies.

Usage:  python3 KFE-019_make_figures.py
Only dependency: matplotlib. CSVs read with the standard library.
"""
import csv, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.normpath(os.path.join(HERE, "..", "data"))
FIGS = os.path.normpath(os.path.join(HERE, "..", "figures"))
os.makedirs(FIGS, exist_ok=True)

NAVY = "#12233f"; GOLD = "#b8882e"; LIGHTGOLD = "#e8c476"
PLASMA = "#F24FAA"; MUTED = "#5a6472"; LINE = "#d9dce2"; WASH = "#f7f6f2"

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Verdana", "Arial", "DejaVu Sans"],
    "font.size": 10, "axes.edgecolor": MUTED, "axes.labelcolor": NAVY,
    "xtick.color": MUTED, "ytick.color": MUTED, "text.color": NAVY,
    "axes.linewidth": 0.9, "figure.dpi": 140,
})


def _read(name):
    with open(os.path.join(DATA, name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _save(fig, stem):
    for ext in ("png", "svg"):
        fig.savefig(os.path.join(FIGS, f"{stem}.{ext}"), bbox_inches="tight",
                    facecolor="white")
    plt.close(fig)
    print(f"  wrote {stem}.png / .svg")


def fig1_flux_budget():
    """Volt-second budget: the inductive partition against the register and Ejima anchors."""
    fig, ax = plt.subplots(figsize=(6.2, 3.7))
    # stacked inductive partition
    ax.bar(0, 14.5, width=0.52, color=NAVY, label="external inductive 14.5 Wb")
    ax.bar(0, 5.8, bottom=14.5, width=0.52, color=GOLD, label="internal inductive 5.8 Wb")
    ax.text(0, 20.3 + 0.5, "20.3 Wb", ha="center", va="bottom", fontweight="bold", color=NAVY)
    # resistive (Ejima) carried by the beams
    ax.bar(1, 5.8, width=0.52, color=PLASMA, alpha=0.85, label="resistive (Ejima) 5.8 Wb")
    ax.text(1, 5.8 + 0.5, "5.8 Wb", ha="center", va="bottom", fontweight="bold", color="#9b2f6e")
    # reference lines: register anchor ~20 Wb and the Ejima empirical cross-check 19.3 Wb
    ax.axhline(20.0, color=NAVY, lw=1.1, ls=(0, (5, 3)))
    ax.text(1.65, 20.0, "register Psi_p ~ 20 Wb", ha="right", va="bottom", fontsize=8.5, color=NAVY)
    ax.axhline(19.3, color=MUTED, lw=1.1, ls=(0, (2, 2)))
    ax.text(1.65, 19.3, "Ejima rule 19.3 Wb", ha="right", va="top", fontsize=8.5, color=MUTED)
    ax.set_xticks([0, 1]); ax.set_xticklabels(["inductive total", "resistive (beams)"])
    ax.set_ylabel("poloidal flux  (Wb)"); ax.set_ylim(0, 24)
    ax.set_title("Solenoid-free volt-second budget at 9.66 MA", fontsize=11, color=NAVY, loc="left")
    ax.legend(frameon=False, fontsize=8, loc="upper center", bbox_to_anchor=(0.32, 1.0))
    ax.spines[["top", "right"]].set_visible(False)
    _save(fig, "KFE-019_fig1_flux_budget")


def fig2_current_build():
    """Non-inductive current build to the 9.66 MA flat-top, with the loop voltage."""
    rows = _read("KFE-019_ramp_trajectory.csv")
    t = [float(r["t_s"]) for r in rows]
    ip = [float(r["Ip_MA"]) for r in rows]
    icd = [float(r["ICD_MA"]) for r in rows]
    ibs = [float(r["Ibs_MA"]) for r in rows]
    vl = [float(r["Vloop_V"]) for r in rows]

    fig, ax = plt.subplots(figsize=(6.4, 3.8))
    ax.plot(t, ip, color=NAVY, lw=2.6, label="$I_p$ (total)")
    ax.plot(t, icd, color=GOLD, lw=1.8, ls=(0, (5, 2)), label="driven (NBCD, ceiling 8.16 MA)")
    ax.plot(t, ibs, color=PLASMA, lw=1.8, label="bootstrap ($f_{bs}$ 0.155)")
    ax.axhline(9.66, color=MUTED, lw=1.0, ls=(0, (1, 2)))
    ax.text(90, 9.66, "flat-top 9.66 MA", ha="right", va="bottom", fontsize=8.5, color=MUTED)
    # 95%-in-42 s marker
    ax.scatter([42], [9.18], s=34, color=NAVY, zorder=5)
    ax.annotate("95% in 42 s\n(0.22 MA/s)", (42, 9.18), (46, 6.6), fontsize=8.5, color=NAVY,
                arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.8))
    ax.set_xlabel("time  (s)"); ax.set_ylabel("current  (MA)")
    ax.set_xlim(0, 92); ax.set_ylim(0, 10.6)
    ax.set_title("Non-inductive current build (reduced current-diffusion model)",
                 fontsize=10.5, color=NAVY, loc="left")

    ax2 = ax.twinx()
    ax2.plot(t, vl, color="#9aa3ad", lw=1.3, ls=(0, (3, 2)))
    ax2.set_ylabel("loop voltage  (V)", color="#6b7686"); ax2.set_ylim(0, 2.0)
    ax2.tick_params(axis="y", colors="#6b7686")
    ax2.axhline(1.4, color="#9aa3ad", lw=0.8, ls=(0, (1, 2)))
    ax2.text(2, 1.44, "$V_\\ell<1.4$ V", fontsize=8, color="#6b7686")
    ax.legend(frameon=False, fontsize=8, loc="center right")
    ax.spines[["top"]].set_visible(False); ax2.spines[["top"]].set_visible(False)
    _save(fig, "KFE-019_fig2_current_build")


def fig3_runaway_precursor():
    """Precursor lead times against the 30 ms SPI requirement."""
    rows = [r for r in _read("KFE-019_runaway_precursor.csv") if r["role"] != "requirement"]
    rows = sorted(rows, key=lambda r: float(r["lead_ms"]))
    labels = [r["channel"] for r in rows]
    leads = [float(r["lead_ms"]) for r in rows]
    colors = [PLASMA if r["clears_spi"] == "no" else NAVY for r in rows]

    fig, ax = plt.subplots(figsize=(6.4, 3.3))
    y = range(len(rows))
    ax.barh(list(y), leads, color=colors, height=0.56)
    for yi, v in zip(y, leads):
        ax.text(v + 0.8, yi, f"{v:g} ms", va="center", fontsize=9, fontweight="bold",
                color=NAVY if v >= 30 else "#9b2f6e")
    ax.axvline(30, color=GOLD, lw=2.0)
    ax.text(30, len(rows) - 0.35, "SPI requirement 30 ms", color=GOLD, fontsize=8.5,
            ha="center", va="bottom", fontweight="bold")
    ax.set_yticks(list(y)); ax.set_yticklabels(labels, fontsize=8.5)
    ax.set_xlabel("warning lead  (ms)"); ax.set_xlim(0, 52)
    ax.set_title("Runaway precursor lead vs the always-armed SPI requirement",
                 fontsize=10.5, color=NAVY, loc="left")
    ax.legend(handles=[Patch(color=NAVY, label="clears requirement (trigger)"),
                       Patch(color=PLASMA, label="below requirement (corroborating)")],
              frameon=False, fontsize=8, loc="lower right")
    ax.spines[["top", "right"]].set_visible(False)
    _save(fig, "KFE-019_fig3_runaway_precursor")


if __name__ == "__main__":
    print("KFE-019: regenerating package figures from ../data/ ...")
    fig1_flux_budget()
    fig2_current_build()
    fig3_runaway_precursor()
    print("done.")
