# KFE-013: The Negative-Triangularity Edge, Power Handling in a Compact Spherical-Tokamak Breeder

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.6.
DOI **10.5281/zenodo.24546761** (supersedes 10.5281/zenodo.22645830).
Authors: P. I. Ford, G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The power-handling physics of **Hyperion**, the compact negative-triangularity spherical-tokamak breeder.
Negative triangularity makes the plasma edge ELM-free by construction, so the transient heat pulse that sizes a
conventional divertor is absent and exhaust reduces to a single steady scrape-off-layer (SOL) boundary-value
problem. This record poses that problem formally, closes it on the frozen config-22021 equilibrium with
converged edge-code solves, and names the one confirmation that remains.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly
to the frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Heat-flux width, gate HX-14.** The Eich regression at the outboard poloidal field B_theta,OMP = 2.55 T gives
  lambda_q = **0.207 mm**, bracketed by the Goldston heuristic-drift model within 15-20%.
- **Parallel heat flux, gate HX-14.** Mapping that width through the field-line pitch gives q_par = **27.4 GW/m2**
  (upstream separatrix T_e,u = 407 eV), about 30x the ITER divertor value.
- **Attached target load, gate HX-14.** Unmitigated: **1370 MW/m2** (conventional single null) and **171 MW/m2**
  (Super-X, f_x = 8), both far above the ~10 MW/m2 steady material limit, so 99.3% / 94.2% dissipation is
  required; detachment onset at 91.4%.
- **Converged detachment, gate BR-L2-A21.** A UEDGE 8.1.2 density scan collapses the target from **14.4** through
  **5.28** (marginal, at the 5 eV threshold) to **1.05 eV** at onset, with divertor/upstream compression
  **n_t/n_u = 31** (independent 1-D arbiter ~27). Density alone cannot detach the leg at design exhaust.
- **Second converged code, gate HX-14b.** SD1D on BOUT++ reproduces the physics and detaches the target with
  **< 0.5% nitrogen** at the 5.0 GW/m2 divertor-throat flux (target to ~1.9 eV).
- **Seeding-and-geometry portfolio, gates BR-L2-A11-SUM / BR-SX-09.** Divertor geometry walks the required seed
  from **6.4%** (single null) to **~0.5%** (stacked Super-X x double-null x snowflake; Monte-Carlo N = 4000
  closes at <= 0.5% argon with 95% probability). A flowing-lithium vapor-box leg (gate BR-L2-A11c) is a seed-free
  second path, capping the target load ~31 -> 0.16 MW/m2.
- **Benign target, gate BR-L2-A27.** RustBCA gives a deuterium-on-tungsten peak yield **1.35e-2 atoms/ion**; at
  the detached target the sheath energy (~10 eV) sits below the **209 eV** threshold, so erosion is not a
  life-limiter.
- **Consistency.** The integrated transport solve returns tau_E ~ 0.410 s at H_98 ~ 0.94 (gate BR-L1-A11), at the
  frozen point Q = 3.076, P_fus = 85.04 MW, I_p = 9.66 MA.

## The honest finding
The detachment is resolved here in converged 1-D and quasi-1-D solves (UEDGE slab, SD1D, and an independent 1-D
solver). The 2-D SOLPS-ITER divertor solve (gate BR-L2-A11b-s3; deck built on config-22021, toolchain staged) is
the **one open confirmation**: it fixes the absolute detachment threshold and the stacked-geometry seed
fractions, which are presently reduced-order superpositions. The SD1D solve was run at a divertor-throat flux of
5.0 GW/m2 rather than the full OMP peak, so the cross-method comparison is of the physics and trend, not the
absolute percentage. Neither caveat gates the design: the divertor closes with impurity seeding as intended, on
multiple independent paths.

## Contents of this package
```
KFE-013_README.md             this file
KFE-013_CITATION.cff          machine-readable citation
KFE-013_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-013_RELATED.md            human-readable interlink index
KFE-013_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-013_REPRODUCE.md          environment + step-by-step re-run
KFE-013_DATA_DICTIONARY.md    field definitions for every data file
KFE-013_NOTICE.md             copyright + rights + no-competing-interests
KFE-013_LICENSE               Apache-2.0 (code / scripts)
KFE-013_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-013_CONTACT.md            public contact -> /contact
KFE-013_MANIFEST.txt          file list (generated)
KFE-013_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-013_public_anchors.json
data/     KFE-013_canonical_anchors.csv · KFE-013_exhaust.csv · KFE-013_uedge_scan.csv · KFE-013_cross_method.csv · KFE-013_seeding_ladder.csv · KFE-013_gates.csv/.json
figures/  KFE-013_fig1_exhaust_ladder.{png,svg} · KFE-013_fig2_uedge_detachment.{png,svg} · KFE-013_fig3_seeding_ladder.{png,svg} · KFE-013_figures_index.csv
scripts/  KFE-013_make_figures.py · KFE-013_verify_canon.py · KFE-013_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-013_make_figures.py        # regenerate the three figures from data/
python3 KFE-013_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and
no legal or review meta. All numerical values are frozen public-canon design-point anchors, each carrying its
gate serial; the serials resolve in the Physics De-Risking Register (KFE-001). The breeder makes no
net-electricity claim, and economics is reported separately and is not part of this deposit. The computationally
dominant edge-code sweeps ran on a GPU high-performance-computing campaign; the reduced-order and one-dimensional
solves run on commodity CPU.

Contact: **https://www.kronosfusionenergy.com/contact**
