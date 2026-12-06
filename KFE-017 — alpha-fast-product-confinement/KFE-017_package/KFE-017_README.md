# KFE-017: Fast-Ion and Alpha-Particle Confinement in a Compact Spherical-Tokamak Breeder

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.10.
DOI **10.5281/zenodo.24546769** (supersedes 10.5281/zenodo.22645729).
Authors: P. I. Ford, G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
A first-principles, GPU-accelerated orbit-following assessment of fast-ion and alpha-particle confinement at the
frozen **Hyperion** design point, the compact negative-triangularity spherical-tokamak breeder. Fusion-born alphas
carry one-fifth of each deuterium-tritium reaction's energy; they must stay confined long enough to deposit that
energy in the plasma (the self-heating that supports the gain), and whatever is lost must not concentrate as a hot
stripe on the first wall. In a machine this compact the orbits are large relative to the minor radius, so
confinement is computed rather than assumed. This record settles a specific internal disagreement: a red-team
analytic shell estimate predicted a 4.5% first-orbit loss, and full guiding-centre orbit-following refutes it.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to
the frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Orbit-width hierarchy, gate BR-L1-A14.** At 3.5 MeV and B_0 8.0 T the fast-alpha Larmor radius is 3.37 cm
  (0.070a), the banana width 16.0 cm (0.33a) and the near-axis potato width 23.1 cm (0.48a), with a trapped
  fraction of 0.76. The machine sits firmly in the large-orbit regime.
- **Analytic shell estimate (refuted), gate BR-L1-A14.** The large-orbit shell argument returns a 4.5% first-orbit
  loss; it is an upper bound that neglects canonical-toroidal-momentum conservation and is refuted by full orbits.
- **Prompt confinement, gate BR-L2-A20.** A 100,000-marker collisionless ASCOT5 ensemble on the frozen
  free-boundary equilibrium returns **99.977% confined**, a prompt loss of **0.023%** (23 of 100,000 markers).
- **First-wall load, gate BR-L2-A20.** Prompt mean **0.083 kW/m2** and peak **1.94 kW/m2** on the 46.4 m2
  conformal wall, two-to-four orders of magnitude below the ~0.5 MW/m2 engineering scale.
- **Collisional slowing-down, gate BR-L2-A20.** A 6,000-marker Coulomb-collision ensemble raises the loss only to
  **0.033%** and the mean load to 0.121 kW/m2; lost alphas arrive at near-birth energy (3.47 MeV). The e-folding
  drag time is ~44 ms at n_e 4e20 /m3.
- **Cross-code verification, gate BR-L2-A20.** An independent 1,000,000-marker GPU guiding-centre follower,
  carrying toroidal-field ripple, reproduces the confined figure at **99.99%**.
- **Toroidal-field ripple, gate BR-L2-A20.** Loss 0.019% at 1.0% ripple and 0.031% at 1.5% ripple, peak wall load
  of order 1 kW/m2, toroidal peaking factor ~1.4. The loss stays sub-percent across the swept range.
- **Alpha-heating retention, gate BR-L2-A20.** 99.977% of the 17.01 MW alpha birth power is deposited inside the
  plasma, the confinement premise beneath the gain Q 3.076.

## The honest finding
This is a guiding-centre, orbit-confinement assessment. Magnetohydrodynamically driven fast-ion transport, the
resonant redistribution and loss of fast ions by Alfven eigenmodes and other energetic-particle modes (gate
BR-L2-A20-AE), is outside the scope of an orbit-confinement calculation and is a genuinely separate question. At an
alpha pressure well below the drive threshold it is expected to be quiescent, but it must be established by a
dedicated fast-ion-MHD stability study rather than assumed, and it is flagged openly, not buried.

## Contents of this package
```
KFE-017_README.md             this file
KFE-017_CITATION.cff          machine-readable citation
KFE-017_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-017_RELATED.md            human-readable interlink index
KFE-017_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-017_REPRODUCE.md          environment + step-by-step re-run
KFE-017_DATA_DICTIONARY.md    field definitions for every data file
KFE-017_NOTICE.md             copyright + rights + no-competing-interests
KFE-017_LICENSE               Apache-2.0 (code / scripts)
KFE-017_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-017_CONTACT.md            public contact -> /contact
KFE-017_MANIFEST.txt          file list (generated)
KFE-017_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-017_public_anchors.json
data/     KFE-017_canonical_anchors.csv · KFE-017_orbit_scales.csv · KFE-017_methods.csv · KFE-017_ripple.csv · KFE-017_gates.csv/.json
figures/  KFE-017_fig1_orbit_scales.{png,svg} · KFE-017_fig2_confined_methods.{png,svg} · KFE-017_fig3_loss_vs_ripple.{png,svg} · KFE-017_figures_index.csv
scripts/  KFE-017_make_figures.py · KFE-017_verify_canon.py · KFE-017_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-017_make_figures.py        # regenerate all three figures from data/
python3 KFE-017_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no
legal or review meta. All numerical values are frozen public-canon design-point anchors, each carrying its gate
serial; the serials resolve in the Physics De-Risking Register (KFE-001). The breeder makes no net-electricity
claim, and economics is reported separately and is not part of this deposit. The computationally dominant orbit
ensembles ran on a GPU high-performance-computing campaign; the reference equilibrium and the integrators were
cross-checked on an in-house verification node, with no hardware model or vendor named.

Contact: **https://www.kronosfusionenergy.com/contact**
