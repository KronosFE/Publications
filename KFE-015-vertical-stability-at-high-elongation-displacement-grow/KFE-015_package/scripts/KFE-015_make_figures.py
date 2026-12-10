#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-015 figure generator (Dec 2026 Edition, v2).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-015_fig1_response.{png,svg}     from  KFE-015_response.csv
  Figure 2  KFE-015_fig2_elongation.{png,svg}   from  KFE-015_elongation.csv
  Figure 3  KFE-015_fig3_vde_loads.{png,svg}    from  KFE-015_vde_loads.csv

Brand palette only: Kronos navy, steel, gold, plasma-pink accent. No gradients / glows / teal.
Only dependency: matplotlib.

Run:  python3 KFE-015_make_figures.py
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
INK = "#1b2431"
MUTED = "#5a6472"
GREY = "#9aa6b6"


def load(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def fig1_response():
    # Closed-loop modal solution Z(t) = c1 e^{s_slow t} + c2 e^{s_fast t}
    # with c1 = 8.64 mm, c2 = -3.64 mm, s_slow = -14/s, s_fast = -964/s.
    # Open-loop runaway Z(t) = 5 e^{gamma t}, gamma = 677/s. (t in seconds.)
    c1, c2 = 8.64, -3.64
    s_slow, s_fast = -14.0, -964.0
    gamma = 677.0
    seed = 5.0
    t_peak, z_peak = 3.54, 8.10

    rows = load("KFE-015_response.csv")
    pts_t = [float(r["t_ms"]) for r in rows]
    pts_z = [float(r["Z_closed_mm"]) for r in rows]

    ts = [i * 0.02 for i in range(0, 1001)]          # 0 .. 20 ms
    zc = [c1 * math.exp(s_slow * t / 1e3) + c2 * math.exp(s_fast * t / 1e3) for t in ts]
    zo = [seed * math.exp(gamma * t / 1e3) for t in ts]

    fig, ax = plt.subplots(figsize=(7.2, 3.9))
    ax.plot(ts, zc, color=PLASMA, lw=2.8, zorder=4, label="closed-loop (PD feedback on the PF coils)")
    # open-loop runaway, drawn only while on-scale, as a dashed grey curve
    zo_on = [(t, z) for t, z in zip(ts, zo) if z <= 26]
    ax.plot([t for t, _ in zo_on], [z for _, z in zo_on], color=GREY, lw=2.0,
            ls="--", zorder=3, label="open-loop (no control): runs to the wall")
    ax.plot(pts_t, pts_z, "o", ms=5, color=STEEL, zorder=5)
    # peak marker
    ax.plot([t_peak], [z_peak], "o", ms=9, color=PLASMA, zorder=6)
    ax.annotate("peak 8.1 mm (1.62x) at 3.54 ms", (t_peak, z_peak),
                textcoords="offset points", xytext=(10, 6), fontsize=9, color=INK)
    # seed marker
    ax.axhline(seed, color="#c9d2e0", lw=1.0, ls=":", zorder=1)
    ax.text(19.6, seed + 0.3, "5 mm seed", fontsize=8.5, color=MUTED, ha="right")
    ax.annotate("open loop  ->", (2.35, 24), fontsize=8.5, color="#6b7686", ha="right")

    ax.set_xlim(0, 20)
    ax.set_ylim(0, 26)
    ax.set_xlabel("Time after the disturbance  (ms)", fontsize=9.5, color=MUTED)
    ax.set_ylabel("Vertical excursion  Z  (mm)", fontsize=9.5, color=MUTED)
    ax.set_title("The vertical mode is arrested and reversed, not open",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.legend(loc="center right", fontsize=8.5, frameon=False)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-015_fig1_response.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-015_fig1_response.svg"))
    plt.close(fig)


def fig2_elongation():
    rows = load("KFE-015_elongation.csv")
    kap_c = 2.8
    ceiling = 15.0
    kap_max = 2.37

    # analytic anchored curves: gamma_tau_w = 6.44/(kap_c - kap); S = 39.2/(kap_c - kap)
    xs = [1.7 + i * 0.005 for i in range(0, 211)]        # 1.7 .. 2.75
    g = [6.44 / (kap_c - x) for x in xs]
    s = [39.2 / (kap_c - x) for x in xs]

    pts = [(float(r["kappa"]), float(r["gamma_tau_w"]), float(r["converter_MVA"]))
           for r in rows if float(r["gamma_tau_w"]) < 900]

    fig, axL = plt.subplots(figsize=(7.2, 4.0))
    axR = axL.twinx()

    axL.plot(xs, g, color=STEEL, lw=2.6, zorder=4, label="normalized growth  $\\gamma\\tau_w$")
    axR.plot(xs, s, color=GOLD, lw=2.4, ls=(0, (6, 2)), zorder=4, label="PF-converter rating  (MVA)")
    axL.plot([k for k, gg, _ in pts], [gg for _, gg, _ in pts], "o", ms=6, color=STEEL, zorder=5)

    # asymptote at kappa_c
    axL.axvline(kap_c, color=GREY, lw=1.3, ls="--", zorder=2)
    axL.text(kap_c - 0.02, 2.0, "$\\kappa_c \\approx$ 2.8\n(ideal-wall limit)", color="#6b7686",
             fontsize=8.5, ha="right", va="bottom")
    # feedback ceiling
    axL.axhline(ceiling, color=PLASMA, lw=1.4, ls="--", zorder=3)
    axL.text(1.72, ceiling + 0.4, "feedback ceiling  $\\gamma\\tau_w$ = 15", color=PLASMA, fontsize=8.5)
    # operating point and ceiling markers
    axL.plot([2.0], [8.05], "o", ms=9, color=STEEL, zorder=6)
    axL.annotate("$\\gamma\\tau_w$ = 8.05, 49 MVA\nat $\\kappa$ = 2.0", (2.0, 8.05),
                 textcoords="offset points", xytext=(9, -20), fontsize=9, color=INK)
    axL.plot([kap_max], [ceiling], "o", ms=8, color=PLASMA, zorder=6)
    axL.annotate("$\\kappa_{max} \\approx$ 2.37\n(19% headroom, 91 MVA)", (kap_max, ceiling),
                 textcoords="offset points", xytext=(-8, 10), fontsize=9, color=INK, ha="right")
    # headroom shading between operating and ceiling
    axL.axvspan(2.0, kap_max, color=PLASMA, alpha=0.08, zorder=0)

    axL.set_xlim(1.7, 2.85)
    axL.set_ylim(0, 24)
    axR.set_ylim(0, 24 * (39.2 / 6.44))      # keep the two curves co-scaled (same shape)
    axL.set_xlabel("Elongation  $\\kappa$", fontsize=9.5, color=MUTED)
    axL.set_ylabel("Open-loop vertical growth  $\\gamma\\tau_w$", fontsize=9.5, color=STEEL)
    axR.set_ylabel("PF-converter rating  (MVA)", fontsize=9.5, color=GOLD)
    axL.set_title("Elongation headroom and the super-linear actuator trade",
                  fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s_ in ("top",):
        axL.spines[s_].set_visible(False)
        axR.spines[s_].set_visible(False)
    axL.spines["left"].set_color("#c9d2e0")
    axL.spines["bottom"].set_color("#c9d2e0")
    axL.tick_params(colors=MUTED)
    axR.tick_params(colors=GOLD)
    axL.tick_params(axis="y", colors=STEEL)
    l1, lab1 = axL.get_legend_handles_labels()
    l2, lab2 = axR.get_legend_handles_labels()
    axL.legend(l1 + l2, lab1 + lab2, loc="upper left", fontsize=8.5, frameon=False)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-015_fig2_elongation.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-015_fig2_elongation.svg"))
    plt.close(fig)


def fig3_vde_loads():
    rows = load("KFE-015_vde_loads.csv")
    tcq = [float(r["tau_CQ_ms"]) for r in rows]
    fv = [float(r["F_vertical_MN"]) for r in rows]
    fs = [float(r["F_sideways_MN"]) for r in rows]
    fe = [float(r["F_eddy_MN"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.2, 3.9))
    ax.plot(tcq, fv, "-o", color=STEEL, lw=2.6, ms=6, zorder=5,
            label="vertical load $F_Z$ (halo-driven, ~23 MN)")
    ax.plot(tcq, fs, "-o", color=NAVY, lw=2.2, ms=5, zorder=4,
            label="sideways load $F_s$ (~19 MN)")
    ax.plot(tcq, fe, "-o", color=GOLD, lw=2.4, ms=6, zorder=4,
            label="eddy-current load $F_e$ ($\\propto 1/\\tau_{CQ}$)")

    ax.annotate("envelope at fast quench", (7, 23), textcoords="offset points",
                xytext=(10, 6), fontsize=9, color=INK)
    ax.text(19, 5.9, "eddy load smallest\nat slow quench", fontsize=8.5, color=MUTED,
            ha="right", va="bottom")

    ax.set_xlim(6.3, 20.2)
    ax.set_ylim(0, 27)
    ax.set_xlabel("Current-quench time  $\\tau_{CQ}$  (ms)", fontsize=9.5, color=MUTED)
    ax.set_ylabel("Peak load  (MN)", fontsize=9.5, color=MUTED)
    ax.set_title("The VDE endpoint is a bounded structural load",
                 fontsize=11, color=INK, fontweight="bold", loc="left", pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#c9d2e0")
    ax.spines["bottom"].set_color("#c9d2e0")
    ax.tick_params(colors=MUTED)
    ax.grid(axis="y", color="#e8edf4", zorder=0)
    ax.legend(loc="center right", fontsize=8.5, frameon=False)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "KFE-015_fig3_vde_loads.png"), dpi=200)
    fig.savefig(os.path.join(FIG, "KFE-015_fig3_vde_loads.svg"))
    plt.close(fig)


if __name__ == "__main__":
    fig1_response()
    fig2_elongation()
    fig3_vde_loads()
    print("KFE-015 figures regenerated into ../figures/ (png + svg).")
