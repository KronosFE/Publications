# Provenance & validation, KFE-110

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that produced
it and the conditions that make it hold. The design point is the frozen negative-triangularity Hyperion operating point
(I_p 9.66 MA, Q 3.076, P_fus 85.04 MW, major radius 1.20 m, minor radius 0.48 m, aspect ratio 2.5, inverse aspect ratio
0.40, elongation 2.0, triangularity -0.30, on-axis field 8 T, centrepost peak field 16.84 T), the frozen configuration
of the companion equilibrium and confinement studies. The H&CD anchors are the gain-basis heating (P_aux = P_fus/Q =
27.6 MW; BR-L1-A1), the neoclassical bootstrap fraction (f_bs = 0.155, NEO 0.15501, cross-checked against the Sauter
parallel bootstrap; BR-L2-A6, BR-L2-A16), the current-drive solution (I_CD = 8.16 MA, gamma_CD = 0.331 in the 0.20 to
0.40 band, P_CD = 118.5 MW; BOM-07), the electron-cyclotron landscape (f_ce = 224 GHz, f_pe = 180 GHz, wpe/wce = 0.80;
BOM-08), the equatorial-port-area budget (0.720 against a 0.719 m^2 envelope, NBI 67 percent, beam dog-leg -0.4 percent
on the local tritium-breeding ratio; BOM-06), the impurity-radiation tolerance (0.19 MW per ppm of tungsten, a factor
39 above argon; BR-L2-A29), the admissible current window (I_p in [8.779, 9.656] MA over q_95 in [2.7, 3.3], ceiling
18.85 dpa per full-power year; KX-L1-A21), and the solenoid-free ramp (about 43 s at a flux consumption of about 20 Wb;
BR-CX-07).

## How the evidence was produced
Each anchor names the code that produced it. The public code stack for the actuator system:

| Domain | Code | Role |
|--------|------|------|
| Free-boundary equilibrium | FreeGS / FreeGSNKE | self-consistent equilibrium in the coupled fixed point (BR-L1-A12, BR-L2-A19) |
| Core transport | TGYRO with TGLF / CGYRO fluxes | flux-driven profiles that set the pressure and the bootstrap drive (BR-L1-A11, BR-L2-A17) |
| Neoclassical bootstrap | NEO drift-kinetic solver | first-principles f_bs = 0.15501 in a spectral pitch-angle / energy basis (BR-L2-A6) |
| Wave current drive | GENRAY ray-tracing + CQL3D bounce-averaged Fokker-Planck | ECCD / LHCD deposition and driven current, Chang-Cooper collision differencing |
| Beam current drive | NUBEAM Monte-Carlo fast-ion module | negative-ion beam deposition, trapped-electron-shielded NBCD, shine-through |
| Neutronics | OpenMC with ENDF/B-VIII.0 | port-area streaming and the -0.4 percent tritium-breeding-ratio penalty (BR-L1-A5, BOM-06) |

The self-consistent operating point is the fixed point of the coupled map (equilibrium -> transport -> bootstrap ->
ray / Fokker-Planck current drive), advanced by a Picard update with under-relaxation and declared converged when the
maximum relative change across all fields falls below 1e-3; under-relaxation near the negative-triangularity marginal
state is required (TGYRO residual 0.61 noted at BR-L1-A11). The heavy training and sweep solves, the neutronics balance
(1.2e8 histories; BR-L1-A5), and the gamma_CD sensitivity band (a 40,000-sample Monte-Carlo; KX-L1-A5) ran on a GPU
high-performance-computing campaign. No hardware model or vendor is named, and no economic quantity is computed
anywhere in the pipeline.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Frozen (reproduced)**: the governing physics and the design-point figures hold on the frozen, independently
  reproduced solves (the bootstrap fraction, the current-drive solution, the frequency landscape, and the port,
  radiation and window budgets).
- **Staged (acceptance-gated controller bar)**: the six real-time controllers are specified and validated against
  high-fidelity plant-twin simulation, but the named hardware-in-the-loop confirmation on the actuator benches has not
  yet been run.

Reproducibility is enforced at the level of frozen anchors: the campaign independently reproduces Q = 3.076, P_fus =
85.04 MW, I_p = 9.66 MA (BR-L1-A1), f_bs = 0.155 (BR-L2-A6) and the current-drive solution I_CD = 8.16 MA, P_CD =
118.5 MW (BOM-07), each tagged by its serial.

## The honest gate
1. **The controllers are staged, not measured on hardware.** The governing physics and design figures are frozen
   register anchors; the six controllers are validated in high-fidelity plant-twin simulation and admitted to authority
   only through the maturity gate. Hardware-in-the-loop validation on the actuator benches (the negative-ion beam
   source at full energy, the 224 GHz gyrotron, and the ICRF antenna under time-varying loading) is the confirming step.
2. **The 224 GHz gyrotron is a technology-readiness item.** The fundamental electron-cyclotron frequency at 8 T places
   the tube at the frontier of gyrotron development; it is flagged as such (BOM-08) rather than assumed.

## Firewall (public-safe by construction)
This package is the **public actuator-system evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing,
   and financials are dropped; only serial, domain, title and verdict are published. Compute descriptions are kept
   qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor named and no
   compute-cost information. The pulsed-load grid interface is reported only as a power-systems quantity (point of
   common coupling and voltage-dip limit), never as an economic one. The affiliation is given as "a family-owned
   American company" with no address.
2. **Scope-level.** The breeder (Hyperion) is the machine this actuator system serves, with a fuel mission and no
   net-electricity claim; the burner (Aegis and MetroVolt) is a separate machine. The breeder centrepost and the burner
   plug coil are held distinct throughout, and the breeder's NBI/ECH/ICRF/LHCD complement is never conflated with the
   burner's ICRF alpha-channelling and ECH thermal-barrier duty. No supply-chain, blueprint, or roadmap content beyond
   the public canon timeline appears; economics, siting and service-level content are reported separately and are not
   part of this deposit. The product lines are named by function throughout.

`scripts/KFE-110_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the current and power budgets, the current-drive-efficiency relation, the electron-cyclotron frequency
  landscape, the impurity-radiation budget, and the admissible-window map are shipped as CSV/JSON and rendered as inline
  figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the current-drive and bootstrap companion, the
  negative-triangularity confinement and solenoid-free startup studies, the real-time control suite and digital-twin
  architecture, the maturity-gated authority principle, the operating-window synthesis, and the verification and
  code-provenance records; a human-readable `KFE-110_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a
  canon verifier.
- **Byline:** resolved to the authoritative authors of the deposit record (P. I. Ford, G. L. Kulcinski).
