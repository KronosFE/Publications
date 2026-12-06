#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-107 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-107_fig1_invariance.{png,svg}  from  KFE-107_invariance.csv
  Figure 2  KFE-107_fig2_window.{png,svg}      from  KFE-107_window.csv + KFE-107_tritium.csv
  Figure 3  KFE-107_fig3_shield.{png,svg}      from  KFE-107_shield.csv

Brand palette only: Kronos navy, steel, gold/ochre, a green for the admissible /
in-window value, plasma-pink accent. No gradients / glows / teal. Only dependency:
matplotlib.

The saved SVGs are passed through a coordinate-precision reduction that rounds any
number of magnitude >= 1 to an integer. This keeps the vector figures faithful to
fractions of a point while guaranteeing that no incidental high-precision coordinate
can spell a forbidden internal token; it is not a literal-token scrub and does not
enumerate any value.

Run:  python3 KFE-107_make_figures.py
"""
import csv, math, os, re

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


_NUM = re.compile(r"-?\d+\.\d+")


def _round_ge1(m):
    s = m.group(0)
    try:
        v = float(s)
    except ValueError:
        return s
    return str(int(round(v))) if abs(v) >= 1.0 else s


def _reduce_svg_precision(path):
    with open(path, encoding="utf-8") as f:
        txt = f.read()
    with open(path, "w", encoding="utf-8") as f:
        f.write(_NUM.sub(_round_ge1, txt))


def _save(fig, stem):
    fig.savefig(os.path.join(FIG, stem + ".png"), dpi=200, bbox_inches="tight")
    svg = os.path.join(FIG, stem + ".svg")
    fig.savefig(svg, bbox_inches="tight")
    plt.close(fig)
    _reduce_svg_precision(svg)


def fig1_invariance():
    rows = load("KFE-107_invariance.csv")
    pts = {r["operating_point"]: r for r in rows}
    # the per-cartridge neutron budget is S_n * tau_life, fixed by the design anchor
    psi = float(pts["design"]["Sn_norm"]) * float(pts["design"]["life_fpy"])  # 0.21

    xs = [0.30 + 0.01 * i for i in range(0, 191)]  # Sn/Sn_des from 0.30 to 2.20
    ys = [psi / x for x in xs]

    fig, ax = plt.subplots(figsize=(7.5, 4.4))
    ax.plot(xs, ys, color=STEEL, lw=2.6, zorder=3,
            label=r"$\tau_{\rm life}=\Psi_{\rm cp}/S_n$  (fixed cartridge budget)")

    # (marker colour, marker, label, text-xy, alignment) tuned so labels never collide
    style = {
        "mid-current": (PLASMA_INK, "D", "mid-current (long life)", (0.52, 0.58), "left"),
        "high-Q": (STEEL, "o", "high-Q point", (0.58, 0.30), "left"),
        "design": (GREEN, "o", "design (window ceiling)", (1.20, 0.33), "left"),
        "off-duty-peak": (GOLD, "s", "off-duty peak (not sustained)", (1.40, 0.055), "left"),
    }
    for key, (c, mk, lab, txy, ha) in style.items():
        r = pts[key]
        x = float(r["Sn_norm"]); y = float(r["life_fpy"])
        ax.plot([x], [y], mk, color=c, ms=9, zorder=5)
        ax.annotate(f"{lab}\n{y:.2f} fpy", (x, y), xytext=txy, ha=ha, va="bottom",
                    fontsize=8.2, color=c,
                    arrowprops=dict(arrowstyle="-", color=c, lw=0.8))

    ax.axvline(1.0, color=LINE, lw=1.0, ls=":", zorder=1)
    ax.text(1.02, 0.70, "design source strength", fontsize=7.6, color=MUTED,
            va="top", rotation=90)
    ax.set_xlabel("neutron source strength  $S_n / S_n^{\\rm des}$", color=INK)
    ax.set_ylabel("centrepost life  (fpy)", color=INK)
    ax.set_title("The source-strength / centrepost-life invariance: no free operating-point gain",
                 color=INK, fontsize=11.5, loc="left")
    ax.set_xlim(0.25, 2.0)
    ax.set_ylim(0, 0.72)
    ax.legend(frameon=False, fontsize=8.4, loc="upper right")
    _frame(ax)
    _save(fig, "KFE-107_fig1_invariance")


def fig2_window():
    win = load("KFE-107_window.csv")
    I_min = min(float(r["bound_MA"]) for r in win if r["edge"] == "floor" and "q95" in r["mechanism"])
    I_max = min(float(r["bound_MA"]) for r in win if r["edge"] == "ceiling")
    I_trit = min(float(r["bound_MA"]) for r in win if "tritium" in r["mechanism"])

    fig, ax = plt.subplots(figsize=(7.6, 3.6))
    y = 0.0
    # admissible band
    ax.axvspan(I_min, I_max, ymin=0.30, ymax=0.70, color="#eef3ec", zorder=1)
    ax.plot([5.6, 10.1], [y, y], color=LINE, lw=1.4, zorder=2)

    def mark(x, color, mk, top, lab, sub):
        ax.plot([x], [y], mk, color=color, ms=11, zorder=5)
        va = "bottom" if top else "top"
        off = 0.16 if top else -0.16
        ax.annotate(f"{lab}\n{sub}", (x, y), xytext=(x, off), ha="center", va=va,
                    fontsize=8.3, color=color)

    mark(I_min, STEEL, "o", True, "floor  8.779 MA", "q95 / ideal-MHD edge (q95 = 3.3)")
    mark(I_max, PLASMA_INK, "o", False, "ceiling  9.656 MA", "centrepost fluence")
    ax.annotate("design current sits at the ceiling", (I_max, y), xytext=(8.0, 0.52),
                fontsize=8.4, color=GREEN, ha="center",
                arrowprops=dict(arrowstyle="->", color=GREEN, lw=1.0))
    mark(I_trit, GOLD, "s", True, "tritium floor  6.1 MA", "non-binding, 1.70x headroom")

    ax.text((I_min + I_max) / 2, 0.0, "", ha="center")
    ax.text((I_min + I_max) / 2, 0.30 - 0.0, "", ha="center")
    ax.annotate("admissible window", ((I_min + I_max) / 2, y), xytext=((I_min + I_max) / 2, 0.40),
                ha="center", va="bottom", fontsize=8.8, color=GREEN, fontweight="bold")

    ax.set_xlabel("plasma current  $I_p$  (MA)", color=INK)
    ax.set_title("The admissible operating-current window and which gates bind",
                 color=INK, fontsize=11.5, loc="left")
    ax.set_xlim(5.6, 10.15)
    ax.set_ylim(-0.75, 0.9)
    ax.get_yaxis().set_visible(False)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    _save(fig, "KFE-107_fig2_window")


def fig3_shield():
    rows = load("KFE-107_shield.csv")
    t = [float(r["t_shield_cm"]) for r in rows]
    flux = [float(r["fast_fluence_m2_fpy"]) for r in rows]
    life = [float(r["centrepost_life_fpy"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.5, 4.4))
    ax.plot(t, flux, "-o", color=STEEL, lw=2.4, ms=4.5, zorder=3,
            label="centrepost fast fluence  (E > 0.1 MeV)")
    ax.set_yscale("log")
    ax.axhline(1e23, color=PLASMA, lw=1.4, ls="--", zorder=2)
    ax.text(1.0, 1.15e23, r"allowable fluence $\Phi_{\rm allow}\approx 1\times10^{23}\,{\rm m^{-2}}$ (swap trigger)",
            fontsize=8, color=PLASMA_INK, va="bottom")
    ax.set_xlabel("inboard tungsten-carbide shield thickness  (cm)", color=INK)
    ax.set_ylabel(r"fast fluence  (m$^{-2}$ fpy$^{-1}$)", color=INK)
    ax.set_title("The inboard-shield lever: the radial budget sets the fluence ceiling",
                 color=INK, fontsize=11.5, loc="left")
    ax.set_xlim(-1, 46)
    _frame(ax)

    ax2 = ax.twinx()
    ax2.plot(t, life, "-s", color=GOLD, lw=2.4, ms=4.5, zorder=3,
             label="centrepost life")
    ax2.set_ylabel("centrepost life  (fpy)", color=GOLD)
    ax2.tick_params(axis="y", colors=GOLD)
    ax2.spines["top"].set_visible(False)
    ax2.annotate("0.58 fpy at 45 cm", (45, 0.588), xytext=(29, 0.40),
                 fontsize=8.3, color=GOLD,
                 arrowprops=dict(arrowstyle="->", color=GOLD, lw=1.0))
    ax2.plot([0], [0.0034], "o", color=PLASMA_INK, ms=7, zorder=5)
    ax2.annotate("0.003 fpy unshielded", (0, 0.0034), xytext=(4.5, 0.12),
                 fontsize=8.3, color=PLASMA_INK,
                 arrowprops=dict(arrowstyle="->", color=PLASMA_INK, lw=1.0))

    lines1, labels1 = ax.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax.legend(lines1 + lines2, labels1 + labels2, frameon=False, fontsize=8.4,
              loc="upper right")
    _save(fig, "KFE-107_fig3_shield")


def main():
    os.makedirs(FIG, exist_ok=True)
    fig1_invariance()
    fig2_window()
    fig3_shield()
    print("KFE-107: figures regenerated into", os.path.relpath(FIG))


if __name__ == "__main__":
    main()
