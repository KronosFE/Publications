# KFE-120: Neutron Source-Term and Spectrum Characterization of the Hyperion Breeder as an Isotope Driver

Kronos Fusion Energy, **December 2026 Edition (v2)**. Canonical paper 2.113.
DOI **10.5281/zenodo.24613594**.
Author: P. I. Ford. License: CC-BY-4.0 (data, figures, text) + Apache-2.0 (code).

## What this is
An **original** record that characterizes the **Hyperion** breeder, a compact spherical tokamak, as a neutron source for
isotope production, on established public physics. A neutron source is defined as much by the energy of its neutrons as by
their number, so this record sets out the source term that follows from the public canon fusion power, the 14.1 MeV birth
energy and its Doppler broadening, the way that single birth line becomes a full in-vessel spectrum, the reaction windows that
spectrum can drive, and how the irradiation position tailors the available spectrum.

This is a **public-baseline** record. Every quantitative value is either public canon, established public physics cited to its
source, or a clearly-labelled representative or conceptual estimate from public physics. **No absolute in-vessel flux or
measured spectrum for any Kronos machine is reported anywhere.** Hyperion is treated throughout strictly as a neutron source.

## The headline points
- **A bright source term.** At the public canon design point Hyperion runs fusion power **85.04 MW** at gain **3.076** and
  plasma current **9.66 MA**; about **0.800** of the fusion power (**67.79 MW**) leaves as **14.1 MeV** DT neutrons. Dividing
  85.04 MW by the 17.59 MeV released per DT reaction gives of order **3e19** neutrons per second, an order-of-magnitude figure
  that follows directly from public canon and is not a measured yield (BR-OUT-3).
- **Born essentially monoenergetic at 14.1 MeV.** DT fusion releases **17.59 MeV** as a **3.5 MeV** alpha, confined in the
  plasma, and a **14.1 MeV** neutron that escapes, so the neutron carries about 0.800 of the fusion power (DT kinematics).
- **A Doppler-broadened birth line.** The 14.1 MeV line is broadened by the ion thermal motion to a full width at half maximum
  of about **177** times the square root of the ion temperature in keV (Brysk 1973), of order **0.5 to 0.8 MeV** for a 10 to
  20 keV plasma: negligible for driving reactions, and a plasma diagnostic in its own right.
- **A single line becomes a full spectrum.** In the vessel the birth line develops into a sharp 14 MeV peak on an inelastic
  and elastic shoulder, a 1/E slowing-down tail, and a position-dependent thermal component, spanning more than ten decades of
  energy (standard neutron transport).
- **The 14 MeV component opens windows a reactor cannot reach.** Capture (n,gamma) is thermal; (n,p) and (n,alpha) open above
  a few MeV; and the neutron-multiplying (n,2n) and (n,3n) channels have thresholds of about **8 to 11** and **11 to 15 MeV**,
  on the DT line, closed to a thermal or fission-spectrum source (ENDF/B-VIII.0, IRDFF-II, FENDL).
- **Position tailors the spectrum.** The 14 MeV peak fraction is largest at the first wall and falls monotonically with depth
  as the thermal fraction grows, so a target station can be placed to favour (n,2n) or (n,gamma) from the same machine. A
  clearly-labelled conceptual trend, not an absolute position-flux map.

## The honest limit
The in-vessel spectra, the birth-line widths and the position trend are **representative shapes** from public transport
physics and the evaluated libraries, drawn to show the structure a target would see; they are not a measured Kronos flux or
spectrum. The absolute flux magnitude, the target-station placement and its heat removal, and the facility capacity, economics
and siting are programme-level matters outside this public-baseline deposit.

## Contents of this package
```
KFE-120_README.md             this file
KFE-120_CITATION.cff          machine-readable citation
KFE-120_metadata.json         DataCite metadata + relatedIdentifiers (interlinking)
KFE-120_RELATED.md            human-readable interlink index
KFE-120_PROVENANCE.md         sources, grounding, validation standard
KFE-120_REPRODUCE.md          environment + step-by-step re-run
KFE-120_DATA_DICTIONARY.md    field definitions for every data file
KFE-120_NOTICE.md             copyright + rights + no-competing-interests
KFE-120_LICENSE               Apache-2.0 (code / scripts)
KFE-120_LICENSE-DATA          CC-BY-4.0 (data / figures / text)
KFE-120_CONTACT.md            public contact -> /contact
KFE-120_MANIFEST.txt          file list (generated)
KFE-120_CHECKSUMS.sha256      integrity hashes (generated)
inputs/   KFE-120_public_anchors.json
data/     KFE-120_canonical_anchors.csv · KFE-120_spectrum.csv · KFE-120_reactions.csv · KFE-120_position.csv · KFE-120_broadening.csv · KFE-120_gates.csv/.json
figures/  KFE-120_fig1_birthline.{png,svg} · KFE-120_fig2_spectrum.{png,svg} · KFE-120_fig3_windows.{png,svg} · KFE-120_fig4_position.{png,svg} · KFE-120_figures_index.csv
scripts/  KFE-120_make_figures.py · KFE-120_verify_canon.py · KFE-120_reproduce.ipynb
```

## Quick start
```bash
cd scripts
python3 -m pip install matplotlib      # only dependency
python3 KFE-120_make_figures.py        # regenerate all three figures from data/
python3 KFE-120_verify_canon.py        # confirm public canon + competing-interests line
```

## Scope and firewall
Public baseline only. This package contains no financial, supply-chain, or intellectual-property content, and no legal or
review meta. The Kronos performance values are frozen public-canon anchors, each carrying its serial; the breeder serials
resolve in the Physics De-Risking Register (KFE-001). The spectral and reaction physics are established public values cited to
DT reaction kinematics, Brysk (1973), and the ENDF/B-VIII.0, IRDFF-II and FENDL evaluations. The breeder (Hyperion) is treated
strictly as a neutron source, with a fuel mission and no net-electricity claim. No absolute in-vessel flux or measured spectrum
for any Kronos machine is reported, and absolute capacity, economics and siting are reported separately and are not part of
this deposit.

Contact: **https://www.kronosfusionenergy.com/contact**
