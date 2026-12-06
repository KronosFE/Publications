# KFE-106: The Code-by-Code Verification Backbone

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.99.
DOI **10.5281/zenodo.24546950** (supersedes 10.5281/zenodo.22645866).
Author: P. I. Ford. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The verification backbone of the Kronos physics de-risking campaign, which de-risks a compact spherical-tokamak **breeder** (a neutron source
with a tritium-breeding mission) and a D-3He tandem-mirror **burner**. A design frozen for construction is only as credible as the solvers behind
it, and a solver is only as credible as its provenance. This record documents the backbone: a catalog of **47 named solvers** across nine physics
domains, each assigned a formal **role** (reference, surrogate, or gate), a pinned **version** (git commit, build environment, data library), and a
**reference benchmark** it must reproduce within a stated tolerance. It gives the mathematics that makes the backbone auditable, and it demonstrates
the backbone with quantitative, independently reproduced results across turbulence, neutronics, and materials.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the frozen v1 deposit; nothing is
re-derived, and no value is changed.

## The headline results (public canon)
- **The catalog, gate KX-L1-A6.** 47 named solvers across nine physics domains, each with a role, a pinned version, and a reference benchmark. The
  core-turbulence, equilibrium, neutronics and materials domains carry the frozen anchors; the extended open-source toolchain closes its own gates
  on the same platform and under the same ledger.
- **The formal V&V suite, gate KX-L1-A6.** The method-of-manufactured-solutions, grid-convergence-index, Sobol and maturity-model harness passes
  **19 of 19** frozen anchors across the breeder and the burner.
- **The reduced-order engine, gate KX-L1-A10.** The fast 0-D/1-D engine reproduces the same 19 anchors independently against its references to the
  digits carried in the ledger.
- **The gyrokinetic reference, gate BR-L2-A18b.** The CGYRO linear reference returns a growth rate **gamma = +0.3179** and real frequency
  **omega = -0.2384** (in a/c_s units), and its output file matches the shipped benchmark case `reg01` **byte-identically**.
- **The neutronics reference, gates BR-L1-A5, BR-L2-A22.** The frozen 3-D Monte-Carlo balance returns a net tritium-breeding ratio of **1.026** at
  **1.2e8** histories (leakage 0.121, first-wall fast flux 7.0e14 n cm^-2 s^-1, nuclear heating 74.6 MW), and a CAD-faithful DAGMC geometry chain
  independently reproduces **(n,Xt) = 1.014 +/- 0.004**.
- **The materials reference, gate BR-L2-A9.** Quantum ESPRESSO places the divertor alloy at a formation energy of **+0.0147 eV/atom** and an
  independent second DFT solver at **+0.016 eV/atom**, an agreement of **0.002 eV/atom** on the absolute scale on which a near-zero quantity must be
  compared.
- **The verification mathematics.** An exact error decomposition (surrogate, discretization, model-form), Richardson extrapolation and the
  grid-convergence index (safety factor **F_s = 1.25**), the method of manufactured solutions, the Monte-Carlo standard-error law (N^-1/2), the
  Sobol variance decomposition, a Minkowski-L1 area validation metric, and a hash-chained, tamper-evident provenance ledger.
- **The promotion rule.** A fast engine's number enters the frozen register only if it reproduces its reference within tolerance, attains its
  nominal conformal coverage on held-out data, sits inside the validated distribution, and clears the maturity floor; at runtime the accepted
  surrogate stays behind a Simplex envelope with a formally verified baseline underneath.
- **Design points.** Breeder: Q 3.076, P_fus 85.04 MW, I_p 9.66 MA, B_0 8.0 T, centrepost 16.84 T, R_0 1.20 m, aspect ratio 2.5, delta -0.30,
  kappa 2.0. Burner (D-3He tandem mirror): Q_E 1.318, f_n 5.44%, end-plug 26.49 T, eta_DEC 0.70 (design basis; 0.49 floor). The breeder centrepost and the burner end-plug are
  two physically distinct magnet systems and are never conflated.

## The honest finding
The forward neural-operator surrogate layer that will run each reference at control latency is validated code by code against its reference on a
staged schedule and is **not yet fully closed**: the corresponding gates are carried in the ledger as planned features rather than executed runs.
Until each surrogate has cleared the sharpened promotion rule, its number does not enter the register, and at runtime it remains subordinate to the
Simplex baseline. Self-verification has a ceiling, so a standing independent-replication and adversarial red-team program sits above it.

## Contents of this package
```
KFE-106_README.md             this file
KFE-106_CITATION.cff          machine-readable citation
KFE-106_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-106_RELATED.md            human-readable interlink index
KFE-106_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-106_REPRODUCE.md          environment + step-by-step re-run
KFE-106_DATA_DICTIONARY.md    field definitions for every data file
KFE-106_NOTICE.md             copyright + rights + no-competing-interests
KFE-106_LICENSE               Apache-2.0 (code / scripts)
KFE-106_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-106_CONTACT.md            public contact -> /contact
KFE-106_MANIFEST.txt          file list (generated)
KFE-106_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-106_public_anchors.json
data/     KFE-106_catalog.csv - KFE-106_provenance.csv - KFE-106_repro_checks.csv - KFE-106_anchors.csv - KFE-106_mc_convergence.csv - KFE-106_agreement.csv - KFE-106_canonical_anchors.csv - KFE-106_gates.csv/.json
figures/  KFE-106_fig1_catalog.{png,svg} - KFE-106_fig2_mc_convergence.{png,svg} - KFE-106_fig3_agreement.{png,svg} - KFE-106_figures_index.csv
scripts/  KFE-106_make_figures.py - KFE-106_verify_canon.py - KFE-106_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-106_make_figures.py        # regenerate all three figures from data/
python3 KFE-106_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal or review meta. All
numerical values are frozen public-canon anchors, each carrying its gate serial; the serials resolve in the Physics De-Risking Register (KFE-001).
The breeder makes no net-electricity claim, and economics is reported separately and is not part of this deposit. The Monte-Carlo and
density-functional stages ran on a GPU high-performance-computing campaign; the equilibrium and harness stages were evaluated on an in-house
verification node, with no hardware model or vendor named and no compute-cost figure reported.

Contact: **https://www.kronosfusionenergy.com/contact**
