# KFE-087: Cross-Machine Transfer Learning for a Compact Spherical-Tokamak Breeder

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.80.
DOI **10.5281/zenodo.24546917** (supersedes 10.5281/zenodo.22645821).
Authors: P. I. Ford, G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The cross-machine transfer-learning account for the disruption model of **Hyperion**, the compact negative-triangularity
spherical-tokamak breeder. A first-of-a-kind machine has no operating record of its own, so its disruption predictor must
be born from other machines' data, and it must know how far it is being asked to reach. This record casts disruption
warning as a discrete-time hazard, transfer as domain adaptation under covariate and prior shift, and the reachable target
risk as the Ben-David H-divergence bound; it pre-trains a disruption model on the public-tokamak corpus (TCV, DIII-D and
NSTX), aligns it to the breeder's operating space, and carries it across the machine boundary through a governed bridge.
The central guarantee is not a headline accuracy number but honest, gated, reversible promotion: a disciplined path from
public-machine data to a governed pilot model, and onward to a learning fleet, that reports the distance from its training
machines to the breeder and is bounded accordingly.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the frozen
v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **The multi-device basis, register anchor KX-L1-A7.** The resolved nine-device post-diction places the experiment-to-
  IPB98(y,2) confinement ratio at **0.93 to 1.46** (mean **1.19**, standard deviation **0.21**) across six representative
  device classes, inside the scaling's own about **15%** RMS fit scatter. The frozen breeder design point extrapolates
  **1.48x** in toroidal field, **3.9x** in plasma current and **2.0x** in line density beyond the ledger edge; the source
  maxima sit near that edge at about **5.4 T** and **2.5 MA**.
- **The transfer gain, serial KFE-CF-SH-178.** On a deterministic, reproducible synthetic study (seed 20260726),
  pre-training plus fine-tuning lifts held-out target AUC over a from-scratch model at every labelled-shot budget, and the
  gain is largest in the cold-start regime a first-of-a-kind machine lives in: at **n_t = 5** labelled target shots the AUC
  rises from **0.62** to **0.68** (a **+0.05** gain), at **n_t = 12** from **0.72** to **0.75**, and the two models
  converge near **0.85** at **n_t = 400**.
- **The operating curve.** At a cold-start budget of **n_t = 12** the ordering on the held-out target is transfer
  (AUC **0.75**) above from-scratch (**0.72**) above source-only (**0.66**): neither source structure nor target data alone
  suffices, so cross-machine transfer is a genuine alignment-plus-adaptation problem, not a mere pooling of data.
- **Honest transfer uncertainty.** Split-conformal recalibration under covariate shift restores distribution-free coverage
  on the shifted target, holding mean absolute miscoverage to about **1%** across nominal levels **0.5 to 0.98**.
- **The governed bridge, serial KFE-CF-SH-178.** No model reaches protective authority by assertion: the gated-promotion
  transition system blocks a non-conforming model, rolls back on injected drift within one gate cycle, and keeps complete
  end-to-end lineage. An extrapolation ledger caps authority where cross-machine support is thin.
- **The forward path, register roadmap A.9.24.** Once several breeders run, federated averaging that shares only model
  updates lifts held-out disruption-warning AUC on a new fleet unit from **0.76** (one unit) to about **0.83** at the
  four-unit fleet, matching a privacy-costly centralised baseline (**0.80**) while raw telemetry never leaves each site.
- **Design point, register anchor KX-L1-A7.** P_fus **85.04 MW**, Q **3.076**, I_p **9.66 MA**, B_0 **8.0 T**, centrepost
  **16.84 T**, R_0 **1.20 m**, aspect ratio **2.5**, triangularity **-0.30**, elongation **2.0**, frozen
  configuration **22021**; the burner plug coil (**26.49 T**) is a distinct magnet of the separate burner product and is
  never conflated with the breeder centrepost.

## The honest findings
1. **The on-machine transfer gain (serial KFE-CF-SH-178).** The quantitative transfer gain over a from-scratch model is a
   pre-registered acceptance target demonstrated on a deterministic synthetic study, not a settled result on the breeder's
   own data, because the breeder has not yet run. Every signal in the transfer, ROC and calibration figures is numerically
   generated from the frozen ledger and a controlled domain-shift model; the study isolates and demonstrates the transfer
   mechanism, while the on-machine gain firms up as the public-tokamak corpus and the breeder's early operating data
   accrue. What is defined and in place now is the governance: the gate, the rollback, the lineage, and the extrapolation
   ledger that bounds authority.
2. **The federated fleet (register roadmap A.9.24).** The fleet-scale result is the easier, later (NOAK-horizon) mirror of
   the day-one bridge, contingent on the fleet existing. Inter-unit build variation is far smaller than the
   public-machine-to-breeder gap, so the adaptability floor is near zero and averaging alone recovers most of the
   achievable gain; the same extrapolation ledger and authority cap still apply per unit.

## Contents of this package
```
KFE-087_README.md             this file
KFE-087_CITATION.cff          machine-readable citation
KFE-087_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-087_RELATED.md            human-readable interlink index
KFE-087_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-087_REPRODUCE.md          environment + step-by-step re-run
KFE-087_DATA_DICTIONARY.md    field definitions for every data file
KFE-087_NOTICE.md             copyright + rights + no-competing-interests
KFE-087_LICENSE               Apache-2.0 (code / scripts)
KFE-087_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-087_CONTACT.md            public contact -> /contact
KFE-087_MANIFEST.txt          file list (generated)
KFE-087_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-087_public_anchors.json
data/     KFE-087_canonical_anchors.csv - KFE-087_transfer.csv - KFE-087_roc.csv - KFE-087_coverage.csv - KFE-087_devices.csv - KFE-087_ledger.csv - KFE-087_fleet.csv - KFE-087_gates.csv/.json
figures/  KFE-087_fig1_transfer.{png,svg} - KFE-087_fig2_coverage.{png,svg} - KFE-087_fig3_ledger.{png,svg} - KFE-087_figures_index.csv
scripts/  KFE-087_make_figures.py - KFE-087_verify_canon.py - KFE-087_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-087_make_figures.py        # regenerate all three figures from data/
python3 KFE-087_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal or
review meta. All numerical values are frozen public-canon anchors, each carrying its serial; the serials resolve in the
Physics De-Risking Register (KFE-001). Public-tokamak data belong to their originating facilities. The breeder makes no
net-electricity claim, and economics is reported separately and is not part of this deposit. The disruption pre-training
and fine-tuning ran on a GPU high-performance-computing campaign; the frozen-anchor evaluation and the deterministic
mechanism study ran on an in-house node, with no hardware model or vendor named and no compute-cost figure reported.

Contact: **https://www.kronosfusionenergy.com/contact**
