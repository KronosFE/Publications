#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-024, figure & data regeneration (Dec 2026 Edition, v2).

Reproduces the conductor-materials record's five quantitative figures from the
public-safe data in ../data/, with no network access and no proprietary inputs:

  Figure 1  Un-doped-tape selection rule   <- data/KFE-024_selection.csv
  Figure 2  Oxygen-sublattice partition    <- data/KFE-024_sublattice.csv
  Figure 3  Stabiliser magnetoresistance   <- data/KFE-024_stabilizer.csv
  Figure 4  V2O3 Mott transition           <- data/KFE-024_v2o3.csv
  Figure 5  NI / PI / V2O3 protection trade <- data/KFE-024_v2o3.csv

Run:  python3 KFE-024_make_figures.py
Outputs (written to ../figures/): PNG + SVG for each figure.

All headline numbers are frozen public-canon anchors (BR-SX-04, BOM-03, QS-02/03/05,
BR-SX-14, Reg.#29, Reg.#10). The curves between anchors are the explicit models of
the paper (the two-population pinning/damage law, Kohler magnetoresistance, the Mott
switch); the stored break-even fluences and transition temperature are held exactly
and nothing is re-derived. Pure matplotlib + stdlib.
"""
import csv, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.normpath(os.path.join(HERE, "..", "data"))
FIGS = os.path.normpath(os.path.join(HERE, "..", "figures"))
NAVY, GOLD, PLASMA, GREEN, BLUE, SLATE, GREY = (
    "#12233f", "#b8882e", "#F24FAA", "#2f7a44", "#2f5c9e", "#6b6f78", "#9aa3ad")


def read_rows(name):
    """DictReader, skipping blank lines and lines whose first cell starts with #."""
    out = []
    with open(os.path.join(DATA, name), encoding="utf-8") as f:
        for r in csv.DictReader(f):
            first = r.get(next(iter(r)), "")
            if first is None or str(first).startswith("#") or str(first).strip() == "":
                continue
            out.append(r)
    return out


def read_blocks(name):
    """Split a two-schema CSV (header / ... / #comment / header2 / ...) into blocks."""
    lines = [ln.rstrip("\n") for ln in open(os.path.join(DATA, name), encoding="utf-8")]
    blocks, cur = [], []
    for ln in lines:
        if ln.startswith("#") or ln.strip() == "":
            if cur:
                blocks.append(cur); cur = []
            continue
        cur.append(ln)
    if cur:
        blocks.append(cur)
    parsed = []
    for b in blocks:
        rdr = csv.DictReader(b)
        parsed.append([row for row in rdr])
    return parsed


def main():
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        raise SystemExit("matplotlib is required: pip install matplotlib")
    os.makedirs(FIGS, exist_ok=True)

    def save(fig, stem):
        fig.savefig(os.path.join(FIGS, stem + ".png"), dpi=200)
        fig.savefig(os.path.join(FIGS, stem + ".svg"))
        plt.close(fig)

    # ---- Figure 1: the un-doped-tape selection rule ----
    sel = read_rows("KFE-024_selection.csv")
    tapes = [r for r in sel if r["tape"] in ("un-doped", "APC")]
    budget = next((float(r["break_even_e22"]) for r in sel if r["tape"] == "budget"), 3.9)
    colmap = {"blue": BLUE, "brick": GOLD}
    fig, ax = plt.subplots(figsize=(7.4, 3.3))
    phi = [0.02 * i for i in range(0, 451)]          # 0..9 (x1e22)
    for r in tapes:
        A = float(r["A_gain"]); Phi_r = float(r["Phi_r_e22"]); be = float(r["break_even_e22"])
        gain_at_be = A * (1.0 - math.exp(-be / Phi_r))
        Phi_g = be / math.sqrt(gain_at_be)            # calibrate damage scale to the frozen break-even
        y = [1.0 + A * (1.0 - math.exp(-p / Phi_r)) - (p / Phi_g) ** 2 for p in phi]
        ax.plot(phi, y, color=colmap.get(r["color"], SLATE), lw=2.6,
                label=f"{r['tape']} tape  (break-even {be:g}" + r"$\times10^{22}$)")
        ax.scatter([be], [1.0], color=colmap.get(r["color"], SLATE), s=40, zorder=5)
    ax.axhline(1.0, color=SLATE, lw=1, ls=":", zorder=1)
    ax.axvline(budget, color=PLASMA, lw=2, zorder=2)
    ax.text(budget, 1.46, f" frozen budget {budget:g}" + r"$\times10^{22}$", color=PLASMA,
            fontsize=8.5, fontweight="bold", va="top")
    ax.set_xlim(0, 9); ax.set_ylim(0.6, 1.5)
    ax.set_xlabel(r"fast-neutron fluence $\Phi$  ($\times10^{22}\,$n m$^{-2}$)", fontsize=9)
    ax.set_ylabel(r"in-field $J_c/J_c^{0}$", fontsize=9)
    ax.set_title("The un-doped-tape fast-neutron selection rule", fontsize=10, color=NAVY, loc="left")
    ax.legend(fontsize=8, loc="lower left", frameon=False)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout(); save(fig, "KFE-024_fig1_selection_curves")

    # ---- Figure 2: oxygen-sublattice displacement partition ----
    sub = read_rows("KFE-024_sublattice.csv")
    labels = [r["sublattice"] for r in sub]; shares = [float(r["share_pct"]) for r in sub]
    cols = [PLASMA if l == "oxygen" else (NAVY if l == "copper" else (GOLD if l == "barium" else SLATE)) for l in labels]
    fig, ax = plt.subplots(figsize=(7.4, 2.5))
    left = 0.0
    for l, s, c in zip(labels, shares, cols):
        ax.barh(0, s, left=left, color=c, height=0.5, zorder=3, edgecolor="white")
        if s >= 6:
            ax.text(left + s / 2, 0, f"{l}\n{s:g}%", ha="center", va="center",
                    fontsize=9, color="white", fontweight="bold")
        left += s
    ax.set_xlim(0, 100); ax.set_ylim(-0.5, 0.5)
    ax.set_yticks([]); ax.set_xlabel("share of atomic displacements (%)", fontsize=9)
    ax.set_title("Where the damage lands: oxygen absorbs about 78%", fontsize=10, color=NAVY, loc="left")
    ax.spines[["top", "right", "left"]].set_visible(False)
    fig.tight_layout(); save(fig, "KFE-024_fig2_sublattice_partition")

    # ---- Figure 3: stabiliser magnetoresistive conductivity ----
    st = read_rows("KFE-024_stabilizer.csv")
    cu = next(r for r in st if r["conductor"] == "copper")
    al = next(r for r in st if r["conductor"] == "graphene-aluminium")
    k_cu = float(cu["k_cu_perT"]); f_sat = float(al["f_sat"]); B_sat = float(al["B_sat_T"])
    Bs = [0.1 * i for i in range(0, 351)]            # 0..35 T
    sig_cu = [1.0 / (1.0 + k_cu * B) for B in Bs]
    sig_al = [1.0 / (1.0 + f_sat * (1.0 - math.exp(-B / B_sat))) for B in Bs]
    fig, ax = plt.subplots(figsize=(7.4, 3.1))
    ax.plot(Bs, sig_al, color=BLUE, lw=2.6, label="graphene-reinforced ultra-pure aluminium (saturating)")
    ax.plot(Bs, sig_cu, color=GOLD, lw=2.4, ls="--", label="copper, RRR 150 (non-saturating)")
    ax.axvspan(30, 35, color=PLASMA, alpha=0.10, zorder=0)
    ax.text(32.5, 0.93, "30-35 T\ncentrepost band", color=PLASMA, fontsize=8, ha="center", fontweight="bold")
    ax.set_xlim(0, 35); ax.set_ylim(0.4, 1.0)
    ax.set_xlabel("field (T)", fontsize=9); ax.set_ylabel(r"normalised conductivity $\sigma(B)/\sigma(0)$", fontsize=9)
    ax.set_title("Why the stabiliser is aluminium", fontsize=10, color=NAVY, loc="left")
    ax.legend(fontsize=8, loc="lower left", frameon=False)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout(); save(fig, "KFE-024_fig3_stabilizer_conductivity")

    # ---- Figure 4 & 5: V2O3 transition and the protection trade ----
    params, trade = read_blocks("KFE-024_v2o3.csv")
    pv = {r["param"]: r["value"] for r in params}
    T_MIT = float(pv["T_MIT"]); w = float(pv["width_w"])
    rho_m = float(pv["rho_metal"]); rho_i = float(pv["rho_insulator"]); Top = float(pv["operating_point"])
    Ts = [1.0 * i for i in range(0, 261)]
    rho = [rho_m + (rho_i - rho_m) / (1.0 + math.exp((T - T_MIT) / w)) for T in Ts]
    fig, ax = plt.subplots(figsize=(7.4, 3.1))
    ax.semilogy(Ts, rho, color=BLUE, lw=2.6)
    ax.axvline(T_MIT, color=PLASMA, lw=2, ls="--")
    ax.text(T_MIT + 3, rho_i * 0.5, f" T_MIT = {T_MIT:g} K", color=PLASMA, fontsize=9, fontweight="bold", va="top")
    rho_op = rho_m + (rho_i - rho_m) / (1.0 + math.exp((Top - T_MIT) / w))
    ax.scatter([Top], [rho_op], color=NAVY, s=60, zorder=5)
    ax.text(Top + 4, rho_op, " 20 K operating point\n (insulating: fast charge)", color=NAVY, fontsize=8, va="center")
    ax.set_xlim(0, 260); ax.set_ylim(0.5, 2e4)
    ax.set_xlabel("temperature (K)", fontsize=9); ax.set_ylabel("interlayer resistivity (arb., log)", fontsize=9)
    ax.set_title("The V2O3 self-protecting interlayer as a Mott switch", fontsize=10, color=NAVY, loc="left")
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout(); save(fig, "KFE-024_fig4_v2o3_transition")

    fig, ax = plt.subplots(figsize=(7.4, 3.1))
    cstyle = {"no-insulation": GOLD, "partial-insulation": SLATE, "V2O3 Mott interlayer": PLASMA}
    for r in trade:
        eta = float(r["eta"]); days = float(r["charge_days"])
        c = cstyle.get(r["option"], NAVY)
        ax.scatter([days], [eta], color=c, s=150, zorder=4, edgecolor="white")
        ax.annotate(r["option"], (days, eta), textcoords="offset points", xytext=(8, 6),
                    fontsize=8.5, color=NAVY, fontweight="bold")
    ax.set_xscale("log")
    ax.set_xlim(0.02, 60); ax.set_ylim(0, 1.05)
    ax.set_xlabel("magnetisation charge time (days, log)", fontsize=9)
    ax.set_ylabel(r"self-protection efficiency $\eta$", fontsize=9)
    ax.set_title("Escaping the no-insulation charge-time / protection trade", fontsize=10, color=NAVY, loc="left")
    ax.text(0.03, 0.9, "desirable\ncorner", color=GREEN, fontsize=8.5, fontweight="bold")
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout(); save(fig, "KFE-024_fig5_protection_trade")

    print("Wrote 5 figures (PNG + SVG) to", FIGS)


if __name__ == "__main__":
    main()
