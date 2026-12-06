# KFE-026: Fused Strain-Rate and Magnetization Quench Detection with In-Winding NV-Diamond Sensing

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.19.
DOI **10.5281/zenodo.24546816** (supersedes 10.5281/zenodo.22645752).
Authors: P. I. Ford, R. J. Weggel, C. Weggel. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The magnet-protection case for **Hyperion**, the compact negative-triangularity spherical-tokamak breeder, and its
no-insulation (NI) REBCO magnets. The unsolved protection problem of high-temperature-superconductor fusion magnets
is that NI REBCO windings quench too slowly for terminal-voltage detection to act before the local hot spot reaches
a damaging temperature: the normal zone propagates at millimetres per second, so the resistive voltage stays small
while the deposited energy climbs. This record formalises a fused detector that does not wait for voltage. Two
prompt, physically independent precursors are read inside the winding, the mechanical **strain-rate** transient as
the normal zone expands and the local **magnetization** change as the screening current redistributes, each reduced
to a matched-filter window statistic and combined in quadrature. The magnetization channel is supplied by an
in-winding ensemble nitrogen-vacancy (NV) diamond magnetometer that reads field (Zeeman) and strain
(zero-field-splitting) in one front end.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Fused detector, gate KX-L1-A20.** On a frozen 2e4-trial-per-class synthetic study in a deliberately hard,
  weak-fault regime, the fused detector reaches an area under the receiver-operating characteristic (ROC) of
  **0.992**, against 0.976 for magnetization and 0.921 for strain alone, and a true-positive rate of **0.857** at
  the 1% false-positive rate a protection trip demands, against 0.671 and 0.372 for the single channels. The
  matched-filter window statistics 2.00 (strain) and 2.78 (magnetization) combine in quadrature to **3.38** fused.
- **In-winding NV sensor, gate KX-L1-A22.** A conservative in-winding ensemble is shot-noise limited at
  **0.189 pT/sqrt(Hz)** at 125 kHz bandwidth (gyromagnetic ratio 28.03 GHz/T). The 100 mT full-turn screening shed
  at a 2 mm standoff stands a per-shot signal-to-noise ratio of order **1.5e9**, single-shot detectable in one 4 us
  Ramsey shot; one ensemble reads field and strain.
- **MIITs lead, register item 36.** Against the strong-regime timing anchor the fused precursor provides **47.2 ms**
  of usable lead versus **2.6 ms** for terminal-voltage detection, an ~18x lead on the fastest magnet-protection
  channel, which moves the adiabatic hot-spot temperature back under the conductor limit.
- **Two distinct magnets, gate KX-L1-A15.** At a design tape current of 80 A, the breeder centrepost (16.84 T) holds
  a design-current margin of 49.5 K (load fraction 0.27, critical current 293.8 A/tape) and the separate burner plug
  (26.49 T) a margin of 37.1 K (0.43, 184.3 A/tape); each magnet is modelled on its own critical surface.
- **NV neutron-degradation retention, gate KFE-CF-SH-037.** With a healthy NV the fused detector holds AUC 0.992;
  losing the NV channel falls back to the strain-only 0.921; the model-fusion backup (a graph-neural-network
  reconstructor, AUC 0.980, KX-L1-A12) retains precursor AUC >= **0.95** with the NV channel degraded by up to **39x**.
- **Design point.** I_p 9.66 MA, B_0 8.0 T, centrepost 16.84 T, R_0 1.20 m, aspect ratio 2.5, delta -0.30,
  Q 3.076, P_fus 85.04 MW; D-T source 14 MeV; breeder damage anchor ~19 dpa per full-power year.

## The honest finding
The detection metrics are twin-synthetic and the sensor metrics analytical. The confirming measurement is a
coil-prototype hardware-in-the-loop bench (open), and the one open engineering item is the in-winding NV sensor's
neutron tolerance: the analytical sensitivity assumes a dephasing time and contrast that will degrade under the high
background field, cryogenic operation, and neutron irradiation of the diamond. The mitigation is threefold and is
itself a registered work item (KFE-CF-SH-037): shielded siting, a replaceable sensor cartridge matched to the
consumable-centrepost swap cadence, and the model-fusion backup that retains precursor AUC >= 0.95 even with the NV
channel degraded by up to 39x. A dedicated NV neutron-tolerance study is the follow-on that closes this item.
Nothing here is claimed as a qualified hardware protection system; it is a protection architecture at the
model-and-bench stage, stated as such.

## Contents of this package
```
KFE-026_README.md             this file
KFE-026_CITATION.cff          machine-readable citation
KFE-026_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-026_RELATED.md            human-readable interlink index
KFE-026_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-026_REPRODUCE.md          environment + step-by-step re-run
KFE-026_DATA_DICTIONARY.md    field definitions for every data file
KFE-026_NOTICE.md             copyright + rights + no-competing-interests
KFE-026_LICENSE               Apache-2.0 (code / scripts)
KFE-026_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-026_CONTACT.md            public contact -> /contact
KFE-026_MANIFEST.txt          file list (generated)
KFE-026_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-026_public_anchors.json
data/     KFE-026_canonical_anchors.csv · KFE-026_roc.csv · KFE-026_nvsensor.csv · KFE-026_retention.csv · KFE-026_magnets.csv · KFE-026_gates.csv/.json
figures/  KFE-026_fig1_roc.{png,svg} · KFE-026_fig2_nv.{png,svg} · KFE-026_fig3_retention.{png,svg} · KFE-026_figures_index.csv
scripts/  KFE-026_make_figures.py · KFE-026_verify_canon.py · KFE-026_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-026_make_figures.py        # regenerate all three figures from data/
python3 KFE-026_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no
legal or review meta. All numerical values are frozen public-canon design-point anchors, each carrying its register
serial; the serials resolve in the Physics De-Risking Register (KFE-001). The breeder makes no net-electricity claim,
and economics is reported separately and is not part of this deposit. The computationally dominant detection
synthesis and the graph-neural-network reconstructor ran on a GPU high-performance-computing campaign; the
sensor-model and load-line evaluations were cross-checked on an in-house verification node, with no hardware model or
vendor named.

Contact: **https://www.kronosfusionenergy.com/contact**
