# KFE-011: Negative-Triangularity Turbulence Suppression in a Compact Spherical-Tokamak Breeder

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.4.
DOI **10.5281/zenodo.24546759** (supersedes 10.5281/zenodo.22645722).
Authors: P. I. Ford, G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The confinement physics of **Hyperion**, the compact negative-triangularity spherical-tokamak breeder. The
power balance closes at gain Q = 3.076 and fusion power 85.04 MW only if the drift-wave turbulence that bleeds
heat from the core does not depress the temperature gradient below the operating point. This record answers the
confinement question directly, with first-principles nonlinear gyrokinetics at the frozen design point
(delta = -0.30), comparing the negative-triangularity (NT) configuration against a matched
positive-triangularity (PT) twin that differs only in the shape.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly
to the frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Ion scale (ITG+TEM), gate BR-L2-A1c.** Converged at the real mass ratio (mu = 3672), NT cuts the saturated
  ion heat flux from Q_i = 64.2 to 37.2 gyro-Bohm units, a **42%** suppression, inside the frozen 40–45% band.
- **Dimits quiet basin, gate BR-L2-A1e.** NT upshifts the effective critical gradient
  to a/L_Ti ~ 2.1; the operating gradient a/L_Ti = 3.0 lies above it, where NT cuts the ion heat flux by 42%.
- **Electron scale (ETG), gate REG-P13.** NT suppresses the electron channel by **79–80%**: Q_e from 110.7 to
  23.4 at a/L_Te = 3.0, and 145.3 to 29.7 at 2.5; at a/L_Te = 2.0 the NT case is quiet (Q_e = 0.21). mu = 400,
  the standard published ETG practice.
- **Cross-scale linear spectrum, gate BR-L2-A18c.** NT lies 31–60% below PT at every resolved wavenumber in
  0.1 <= k_theta rho_s <= 6.0; the byte-verified reference point is gamma = +0.318 c_s/a.
- **Robustness.** The advantage holds at **56–66%** across a factor-of-sixteen collisionality scan
  (gate BR-L2-A13), survives to finite electron beta (quiet to beta_e = 0.010, gate BR-L2-A5), and an
  independent quasilinear code reproduces it (TGLF, 36.8% mean, up to 60%, gate HX-17).
- **Consistency.** The integrated transport solve returns tau_E ~ 0.41 s at H_98 ~ 0.94, within about 6% of the
  design anchor, so the turbulent state found here is consistent with the confinement the operating point assumes.

## The honest finding
The headline ion-scale figure is converged and saturated at the real mass ratio, but the fully coupled
multi-scale, real-mass, electromagnetic production run (gate BR-L2-A1c-MS) is a deferred strengthening item,
not a prerequisite: the two converged pieces (ion scale at real mass, electron scale at mu = 400) answer the
question at each scale and are tied together by the linear cross-scale spectrum. A transport reduction is not a
stability proof, and Q = 3.076 remains a design-point target that the reduced core transport makes plausible.

## Contents of this package
```
KFE-011_README.md             this file
KFE-011_CITATION.cff          machine-readable citation
KFE-011_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-011_RELATED.md            human-readable interlink index
KFE-011_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-011_REPRODUCE.md          environment + step-by-step re-run
KFE-011_DATA_DICTIONARY.md    field definitions for every data file
KFE-011_NOTICE.md             copyright + rights + no-competing-interests
KFE-011_LICENSE               Apache-2.0 (code / scripts)
KFE-011_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-011_CONTACT.md            public contact -> /contact
KFE-011_MANIFEST.txt          file list (generated)
KFE-011_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-011_public_anchors.json
data/     KFE-011_canonical_anchors.csv · KFE-011_nt_suppression.csv · KFE-011_etg_flux.csv · KFE-011_gates.csv/.json
figures/  KFE-011_fig1_nt_suppression.{png,svg} · KFE-011_fig2_quiet_basin.{png,svg} · KFE-011_figures_index.csv
scripts/  KFE-011_make_figures.py · KFE-011_verify_canon.py · KFE-011_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-011_make_figures.py        # regenerate both figures from data/
python3 KFE-011_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and
no legal or review meta. All numerical values are frozen public-canon design-point anchors, each carrying its
gate serial; the serials resolve in the Physics De-Risking Register (KFE-001). The breeder makes no
net-electricity claim, and economics is reported separately and is not part of this deposit. The computationally
dominant nonlinear gyrokinetics ran on a GPU high-performance-computing campaign; the quasilinear and
neoclassical solves run on commodity CPU.

Contact: **https://www.kronosfusionenergy.com/contact**
