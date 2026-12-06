# KFE-023: The Consumable Centrepost

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.16.
DOI **10.5281/zenodo.24546813** (supersedes 10.5281/zenodo.22645704).
Authors: P. I. Ford, R. J. Weggel, C. Weggel. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The centrepost-integrity case for **Hyperion**, the compact negative-triangularity spherical-tokamak breeder. The
slim inboard centrepost that gives a spherical tokamak its compactness also sits closest to the 14 MeV source, and
its high-temperature REBCO conductor reaches its irradiation limit in a small fraction of a full-power year (fpy),
so treating the centrepost as a permanent component is not credible for a 14 MeV breeder. Kronos treats it instead
as a **consumable, scheduled-replacement cartridge** and quantifies the architecture through four coupled analyses
on the frozen design point: the coverage-versus-protection neutronics, the coil structural integrity, a fused
non-voltage quench detector, and the demountable-cartridge swap availability. Together they convert a lifetime
showstopper into a scheduled maintenance line item with a quantified cadence and a quantified availability cost.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to
the frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Coverage-versus-protection trade, gate BR-L1-A13b.** On the 72 cm inboard column a tungsten-carbide shield and
  a beryllium-multiplied breeding mantle compete one for one. Net TBR falls from **1.196** (5 cm shield) to
  **1.097** (40 cm) as centrepost life at the Fischer onset threshold (3.9e22 n/m2) rises from **0.0048** to
  **0.194 fpy**. Net TBR stays above unity across the whole scan, and the binding constraint is centrepost life,
  not breeding.
- **Shield attenuation, gate BR-L1-A13.** The shield also attenuates the displacement-damage rate (0.412 to 0.010
  dpa/fpy) and the centrepost nuclear heating (937 to 20 W, a factor ~47 into the cryogenic budget), with e-folding
  lengths of ~11 cm (damage) and ~9 cm (heat).
- **Iso-elastic mission dial, gate BR-L1-A13b.** Because TBR and flux-per-source are geometry-only, life x source
  is constant exactly; the frozen design-to-mid-current life ratio is **2.25** at the 6.57 MA mid-current point.
- **Full-machine neutron balance, gate BR-L1-A5.** The 1.2e8-history full-machine tally closes to leakage 0.121 and
  reproduces the calibration anchor bit-consistently: net TBR **1.0537**, life 0.199 fpy at the reference split.
- **Coil structural integrity, gate 02.** A wedged-sector finite-element model reproduces the closed-form Lame bore
  membrane hoop stress to **-4.75%** (625.3 vs 656.6 MPa), verifying the reduced-order structural model.
- **Fused quench detection, gate 03.** A fused strain-rate plus magnetization detector triggers at **0.089 s**
  against **3.024 s** for voltage detection, a **2.935 s** protection lead inside the **3.672 MA2s** MIITs budget at
  fused signal-to-noise **322.5**. The in-winding NV-diamond magnetometer carries a **39x** functional-life margin
  over one cartridge life.
- **Scheduled-swap availability, gate 04.** A RAMI renewal model gives a plant availability of **0.5825** (dedicated
  outage) rising to **0.5904** (merged with scheduled maintenance), and 0.6382 / 0.6477 at the longer mid-current
  cadence. All four sit honestly below a continuous-duty reference of 0.69; the merge is the single largest
  controllable lever.
- **Design point, gate BR-L1-A12.** I_p 9.66 MA, B_0 8.0 T, centrepost peak 16.84 T, R_0 1.20 m, aspect ratio 2.5,
  delta -0.30, kappa 2.0, Q 3.076, P_fus 85.04 MW, H_98 ~ 1. The breeder centrepost governs at 16.84 T and must
  never be conflated with the distinct 26.49 T burner plug coil.

## The honest finding
The one open engineering item is the in-winding NV sensor's neutron tolerance: the analytical sensitivity assumes
an ensemble coherence and contrast that will degrade under the high background field, cryogenic operation, and
fast-neutron creation of NV centres in the diamond. The mitigation is quantified, the functional-life requirement
is met with a factor 39 margin over one cartridge life (0.22 fpy design, 0.496 fpy mid-current) and the fused
detector retains its precursor advantage with the NV channel heavily degraded, but a dedicated NV neutron-tolerance
study (irradiation plus first-principles charge-state modelling) is the follow-on that closes it. It is flagged
openly rather than buried.

## Contents of this package
```
KFE-023_README.md             this file
KFE-023_CITATION.cff          machine-readable citation
KFE-023_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-023_RELATED.md            human-readable interlink index
KFE-023_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-023_REPRODUCE.md          environment + step-by-step re-run
KFE-023_DATA_DICTIONARY.md    field definitions for every data file
KFE-023_NOTICE.md             copyright + rights + no-competing-interests
KFE-023_LICENSE               Apache-2.0 (code / scripts)
KFE-023_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-023_CONTACT.md            public contact -> /contact
KFE-023_MANIFEST.txt          file list (generated)
KFE-023_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-023_public_anchors.json
data/     KFE-023_canonical_anchors.csv - KFE-023_trade.csv - KFE-023_quench.csv - KFE-023_rami.csv - KFE-023_gates.csv/.json
figures/  KFE-023_fig1_trade.{png,svg} - KFE-023_fig2_quench.{png,svg} - KFE-023_fig3_rami.{png,svg} - KFE-023_figures_index.csv
scripts/  KFE-023_make_figures.py - KFE-023_verify_canon.py - KFE-023_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-023_make_figures.py        # regenerate all three figures from data/
python3 KFE-023_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no
legal or review meta. All numerical values are frozen public-canon design-point anchors, each carrying its gate
serial; the neutronics serials resolve in the Physics De-Risking Register (KFE-001). The breeder makes no
net-electricity claim, and economics is reported separately and is not part of this deposit. The computationally
dominant neutron-transport and structural sweeps ran on a GPU high-performance-computing campaign; the deterministic
protection and availability integrations were cross-checked on an in-house verification node, with no hardware
model or vendor named.

Contact: **https://www.kronosfusionenergy.com/contact**
