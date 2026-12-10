# KFE-034: Nuclear-Data Uncertainty Quantification for Tritium Breeding

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.27.
DOI **10.5281/zenodo.24546834** (supersedes 10.5281/zenodo.22645777).
Authors: P. I. Ford, G. L. Kulcinski. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
The nuclear-data tolerance on the tritium breeding ratio (TBR) of **Hyperion**, the compact negative-triangularity
spherical-tokamak breeder. A TBR is only as trustworthy as the cross-sections that produced it, and a design that
quotes a TBR without an error bar is quoting a point without a tolerance. This record answers the sharp question in
the title: of the hundreds of reaction channels a Monte-Carlo transport calculation samples, which ones actually set
the error bar on the breeding ratio? Processing evaluated (ENDF/B-VIII.0) and default-model (TALYS) cross-sections
identically through NJOY21 and transporting both through the same three-dimensional OpenMC geometry, the two
breeding-relevant light channels, Li-7(n,n't) and Be-9(n,2n), show a 55 to 66 per cent model-form spread at
14.06 MeV against about 15 per cent on the heavy structural multiplier, and carry about 95 per cent of the model-form
variance on the TBR. The error bar is set by a two-channel subspace of the full nuclear-data vector.

This is a **presentation and packaging** release of the public baseline, with minor corrections to wording and stated values. Every public number is held exactly to the
frozen v1 deposit; nothing is re-derived, and no value is changed.

## The headline anchors (public canon)
- **Channel-resolved model spread, gate BR-L2-A28.** At 14.06 MeV, Li-7(n,n't) diverges by **-66.1%** (TALYS
  **102.00 mb** vs ENDF/B-VIII.0 **301.32 mb**) and Be-9(n,2n) by **-55.1%** (TALYS **217.66 mb** vs **485.10 mb**),
  against only **-15.5%** on the heavy structural W-184(n,2n) (1766.8 mb vs 2090.6 mb). The trace W-184(n,gamma)
  channel's large +72.3% spread sits on an ~1 mb cross-section and does not propagate.
- **Variance partition, gate BR-L2-A28.** Li-7(n,n't) and Be-9(n,2n) together carry about **95%** of the model-form
  variance on the TBR; the voluminous structural data carries the residual few per cent.
- **The usable band, gate BR-L2-A28.** Evaluated covariances give an about **+/- 3%** tolerance around the
  canon-anchor TBR **1.189**, comfortably clearing the **1.05** self-sufficiency floor; model defaults give an
  unusable about +/- 50% band. The largest tritium producer, Li-6(n,t) (representative sensitivity **0.86**), is an
  evaluated standard of the few-per-cent class.
- **Code path is not the band, gate BR-L2-A28.** ENDF/B-VIII.0 versus FENDL-3.2 reproduce the net TBR to **0.3%**,
  two orders of magnitude below the model-form spread. Reference transport: 1.2 x 10^8 OpenMC histories, leakage
  fraction 0.121, 74.6 MW neutron heating for the literal blanket recipe (net TBR 1.026).
- **Design point, gate BR-L1-A12.** I_p 9.66 MA, B_0 8.0 T, R_0 1.20 m, aspect ratio 2.5, delta -0.30, kappa 2.0,
  Q 3.076, P_fus 85.04 MW; monoenergetic D-T source at 14.06 MeV.

## The honest finding
The TALYS-versus-ENDF spread is a conservative **model-form proxy**, not a full covariance propagation. A complete
uncertainty budget would sample the evaluated covariance matrices of ENDF/B-VIII.0 directly, either by the
deterministic sandwich rule with the full block covariance or by Total-Monte-Carlo random sampling of the data, and
would resolve the cross-channel covariance terms the proxy neglects (gate BR-L2-A28). It does not change the central
value, which remains the ENDF/B-VIII.0 transport result. We report it as an open gate rather than a solved number.

## Contents of this package
```
KFE-034_README.md             this file
KFE-034_CITATION.cff          machine-readable citation
KFE-034_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-034_RELATED.md            human-readable interlink index
KFE-034_PROVENANCE.md         codes, canon anchor, firewall, v1->v2 changelog
KFE-034_REPRODUCE.md          environment + step-by-step re-run
KFE-034_DATA_DICTIONARY.md    field definitions for every data file
KFE-034_NOTICE.md             copyright + rights + no-competing-interests
KFE-034_LICENSE               Apache-2.0 (code / scripts)
KFE-034_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-034_CONTACT.md            public contact -> /contact
KFE-034_MANIFEST.txt          file list (generated)
KFE-034_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-034_public_anchors.json
data/     KFE-034_canonical_anchors.csv · KFE-034_channels.csv · KFE-034_plane.csv · KFE-034_bands.csv · KFE-034_gates.csv/.json
figures/  KFE-034_fig1_spread.{png,svg} · KFE-034_fig2_plane.{png,svg} · KFE-034_fig3_bands.{png,svg} · KFE-034_figures_index.csv
scripts/  KFE-034_make_figures.py · KFE-034_verify_canon.py · KFE-034_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-034_make_figures.py        # regenerate all three figures from data/
python3 KFE-034_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no
legal or review meta. All numerical values are frozen public-canon anchors, each carrying its gate serial; the
serials resolve in the Physics De-Risking Register (KFE-001). The breeder makes no net-electricity claim, and
economics is reported separately and is not part of this deposit. The first-principles processing and transport ran
on a GPU high-performance-computing campaign; the sensitivity and sandwich-rule evaluations were cross-checked on an
in-house verification node, with no hardware model or vendor named.

Contact: **https://www.kronosfusionenergy.com/contact**
