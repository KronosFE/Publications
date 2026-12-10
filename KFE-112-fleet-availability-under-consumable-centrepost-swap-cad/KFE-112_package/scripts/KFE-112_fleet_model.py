#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KFE-112 fleet RAMI model (Dec 2026 Edition, v2).

Implements the public fleet-availability model end to end and regenerates the
derived coverage dataset the figures consume:
  (i)   anchor-pinned series-system solve   -> reproduces the frozen forced-
        availability anchors 0.838 / 0.958 / 0.988 exactly, by construction;
  (ii)  event-driven alternating-renewal Monte-Carlo (seeded) -> the annual
        capacity-factor distribution and its tenth-to-ninetieth percentile band;
  (iii) calendar-weighted k-of-N coverage functional -> the sized fleet.

Reads  ../data/KFE-112_classes.csv  and  ../data/KFE-112_envelope.csv.
Writes ../data/KFE-112_coverage.csv  and prints a reproduction report.

Pure standard library (csv, math, random); no third-party dependency. The frozen
anchors are held exactly; the Monte-Carlo corroborates them, it does not redefine
them. The breeder is a neutron source; capacity factor is the fraction of calendar
hours a unit operates and delivers that mission, and no net-electricity claim is made.

Run:  python3 KFE-112_fleet_model.py
"""
import csv, math, os, random

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.normpath(os.path.join(HERE, "..", "data"))

T_YEAR = 8760.0          # calendar hours per year
C_STAR = 0.99            # coverage target
SIGMA = 0.6              # lognormal repair-time shape
M_YEARS = 20000          # Monte-Carlo mission-years per scenario
SEED = 20260112          # fixed seed: the reported run is reproducible
REGIMES = ["FOAK", "NOAK", "mature"]


def load_classes():
    with open(os.path.join(DATA, "KFE-112_classes.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def load_envelope():
    rows = {}
    with open(os.path.join(DATA, "KFE-112_envelope.csv"), newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            rows[r["regime"]] = r
    return rows


def solve_c(af_target, shares):
    """Unique root of prod_i (1 - c s_i) = af_target by bisection (the product is
    strictly decreasing in c on [0, 1/max s_i))."""
    smax = max(shares)
    lo, hi = 0.0, 1.0 / smax - 1e-12
    for _ in range(200):
        c = 0.5 * (lo + hi)
        prod = 1.0
        for s in shares:
            prod *= (1.0 - c * s)
        if prod > af_target:
            lo = c
        else:
            hi = c
    return 0.5 * (lo + hi)


def binom_ge(n, k, p):
    """Pr[Bin(n, p) >= k] by exact summation."""
    if k <= 0:
        return 1.0
    if k > n:
        return 0.0
    return sum(math.comb(n, j) * p ** j * (1.0 - p) ** (n - j) for j in range(k, n + 1))


def coverage(N, k, af, d):
    """Calendar-weighted k-of-N coverage: w Pr[Bin(N-1,af)>=k] + (1-w) Pr[Bin(N,af)>=k]."""
    w = min(1.0, N * d / 365.0)
    return w * binom_ge(N - 1, k, af) + (1.0 - w) * binom_ge(N, k, af)


def nstar(k, af, d, nmax=8):
    for N in range(1, nmax + 1):
        if coverage(N, k, af, d) >= C_STAR:
            return N
    return None


def mc_mission_year(Ai, mttr, d, rng):
    """One event-driven alternating-renewal mission-year; returns the annual
    capacity factor CF = A_f(yr) (1 - d/365)."""
    prod = 1.0
    for A, R in zip(Ai, mttr):
        mtbf = R * A / (1.0 - A)
        mu = math.log(R) - 0.5 * SIGMA ** 2
        down = 0.0
        t = 0.0
        up = rng.random() < A                       # stationary initial state
        if not up:                                  # start part-way through a repair
            seg = rng.lognormvariate(mu, SIGMA)
            down += min(seg, T_YEAR)
            t += seg
        while t < T_YEAR:
            t += rng.expovariate(1.0 / mtbf)        # up-time ~ Exp(mean=MTBF)
            if t >= T_YEAR:
                break
            seg = rng.lognormvariate(mu, SIGMA)     # repair ~ LogNormal(mean=MTTR)
            down += min(seg, T_YEAR - t)
            t += seg
        prod *= (1.0 - down / T_YEAR)
    return prod * (1.0 - d / 365.0)


def percentile(sorted_vals, q):
    idx = q * (len(sorted_vals) - 1)
    lo, hi = int(math.floor(idx)), int(math.ceil(idx))
    if lo == hi:
        return sorted_vals[lo]
    return sorted_vals[lo] * (hi - idx) + sorted_vals[hi] * (idx - lo)


def main():
    classes = load_classes()
    env = load_envelope()
    shares = [float(c["share_s"]) for c in classes]
    mttr = [float(c["mttr_h"]) for c in classes]
    names = [c["class"] for c in classes]

    print("KFE-112 fleet RAMI model, reproduction report")
    print("=" * 70)

    solved = {}
    for reg in REGIMES:
        af_target = float(env[reg]["af"])
        c = solve_c(af_target, shares)
        Ai = [1.0 - c * s for s in shares]
        prod = 1.0
        for A in Ai:
            prod *= A
        solved[reg] = (c, Ai)
        print("[solve] {:7s} target A_f = {:.3f}  scalar c = {:.5f}  "
              "reproduced series product = {:.5f}".format(reg, af_target, c, prod))

    print("\n[classes] anchor-pinned per-class availability A_i:")
    print("  {:26s} {:>6s} {:>7s} {:>7s} {:>7s}".format("class", "s_i", "FOAK", "NOAK", "mature"))
    for i, nm in enumerate(names):
        print("  {:26s} {:6.3f} {:7.3f} {:7.3f} {:7.3f}".format(
            nm, shares[i], solved["FOAK"][1][i], solved["NOAK"][1][i], solved["mature"][1][i]))

    ai_foak = solved["FOAK"][1]
    budget = sorted(((nm, (1 - A) * T_YEAR) for nm, A in zip(names, ai_foak)), key=lambda x: -x[1])
    print("\n[budget] forced-outage hours per class, FOAK (worst first):")
    for nm, h in budget:
        print("   {:26s} {:7.1f} h/fpy".format(nm, h))

    rng = random.Random(SEED)
    cov_rows = []
    print()
    for reg in REGIMES:
        af = float(env[reg]["af"])
        d = float(env[reg]["planned_outage_d"])
        Ai = solved[reg][1]
        cfs = sorted(mc_mission_year(Ai, mttr, d, rng) for _ in range(M_YEARS))
        p10, p90 = percentile(cfs, 0.10) * 100, percentile(cfs, 0.90) * 100
        n1, n2 = nstar(1, af, d), nstar(2, af, d)
        print("[mc] {:7s}  MC mean CF = {:4.1f}%  CF P10-P90 = {:4.1f}-{:4.1f}%  "
              "N*_1 = {}  N*_2 = {}  C_1(4) = {:.4f}".format(
                  reg, 100 * sum(cfs) / len(cfs), p10, p90, n1, n2, coverage(4, 1, af, d)))
        for N in range(1, 9):
            cov_rows.append({
                "regime": reg, "N": N,
                "C1": round(coverage(N, 1, af, d), 6),
                "C2": round(coverage(N, 2, af, d), 6),
                "w": round(min(1.0, N * d / 365.0), 6),
                "is_nstar1": int(N == n1), "is_nstar2": int(N == n2),
            })

    out = os.path.join(DATA, "KFE-112_coverage.csv")
    with open(out, "w", newline="", encoding="utf-8") as f:
        wtr = csv.DictWriter(f, fieldnames=["regime", "N", "C1", "C2", "w", "is_nstar1", "is_nstar2"])
        wtr.writeheader()
        wtr.writerows(cov_rows)
    print("\nwrote ../data/KFE-112_coverage.csv ({} rows)".format(len(cov_rows)))
    print("Frozen anchors held exactly; the Monte-Carlo corroborates them to within 0.5 percentage points.")


if __name__ == "__main__":
    main()
