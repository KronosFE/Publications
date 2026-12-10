#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-122 figure generator (Dec 2026 Edition).

Regenerates the three package figures from the public-safe CSVs in ../data/:
  Figure 1  KFE-122_fig1_xsec.{png,svg}     from  KFE-122_xsec.csv
  Figure 2  KFE-122_fig2_routes.{png,svg}   from  KFE-122_routes.csv
  Figure 3  KFE-122_fig3_buildup.{png,svg}  from  KFE-122_buildup.csv

All inputs are established public nuclear data (ENDF/B-VIII.0, IRDFF-II, the Atlas
of Neutron Resonances, and the NNDC/DDEP decay evaluations) or a clearly-labelled
conceptual estimate from those public cross sections. No Kronos-specific measured
yield is used. The central honest point, visible in Figure 1, is the inverse of
the fast-reaction isotope case: 59Co(n,gamma)60Co is a thermal-capture reaction,
large at thermal energy and small at 14 MeV, so the route needs a moderated field.

Brand palette only: Kronos navy, steel, gold/ochre, a green for the headline value,
plasma-pink accent. No gradients / glows / teal. Only dependency: matplotlib.

Run:  python3 KFE-122_make_figures.py
"""
import csv, os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# keep SVG text as <text> (system fonts), not glyph outlines: smaller files and
# no glyph-coordinate soup (which can incidentally contain reserved substrings).
matplotlib.rcParams["svg.fonttype"] = "none"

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

SA_CEILING = 1130.0   # carrier-free specific activity ceiling, Ci/g (public; from lambda and mass)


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
    fig.savefig(os.path.join(FIG, stem + ".svg"), bbox_inches="tight")
    plt.close(fig)


def fig1_xsec():
    rows = load("KFE-122_xsec.csv")
    e = [float(r["energy_eV"]) for r in rows]
    s = [float(r["sigma_barn"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.60, 4.40))
    ax.plot(e, s, "-o", color=STEEL, lw=2.3, ms=4.5, zorder=3,
            label="59Co(n,gamma)60Co (ENDF/B-VIII.0; Mughabghab)")
    # moderated / thermal band (thermal up to about 1 keV)
    ax.axvspan(0.01, 1e3, color="#eef3ec", zorder=0)
    ax.text(0.03, 0.0016, "moderated / thermal field\nwhere the route works",
            color=GREEN, fontsize=8.4, va="bottom", ha="left")
    # DT fusion neutron line, near the bottom of the curve
    ax.axvline(14.1e6, color=PLASMA, lw=1.4, ls="--", zorder=2)
    ax.text(9.0e6, 0.02, "DT fusion neutron\n14.1 MeV", color=PLASMA_INK,
            fontsize=8.6, va="bottom", ha="right")
    # thermal point (headline value) and the 14 MeV point (the honest contrast)
    ax.plot([0.0253], [37.2], "o", color=GREEN, ms=8, zorder=4)
    ax.text(0.055, 37.2, "thermal about 37.2 b", color=GREEN, fontsize=8.8, va="center", ha="left")
    ax.plot([14.1e6], [0.0012], "o", color=PLASMA_INK, ms=8, zorder=4)
    ax.text(7.0e6, 0.0030, "about 1 mb\nat 14 MeV", color=PLASMA_INK, fontsize=8.6,
            va="center", ha="right")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("neutron energy, eV (log)", color=INK)
    ax.set_ylabel("cross section, barn (log)", color=INK)
    ax.set_title("A capture reaction that is strongest where the fusion neutron is not",
                 color=INK, fontsize=12, loc="left")
    ax.set_xlim(0.01, 3e7)
    ax.set_ylim(5e-4, 1e2)
    ax.legend(frameon=False, fontsize=8.6, loc="upper right")
    _frame(ax)
    _save(fig, "KFE-122_fig1_xsec")


def fig2_routes():
    rows = [r for r in load("KFE-122_routes.csv") if r["thermal_sigma_b"].strip("-").strip()]
    # the capture-made industrial routes carry a thermal cross section; the fission
    # product Cs-137 (a '-' row) is annotated, not barred.
    names, vals = [], []
    for r in rows:
        try:
            v = float(r["thermal_sigma_b"])
        except ValueError:
            continue
        names.append(r["product"])
        vals.append(v)
    order = sorted(range(len(vals)), key=lambda i: vals[i], reverse=True)
    names = [names[i] for i in order]
    vals = [vals[i] for i in order]
    colors = [GREEN if n == "Co-60" else STEEL for n in names]
    react = {"Co-60": "59Co(n,g)60Co", "Ir-192": "191Ir(n,g)192Ir",
             "Tm-170": "169Tm(n,g)170Tm", "Se-75": "74Se(n,g)75Se"}

    fig, ax = plt.subplots(figsize=(7.60, 4.50))
    x = range(len(vals))
    ax.bar(x, vals, color=colors, width=0.62, zorder=3)
    for i, v in enumerate(vals):
        ax.text(i, v * 1.10, f"{v:g} b", ha="center", va="bottom",
                fontsize=9.0, color=INK, fontweight="bold")
    ax.set_xticks(list(x))
    ax.set_xticklabels([f"{n}\n{react.get(n, '')}" for n in names], fontsize=8.4)
    ax.set_yscale("log")
    ax.set_ylabel("thermal (n,gamma) cross section, barn (log)", color=INK)
    ax.set_title("Capture-made industrial radionuclides a moderated field could drive",
                 color=INK, fontsize=11.6, loc="left")
    ax.set_ylim(10, 3000)
    ax.annotate("Cs-137 (0.662 MeV) is a fission product, not a capture\n"
                "product: a fission-free fusion source cannot make it",
                (0.98, 0.97), xycoords="axes fraction", fontsize=7.8, color=MUTED,
                va="top", ha="right")
    _frame(ax)
    _save(fig, "KFE-122_fig2_routes")


def fig3_buildup():
    rows = [r for r in load("KFE-122_buildup.csv") if float(r["time_yr"]) > 0]
    t = [float(r["time_yr"]) for r in rows]
    a13 = [float(r["SA_flux1e13_Ci_per_g"]) for r in rows]
    a14 = [float(r["SA_flux1e14_Ci_per_g"]) for r in rows]

    fig, ax = plt.subplots(figsize=(7.60, 4.50))
    ax.plot(t, a14, "-o", color=STEEL, lw=2.3, ms=5, zorder=3,
            label="thermal flux about 1e14 (moderated)")
    ax.plot(t, a13, "--s", color=STEEL, lw=1.8, ms=4.5, zorder=3, alpha=0.85,
            label="thermal flux about 1e13")
    # carrier-free ceiling
    ax.axhline(SA_CEILING, color=LINE, lw=1.4, ls=(0, (4, 3)), zorder=2)
    ax.text(0.05, SA_CEILING * 1.05, "carrier-free ceiling about 1130 Ci/g (theoretical)",
            color=MUTED, fontsize=8.2, va="bottom", ha="left")
    # the 2-year reference point on the 1e14 curve
    ax.plot([2.0], [237.8], "o", color=PLASMA_INK, ms=9, zorder=4)
    ax.annotate("about 240 Ci/g at 2 yr\n(sterilization range)",
                (2.0, 237.8), xytext=(2.5, 40), fontsize=8.4, color=PLASMA_INK,
                arrowprops=dict(arrowstyle="->", color=PLASMA_INK, lw=1.0))
    ax.set_yscale("log")
    ax.set_xlabel("irradiation time, years", color=INK)
    ax.set_ylabel("specific activity, Ci per g of natural cobalt (log)", color=INK)
    ax.set_title("Conceptual buildup: the 5.27-year half-life makes it slow",
                 color=INK, fontsize=11.6, loc="left")
    ax.set_xlim(0, 5.2)
    ax.set_ylim(3, 2000)
    ax.legend(frameon=False, fontsize=8.6, loc="lower right")
    _frame(ax)
    _save(fig, "KFE-122_fig3_buildup")


def main():
    os.makedirs(FIG, exist_ok=True)
    fig1_xsec()
    fig2_routes()
    fig3_buildup()
    print("KFE-122: figures regenerated into", os.path.relpath(FIG))


if __name__ == "__main__":
    main()
