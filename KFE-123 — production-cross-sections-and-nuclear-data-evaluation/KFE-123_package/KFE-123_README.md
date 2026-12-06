# KFE-123: Production Cross-Sections and Nuclear-Data Evaluation for Fusion-Neutron Isotope Routes

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.116.
DOI **10.5281/zenodo.24613602**.
Author: P. I. Ford. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
An **original** methodology record that sets out, on established public nuclear data, how the production cross sections behind
the fusion-neutron isotope routes are evaluated. The isotope routes on a 14.1 MeV DT source stand or fall on the quality of the
underlying cross sections, which Kronos does not own: they are the public property of the international nuclear-data community.
The method takes the evaluated excitation functions from several public libraries (ENDF/B-VIII.0, TENDL-2021, JEFF-3.3, JENDL-5,
IRDFF-II), benchmarks them against the EXFOR measurement database and the IAEA neutron standards, and spectrum-averages them for
the key (n,2n), (n,p) and (n,gamma) channels.

**This edition reports the ENDF/B-VIII.0 evaluation.** The eight fast production and reference channels are read directly from the
official ENDF/B-VIII.0 files (NNDC, Brookhaven) with the scripts in `scripts/`. The intercomparison against TENDL-2021, JEFF-3.3,
JENDL-5 and IRDFF-II, the EXFOR benchmarking, and the data-quality ladder built on cross-library spread are the next step and have
**not** been performed here. No cross-library spread is reported. **No Kronos-specific or fabricated cross section is used or
claimed anywhere.**

## The headline points
- **A 14.1 MeV neutron source.** At the public canon design point Hyperion runs fusion power **85.04 MW** at gain **3.076** and
  plasma current **9.66 MA**; about **0.800** of the fusion power (**67.79 MW**) leaves as **14.1 MeV** DT neutrons. Hyperion is
  strictly a neutron source with a fuel mission, never a net-electricity claim (BR-OUT-3).
- **ENDF/B-VIII.0 at the DT line.** At 14.1 MeV: 100Mo(n,2n)99Mo **1.49 b**, 90Zr(n,2n)89Zr **0.62 b**, 58Ni(n,p)58Co
  **0.34 b**, 32S(n,p)32P **0.25 b**, 64Zn(n,p)64Cu **0.17 b**, 47Ti(n,p)47Sc **0.145 b**, the 27Al(n,alpha)24Na reference
  **121 mb**, and 67Zn(n,p)67Cu **44 mb**.
- **Spectrum-averaged.** Folding each curve with a Gaussian DT line (FWHM 0.25 MeV) changes the value by less than 0.1% on all
  eight channels; the averaging matters once a target position also sees down-scattered neutrons.
- **The molybdenum-99 channel sits near its maximum.** 100Mo(n,2n)99Mo is 1.49 b at 14.1 MeV against a broad maximum of about
  1.52 b at 15 MeV, so its value is insensitive to the exact source energy. 90Zr(n,2n)89Zr, by contrast, is still rising steeply
  at 14.1 MeV (threshold about 12 MeV).
- **Intercomparison pending.** The multi-library comparison and the data-quality ladder need TENDL-2021, JEFF-3.3, JENDL-5 and
  IRDFF-II and are the next step.

## The honest limits
- **Copper-67 is the weak point.** 67Zn(n,p)67Cu is the smallest of the fast channels, about **44 mb** at 14.1 MeV in
  ENDF/B-VIII.0, rising slowly to about 48 mb at 16 to 18 MeV, and it is sparsely measured. Any serious pursuit of this
  therapeutic route would begin with new measurements.
- **One library so far.** Every fast-channel value is ENDF/B-VIII.0 alone; without the other libraries there is no cross-library
  measure of how well each channel is known.
- **The (n,gamma) routes need a moderated field.** Radiative-capture routes (Lu-177, Ho-166, W-187, low-SA Mo-99) are
  thermal-spectrum; at 14.1 MeV capture is of order a millibarn. Their thermal values are quoted, not re-derived in this rebuild
  (no resonance reconstruction was performed).

## Contents of this package
```
KFE-123_README.md             this file
KFE-123_CITATION.cff          machine-readable citation
KFE-123_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-123_RELATED.md            human-readable interlink index
KFE-123_PROVENANCE.md         sources, grounding, validation standard
KFE-123_REPRODUCE.md          environment + step-by-step re-run
KFE-123_DATA_DICTIONARY.md    field definitions for every data file
KFE-123_NOTICE.md             copyright + rights + no-competing-interests
KFE-123_LICENSE               Apache-2.0 (code / scripts)
KFE-123_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-123_CONTACT.md            public contact -> /contact
KFE-123_MANIFEST.txt          file list (generated)
KFE-123_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-123_public_anchors.json
data/     KFE-123_canonical_anchors.csv · KFE-123_channels.csv · KFE-123_xsec_n2n_Mo100.csv · KFE-123_xsec_np_Zn67.csv · KFE-123_sigma_14MeV.csv · KFE-123_gates.csv/.json
figures/  KFE-123_fig1_n2n.{png,svg} · KFE-123_fig2_np.{png,svg} · KFE-123_fig3_sigma14.{png,svg} · KFE-123_figures_index.csv
scripts/  KFE-123_make_figures.py · KFE-123_verify_canon.py · KFE-123_reproduce.ipynb · KFE-123_endf_read.py · KFE-123_endf_build.py
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-123_make_figures.py        # regenerate all three figures from data/
python3 KFE-123_verify_canon.py        # confirm public canon + evaluated-library anchors + competing-interests line

# optional: rebuild the ENDF/B-VIII.0 data from the official files (not redistributed here)
# download ENDF-B-VIII.0_neutrons.zip from https://www.nndc.bnl.gov/endf-b8.0/ and unzip it, then
python3 KFE-123_endf_build.py /path/to/endf_files /path/to/output
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal or review
meta. The Kronos performance values are frozen public-canon anchors, each carrying its serial; the breeder serials resolve in the
Physics De-Risking Register (KFE-001). All fast-channel cross sections are ENDF/B-VIII.0 evaluated data read from the official NNDC
files; the thermal capture values are quoted. The breeder (Hyperion) is the 14.1 MeV neutron source whose
spectrum opens these channels, with a fuel mission and no net-electricity claim. No Kronos-specific cross section is measured or
claimed, and production capacity, economics and siting are reported separately and are not part of this deposit.

Contact: **https://www.kronosfusionenergy.com/contact**
