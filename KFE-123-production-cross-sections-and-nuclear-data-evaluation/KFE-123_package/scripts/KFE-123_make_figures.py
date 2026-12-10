#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-123 figure generator (Dec 2026 Edition).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-123_fig1_n2n.{png,svg}      from  KFE-123_xsec_n2n_Mo100.csv
  Figure 2  KFE-123_fig2_np.{png,svg}       from  KFE-123_xsec_np_Zn67.csv
  Figure 3  KFE-123_fig3_sigma14.{png,svg}  from  KFE-123_sigma_14MeV.csv

All inputs are ENDF/B-VIII.0 evaluated data, read directly from the official NNDC
ENDF-6 files with KFE-123_endf_read.py / KFE-123_endf_build.py. A single library is
shown: the intercomparison against TENDL-2021, JEFF-3.3, JENDL-5 and IRDFF-II has not
been performed in this edition. No Kronos-specific measured cross section is used.

Legibility: inline labels sit in empty regions of each plot; Figure 3 uses horizontal
bars on a log axis so the reaction labels never overlap. constrained_layout keeps
margins clean. Brand palette only; no gradients / glows / teal; plasma-pink accent.
Only dependency: matplotlib.

Run:  python3 KFE-123_make_figures.py
"""
import csv, os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# keep SVG text as <text> (system fonts), not glyph outlines: smaller files and
# no glyph-coordinate soup (which can incidentally contain reserved substrings).
matplotlib.rcParams["svg.fonttype"] = "none"
matplotlib.rcParams["font.family"] = "DejaVu Sans"

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.normpath(os.path.join(HERE, "..", "data"))
FIG = os.path.normpath(os.path.join(HERE, "..", "figures"))

NAVY = "#12233f"
STEEL = "#1e3a6a"
GOLD = "#b8882e"
GREEN = "#2f7a44"
PLASMA = "#F24FAA"
PLASMA_INK = "#9b2f6e"
SLATE = "#6b6f78"
INK = "#1b2431"
MUTED = "#5a6472"
LINE = "#9aa6b6"


def load(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as f:
        rows = [r for r in csv.reader(f) if r and not r[0].startswith("#")]
    head, body = rows[0], rows[1:]
    return head, [dict(zip(head, r)) for r in body]


def _frame(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)


def _save(fig, stem):
    fig.savefig(os.path.join(FIG, stem + ".png"), dpi=200)
    fig.savefig(os.path.join(FIG, stem + ".svg"))
    plt.close(fig)


def _curve(name, col):
    _, rows = load(name)
    return [float(r["energy_MeV"]) for r in rows], [float(r[col]) for r in rows]


def _sigma14():
    _, rows = load("KFE-123_sigma_14MeV.csv")
    return {r["reaction"]: r for r in rows}


def fig1_n2n():
    e, mb = _curve("KFE-123_xsec_n2n_Mo100.csv", "ENDF_B_VIII_0_mb")
    b = [v / 1000.0 for v in mb]
    s14 = float(_sigma14()["100Mo(n2n)99Mo"]["sigma_14p1_mb"]) / 1000.0
    fig, ax = plt.subplots(figsize=(7.4, 4.5), constrained_layout=True)
    ax.plot(e, b, ls="-", marker="o", color=STEEL, lw=1.9, ms=3.6, zorder=3, label="ENDF/B-VIII.0 (MT16)")
    ax.axvline(14.1, color=PLASMA, lw=1.4, ls="--", zorder=2)
    ax.plot([14.1], [s14], marker="o", ms=8, color=GREEN, zorder=4)
    ax.annotate(f"{s14:.2f} b at 14.1 MeV", xy=(14.1, s14), xytext=(10.2, 1.62),
                color=GREEN, fontsize=9.0, fontweight="bold", ha="left", va="center",
                arrowprops=dict(arrowstyle="-", color=GREEN, lw=1.0))
    ax.text(14.28, 0.12, "DT fusion neutron, 14.1 MeV", color=PLASMA_INK,
            fontsize=8.6, rotation=90, va="bottom", ha="left")
    ax.set_xlabel("neutron energy, MeV", color=INK)
    ax.set_ylabel("cross section, barn", color=INK)
    ax.set_title("The (n,2n) route to molybdenum-99 peaks near the DT line\n100Mo(n,2n)99Mo, ENDF/B-VIII.0",
                 color=INK, fontsize=12, loc="left")
    ax.set_xlim(7.5, 20.5)
    ax.set_ylim(0, 1.78)
    ax.legend(frameon=False, fontsize=8.6, loc="lower right", handlelength=2.6, borderaxespad=0.6)
    _frame(ax)
    _save(fig, "KFE-123_fig1_n2n")


def fig2_np():
    e, mb = _curve("KFE-123_xsec_np_Zn67.csv", "ENDF_B_VIII_0_mb")
    s14 = float(_sigma14()["67Zn(np)67Cu"]["sigma_14p1_mb"])
    fig, ax = plt.subplots(figsize=(7.4, 4.5), constrained_layout=True)
    ax.plot(e, mb, ls="-", marker="o", color=STEEL, lw=1.9, ms=3.6, zorder=3, label="ENDF/B-VIII.0 (MT103)")
    ax.axvline(14.1, color=PLASMA, lw=1.4, ls="--", zorder=2)
    ax.plot([14.1], [s14], marker="o", ms=8, color=PLASMA_INK, zorder=4)
    ax.annotate(f"{s14:.0f} mb at 14.1 MeV", xy=(14.1, s14), xytext=(8.6, 47.0),
                color=PLASMA_INK, fontsize=9.0, fontweight="bold", ha="left", va="center",
                arrowprops=dict(arrowstyle="-", color=PLASMA_INK, lw=1.0))
    ax.text(14.28, 3.0, "DT fusion neutron, 14.1 MeV", color=PLASMA_INK,
            fontsize=8.6, rotation=90, va="bottom", ha="left")
    ax.set_xlabel("neutron energy, MeV", color=INK)
    ax.set_ylabel("cross section, mb", color=INK)
    ax.set_title("The copper-67 route: the smallest fast channel\n67Zn(n,p)67Cu, ENDF/B-VIII.0",
                 color=INK, fontsize=12, loc="left")
    ax.set_xlim(1, 20.5)
    ax.set_ylim(0, 56)
    ax.legend(frameon=False, fontsize=8.8, loc="lower right", handlelength=2.6, borderaxespad=0.6)
    _frame(ax)
    _save(fig, "KFE-123_fig2_np")


def fig3_sigma14():
    rows = list(_sigma14().values())
    # largest at the TOP: sort ascending for barh (drawn bottom-up)
    rows = sorted(rows, key=lambda r: float(r["sigma_14p1_mb"]))
    def pretty(rx):
        return rx.replace("(n2n)", "(n,2n)").replace("(np)", "(n,p)").replace("(n-alpha)", "(n,\u03b1)")

    labels = [f"{pretty(r['reaction'])}\n{r['product']}" for r in rows]
    vals = [float(r["sigma_14p1_mb"]) for r in rows]

    def colour(r):
        if r["reaction"].startswith("67Zn"):
            return PLASMA
        return {"(n2n)": STEEL, "(np)": GREEN, "(n-alpha)": SLATE}.get(r["family"], STEEL)

    colors = [colour(r) for r in rows]
    fig, ax = plt.subplots(figsize=(7.6, 4.8), constrained_layout=True)
    y = list(range(len(vals)))
    ax.barh(y, vals, color=colors, height=0.62, zorder=3)
    for i, v in enumerate(vals):
        txt = f"{v / 1000:.2f} b" if v >= 1000 else f"{v:.0f} mb"
        ax.text(v * 1.08, i, txt, va="center", ha="left", fontsize=9.0, color=INK, fontweight="bold")
    ax.set_xscale("log")
    ax.set_xlim(10, 6000)
    from matplotlib.ticker import FixedLocator, FixedFormatter, NullFormatter
    ax.xaxis.set_major_locator(FixedLocator([10, 30, 100, 300, 1000, 3000]))
    ax.xaxis.set_major_formatter(FixedFormatter(["10", "30", "100", "300", "1000", "3000"]))
    ax.xaxis.set_minor_formatter(NullFormatter())
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=8.4)
    ax.set_xlabel("ENDF/B-VIII.0 cross section at 14.1 MeV, millibarn (log scale)", color=INK)
    ax.set_title("The fast channels at the DT line, ENDF/B-VIII.0",
                 color=INK, fontsize=12, loc="left")
    from matplotlib.patches import Patch
    handles = [Patch(facecolor=STEEL, label="(n,2n)"), Patch(facecolor=GREEN, label="(n,p)"),
               Patch(facecolor=SLATE, label="(n,alpha) reference"), Patch(facecolor=PLASMA, label="copper-67 route")]
    ax.legend(handles=handles, frameon=False, fontsize=8.4, loc="lower right",
              labelspacing=0.5, borderaxespad=0.8, title="reaction family", title_fontsize=8.6)
    _frame(ax)
    ax.spines["left"].set_visible(False)
    ax.tick_params(axis="y", length=0)
    _save(fig, "KFE-123_fig3_sigma14")


def main():
    os.makedirs(FIG, exist_ok=True)
    fig1_n2n()
    fig2_np()
    fig3_sigma14()
    print("KFE-123: figures regenerated into", os.path.relpath(FIG))


if __name__ == "__main__":
    main()
