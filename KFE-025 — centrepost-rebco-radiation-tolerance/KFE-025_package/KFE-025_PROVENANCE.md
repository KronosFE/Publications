# Provenance & validation, KFE-025

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with
its gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code
that produced it and the conditions that make it hold. Full precision is not claimed beyond the public canon
rounding (for example the break-even fluences 5.64 and 3.82e22 n/m2, the ratio 1.48, the oxygen partition ~78%, the
DFT+U pristine anchor -2907.082 Ry, the end-of-life in-field margins 1.23 and 1.80).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the irradiation-lifetime study:

| Domain | Code | Role |
|--------|------|------|
| Neutron transport | OpenMC with the DAGMC bridge, FENDL-3.2 | shielded centrepost fast flux and the recoil (PKA) spectrum from the 14 MeV source |
| Displacement cascade | LAMMPS + machine-learned interatomic potential, NRT/arc-dpa | surviving-defect statistics and the sublattice partition (~78% on oxygen) |
| Electronic structure | Quantum ESPRESSO, Dudarev DFT+U on Cu 3d | pristine ground-state anchor (-2907.082 Ry) and the chain-oxygen-vacancy formation energetics |
| Composition screen | KRONOS_TOOLKIT (KODEX) Monte-Carlo | break-even fluences and the ordering statistic over the material and irradiation-model priors |
| Reduced-order design point | KRONOS_TOOLKIT (KODEX) | design-point anchor set |

The cascades were run in LAMMPS with a machine-learned interatomic potential for YBCO trained on first-principles
reference data by active learning, splined to a screened-Coulomb repulsion at short range so the ballistic phase is
physical, with electronic stopping through a two-temperature model; primary knock-on atoms up to 15 keV in supercells
of order 1e5 to 1e6 atoms, surviving Frenkel pairs counted by Wigner-Seitz analysis and cross-checked by
common-neighbour analysis, with the NRT and arc-dpa scaling (efficiency 0.30) applied per cascade. The pristine
anchor and the formation series were computed with Quantum ESPRESSO using the PBE functional with the Dudarev DFT+U
correction and projector-augmented-wave data sets; cutoffs, k-meshes and the supercell were each converged, and the
pristine cell reached self-consistency to below 1e-6 Ry/atom, returning -2907.082 Ry. The stochastic ordering was
evaluated by 4,000 Latin-hypercube samples, with a Monte-Carlo standard error below 0.8% and a terminal ordering of
100%. The computationally dominant cascade-MD and transport stages ran on a GPU high-performance-computing campaign;
the DFT+U anchor and the composition screen were cross-checked on an in-house verification node, so that no reduced
result enters the design record without a reference-code check. No hardware model or vendor is named.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Reproduced**: the criterion holds on the frozen, independently re-run inputs and matched, with any method
  condition stated plainly (for example the composition ordering computed over the stated prior, a condition and not
  a caveat).
- **Deferred**: a named strengthening or scheduled item, carried openly, not yet a completed production number.

The central mechanistic finding, that oxygen displacement rather than cation damage sets the irradiation response of
YBCO, is consistent with the neutron-irradiation record for coated conductors, in which the in-field critical current
degrades progressively with fast fluence in the 1e22 to 1e23 n/m2 range and recovers on annealing that restores
oxygen order. The one open item is carried as an honest, binding statement: the charge-state-resolved
chain-oxygen-vacancy formation energies and the full YBCO displacement-cascade MD (gate BR-SXD-03) are computed from
the already-converged pristine DFT+U cell; staged. The anchor is set, so the extension is a defined computation
rather than an open question, and it sharpens the vacancy energetics, not the ordering or the oxygen localisation.

## The competing-metric reconciliation (BOM-03)
The break-even fluence (radiation tolerance) is a distinct metric from the end-of-life in-field Ic margin at the full
16.84 T, 20 K operating point. On the in-field-margin metric, to the frozen 3.9e22 limit, the un-doped grade falls to
1.23 (below the 1.30 floor) while the APC grade holds 1.80. The two are kept cleanly apart by design: this record
resolves the radiation-tolerance metric and the mechanism; the in-field-margin trade is carried to the
conductor-and-winding basis (KFE-005), where the full load-line and qualification lots live.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property
   framing, and financials are dropped; only serial, machine, layer, domain, title, and verdict are published.
   Compute descriptions are kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model
   or vendor named.
2. **Scope-level.** No net-electricity claim is made for the breeder; no supply-chain, blueprint, or roadmap content
   beyond the public canon timeline appears; economics is reported separately and is not part of this deposit.

`scripts/KFE-025_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the break-even fluences, the displacement partition and the in-field-margin
  load-lines are shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the superconductor basis (KFE-005), the centrepost integrity
  paper (KFE-023), the life-limiter neutronics (KFE-033), the stabilizer-materials paper (KFE-024), and the register
  (KFE-001); a human-readable `KFE-025_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a
  canon verifier.
