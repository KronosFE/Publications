# Provenance & validation, KFE-024

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze
(the 2026-08-27 ratified lineage; research frozen 2024) with its gate serial attached. The record does not
re-derive physics; it holds each anchor and records the verdict and the conditions that make it hold. Full
precision is not claimed beyond the public canon rounding (for example the break-even fluences 5.64 and
3.82e22 n/m2, the V2O3 Mott transition near 160 K). Every performance number is a design target, a model
output, or an inference from public REBCO-irradiation literature; nothing has been fabricated or measured.

## How the evidence was produced
Each result names the code that produced it. The public code stack for this record:

| Domain | Code | Role |
|--------|------|------|
| Pinning / damage, break-even, Kohler stabiliser, Mott switch, MIITs budget | KRONOS_TOOLKIT (KODEX) | the two-population critical-current model and the reduced-order budgets |
| Primary-knock-on displacement cascades (metallic layers) | LAMMPS + embedded-atom-method potentials | defect counts that fix the NRT displacement rulers |
| Chain-oxygen energetics and the oxygen-sublattice partition | DFT+U (Quantum ESPRESSO, PBE) | plane-wave density functional theory with a Hubbard U on the copper 3d manifold |
| Shield-attenuated fast-neutron fluence spectrum | OpenMC + ENDF/B-VIII.0 | Monte-Carlo neutron transport of the centrepost source |
| Ordering-robustness study | NumPy / SciPy | 4,000-sample Monte-Carlo over log-normally perturbed inputs (seed 20260726) |

The cascade molecular dynamics were launched at recoil energies of 1, 5 and 10 keV in face-centred-cubic
supercells of 16,384, 55,296 and 108,000 atoms, pinned for reproducibility (seed 20260726). Because the ceramic
REBCO layer has no validated classical cascade potential, it is handed to first-principles methods rather than
forced through an unphysical potential; the pristine YBa2Cu3O7-delta supercell converged to -2907.082 Ry. The
headline campaign ran on GPU-accelerated high-performance computing. No result depends on proprietary data, and
no economic quantity enters the analysis.

## Validation standard
The selection rule is stated as a lifetime rule under a shield-limited fluence, not as a blanket claim that
un-doped tape is superior at every field. The break-even fluence (which tape keeps benefiting from irradiation
longest) and the in-field margin at end of life (which tape has the most current headroom) are kept as distinct
metrics, and both anchors are carried so the coil designer can choose per operating point. The single open
engineering item, the in-winding NV-diamond quench-precursor neutron tolerance, is stated once and plainly and
is not claimed as closed.

### Gate validators cited (public set)
Nine physics-and-engineering gates, each with a live-recompute card
(`kronosfusionenergy.com/Physics_Validation_Simulation`), are shipped in `data/KFE-024_verification.csv`:
BR-SX-04 (selection rule and oxygen-sublattice partition), BOM-03 (in-field margin), BR-SX-14 (quench budget and
fused-precursor latency), QS-02 (normal-zone propagation velocity), QS-03 (MIITs hot-spot integral and peak
temperature), QS-05 (self-protection charge-time trade), Reg.#29 (graphene-aluminium stabiliser), Reg.#10 (V2O3
Mott interlayer), and KX-L1-A22 (in-winding NV-diamond sensing, the open item, marked deferred).

## Firewall (public-safe by construction)
The record is the **public physics-and-engineering evidence set**. Two layers of redaction are applied:

1. **Content-level.** No financials, no compute-environment or hardware detail (the computing campaign is
   described only as GPU-accelerated high-performance computing, with no vendor, model or fleet named), no
   supply-chain or build sequencing, no CAD geometry, no intellectual-property framing, no forward roadmap
   beyond the public canon timeline. The descriptions of the un-doped-tape rule, the graphene-aluminium
   stabiliser, the V2O3 Mott interlayer and the NV-diamond precursor are kept at the public-physics level.
2. **Gate-level.** Any build-and-manufacturability or critical-materials-supply gates in the source are held
   back from the public verification set because supply chain is an internal-boundary category. They are logged
   upstream, not destroyed, so the boundary can be relaxed if desired.

`scripts/KFE-024_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.
A separate internal build-time sweep checks the leak-pattern list and is not shipped in this package.

## Changelog v1 to v2
- **Unchanged:** every public number. v2 holds the frozen baseline (DOI 10.5281/zenodo.22645779) exactly;
  nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean with a running header and footer.
- **Live data:** the selection rule, oxygen-sublattice partition, stabiliser magnetoresistance, V2O3 transition
  and protection trade are shipped as data (`data/`) and regenerated by `scripts/KFE-024_make_figures.py`, with
  a sortable conductor-materials ledger in the paper.
- **Interlinking:** DataCite `relatedIdentifiers` to the register (KFE-001), the magnet basis (KFE-005) and the
  companion deep dives (KFE-023, KFE-025, KFE-026, KFE-028, KFE-033); a human-readable `KFE-024_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal,
  the gate-validator index, and a canon verifier.
