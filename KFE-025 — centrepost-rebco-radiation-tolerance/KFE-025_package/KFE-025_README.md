# KFE-025: First-Principles Radiation Tolerance of Centrepost REBCO

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.18.
DOI **10.5281/zenodo.24546815** (supersedes 10.5281/zenodo.22645923).
Authors: P. I. Ford, G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The first-principles irradiation-lifetime case for the consumable REBCO centrepost of **Hyperion**, the compact
negative-triangularity spherical-tokamak breeder. The centrepost carries the machine's peak field of 16.84 T inside
its harshest neutron environment, so the conductor's irradiation lifetime, not stress and not quench, sets how often
the plant is opened. This record poses the lifetime question as a coupled multiscale problem and solves it from
first principles: steady 14 MeV neutron transport supplies the fast flux and the primary-knock-on-atom spectrum; a
displacement-cascade molecular-dynamics treatment with a machine-learned interatomic potential and an NRT/arc-dpa
model converts that spectrum into surviving-defect statistics resolved by sublattice; a DFT+U treatment of the
correlated Cu 3d / O 2p manifold fixes the chain-oxygen-vacancy energetics; and a hole-doping dome maps chain-oxygen
loss onto the critical temperature and current.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Break-even fluence, gate BR-SX-04.** A 4,000-sample Monte-Carlo composition screen finds an un-doped YBCO tape
  reaches its critical-current break-even fluence at **5.64e22 n/m2**, a factor **1.48** above the
  artificial-pinning-center (APC) grade at **3.82e22 n/m2**; the APC grade sits essentially on the frozen 3.9e22
  operational limit, and the ordering un-doped > APC holds in **100%** of samples.
- **Oxygen sublattice is the sink, gate BR-SX-04.** The displacement analysis localises **~78%** of surviving
  lattice displacements on the oxygen sublattice, naming chain-oxygen disorder, not cation knock-ons, as the
  lifetime-limiting channel. The lower oxygen threshold displacement energy (~20 eV, against ~40 eV for the cations)
  is one reason.
- **Electronic-structure anchor, gate BR-SX-04.** A converged pristine YBCO DFT+U cell at **-2907.082 Ry** (below
  1e-6 Ry/atom) is the reference from which the chain-oxygen-vacancy formation energies are computed.
- **Lifetime lever, gate BR-SX-12.** At fixed centrepost flux the break-even advantage extends the design centrepost
  life from ~**0.199 fpy** to ~**0.29 fpy** at the same 16.84 T field, lowering the opened-machine swap cadence in
  proportion.
- **Design point, gate BR-L1-A12.** I_p 9.66 MA, B_0 8.0 T, centrepost 16.84 T, R_0 1.20 m, aspect ratio 2.5,
  delta -0.30, kappa 2.0, Q 3.076, P_fus 85.04 MW; first-wall displacement rate 19.66 dpa/fpy under 14 MeV loading
  (gate BR-SX-02).

## The honest reconciliation
Radiation tolerance is a distinct metric from the **end-of-life in-field Ic margin** at the full 16.84 T operating
point (gate BOM-03). On that competing metric the un-doped grade falls to **1.23**, below a **1.30** floor, while
the APC grade holds **1.80**. The two are not in contradiction; they measure different things, and this record
resolves the radiation-tolerance metric and its mechanism while leaving the in-field-margin trade to the
conductor-and-winding basis (KFE-005) where the full load-line and qualification lots live. The one open
first-principles item is carried openly: the charge-state-resolved chain-oxygen-vacancy formation energies and the
full YBCO displacement-cascade MD (gate BR-SXD-03) are computed from the already-converged pristine DFT+U cell;
staged. The anchor is set, so the extension is a defined computation. The 4,000-sample composition ordering and the
oxygen-sublattice localisation do not depend on it.

## Contents of this package
```
KFE-025_README.md             this file
KFE-025_CITATION.cff          machine-readable citation
KFE-025_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-025_RELATED.md            human-readable interlink index
KFE-025_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-025_REPRODUCE.md          environment + step-by-step re-run
KFE-025_DATA_DICTIONARY.md    field definitions for every data file
KFE-025_NOTICE.md             copyright + rights + no-competing-interests
KFE-025_LICENSE               Apache-2.0 (code / scripts)
KFE-025_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-025_CONTACT.md            public contact -> /contact
KFE-025_MANIFEST.txt          file list (generated)
KFE-025_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-025_public_anchors.json
data/     KFE-025_canonical_anchors.csv · KFE-025_breakeven.csv · KFE-025_partition.csv · KFE-025_infield_margin.csv · KFE-025_gates.csv/.json
figures/  KFE-025_fig1_breakeven.{png,svg} · KFE-025_fig2_partition.{png,svg} · KFE-025_fig3_infield_margin.{png,svg} · KFE-025_figures_index.csv
scripts/  KFE-025_make_figures.py · KFE-025_verify_canon.py · KFE-025_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-025_make_figures.py        # regenerate all three figures from data/
python3 KFE-025_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no
legal or review meta. All numerical values are frozen public-canon design-point anchors, each carrying its gate
serial; the serials resolve in the Physics De-Risking Register (KFE-001). The breeder makes no net-electricity
claim, and economics is reported separately and is not part of this deposit. The computationally dominant cascade-MD
and transport stages ran on a GPU high-performance-computing campaign; the DFT+U anchor and the composition screen
were cross-checked on an in-house verification node, with no hardware model or vendor named.

Contact: **https://www.kronosfusionenergy.com/contact**
