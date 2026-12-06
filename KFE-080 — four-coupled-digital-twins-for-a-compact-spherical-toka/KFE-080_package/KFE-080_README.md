# KFE-080: Four Coupled Digital Twins for a Compact Spherical-Tokamak Breeder

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.73.
DOI **10.5281/zenodo.24546907** (supersedes 10.5281/zenodo.22645805).
Authors: P. I. Ford and G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The **coupled digital-twin architecture** of the Kronos predictive control programme: a shadow that runs ahead of the
Hyperion breeder across the four domains that actually exchange energy and particles, an MHD-stability twin, a
thermomechanics twin, a neutronics twin and a power-systems twin, advanced by a conserving multi-rate co-simulation,
carrying calibrated uncertainty, and audited each tick by a real-time self-consistency monitor. The numerical core is
demonstrated, the magnet twin is demonstrated, and the remaining learned-operator twins are pre-registered along
an explicit, maturity-gated path to full-plant authority.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Design point, gate BR-L1-A12.** Q 3.076, P_fus 85.04 MW, I_p 9.66 MA, B_0 8.0 T, centrepost 16.84 T, R_0 1.20 m,
  aspect ratio 2.5, delta -0.30, kappa 2.0.
- **Grad-Shafranov convergence, gate KFE-CF-SH-031 (C2).** A five-point conservative discretisation scored against a
  manufactured solution converges at a fitted order of **1.97**, with the relative RMS psi error falling from **2.9e-3**
  to **8.3e-5** and clearing the **0.5%** equilibrium acceptance bar at every grid.
- **Co-simulation energy defect, gate KFE-CF-SH-096 (C4).** On a closed Hamiltonian test the Jacobi frozen-interface
  energy defect falls linearly in the macro-step at a fitted asymptotic order of **0.94**, from **9e-3** toward 1e-3, so
  the conservation gate always closes with step reduction.
- **Ensemble coverage, gates KFE-CF-SH-027/095 (C3).** The ensemble-Kalman estimator sits inside the **+/-3%** acceptance
  band at **256** members across all credible levels; the **16**-member ensemble is over-confident by the expected
  inverse-square-root sampling penalty.
- **Fused quench precursor, gate KX-L1-A20.** A quadrature fusion of a fibre-Bragg strain-rate and a magnetization
  channel reaches **AUC 0.992** (vs 0.976 magnetization and 0.921 strain) and a true-positive rate of **0.857** at 1%
  false-positive (vs 0.671 and 0.372); detection indices **2.00 / 2.78 / 3.38**.
- **In-winding NV magnetometry, gate KX-L1-A22.** A conservative NV-diamond ensemble reaches **0.189 pT per root hertz**
  at a **125 kHz** bandwidth (gamma_NV 28.03 GHz/T); a quench step of about **100 mT** stands about **1e9** above the
  per-shot floor, so the precursor is single-shot detectable.
- **Two distinct magnets, gate KX-L1-A15.** The breeder centrepost (16.84 T, margin ~49.5 K) and the separate burner
  product's plug coil (26.49 T, margin ~37.1 K) are modelled as the distinct magnets they are.

## The honest gate
The numerical core and the magnet twin are demonstrated. The remaining twins' learned flux and equilibrium operators are
**pre-registered targets** (flux NRMSE below **5%**, equilibrium RMS psi below **0.5%**), as are the self-consistency
monitor (zero false trips per pulse, detection within one tick), the reduced-order fast loop (below 5% at at least
100-fold speed), and the multi-horizon and counterfactual tiers. The one open **engineering** item is the in-winding NV
neutron tolerance, mitigated by shielded siting, a replaceable sensor cartridge, and a model-fusion backup that retains
precursor AUC at or above **0.95** with the NV channel degraded by up to **39**-fold.

## Contents of this package
```
KFE-080_README.md             this file
KFE-080_CITATION.cff          machine-readable citation
KFE-080_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-080_RELATED.md            human-readable interlink index
KFE-080_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-080_REPRODUCE.md          environment + step-by-step re-run
KFE-080_DATA_DICTIONARY.md    field definitions for every data file
KFE-080_NOTICE.md             copyright + rights + no-competing-interests
KFE-080_LICENSE               Apache-2.0 (code / scripts)
KFE-080_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-080_CONTACT.md            public contact -> /contact
KFE-080_MANIFEST.txt          file list (generated)
KFE-080_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-080_public_anchors.json
data/     KFE-080_canonical_anchors.csv * KFE-080_numerics.csv * KFE-080_gs_convergence.csv * KFE-080_multirate_defect.csv * KFE-080_coverage.csv * KFE-080_roc_indices.csv * KFE-080_gates.csv/.json
figures/  KFE-080_fig1_gs_convergence.{png,svg} * KFE-080_fig2_multirate_defect.{png,svg} * KFE-080_fig3_coverage.{png,svg} * KFE-080_fig4_roc.{png,svg} * KFE-080_figures_index.csv
scripts/  KFE-080_make_figures.py * KFE-080_verify_canon.py * KFE-080_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-080_make_figures.py        # regenerate all four figures from data/
python3 KFE-080_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal
or review meta. All numerical values are frozen public-canon anchors, each carrying its gate serial; the serials resolve
in the Physics De-Risking Register (KFE-001). The breeder makes no net-electricity claim, and economics is reported
separately and is not part of this deposit. The gyrokinetic and operator training ran on a GPU high-performance-computing
campaign, with the reduced-order and analytic layers on a separate in-house node; no hardware model or vendor is named,
and no compute-cost information is part of this record.

Contact: **https://www.kronosfusionenergy.com/contact**
