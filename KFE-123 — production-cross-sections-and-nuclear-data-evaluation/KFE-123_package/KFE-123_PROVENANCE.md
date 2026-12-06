# Provenance & validation, KFE-123

## Source of the numbers
This is an **original** methodology record, not a re-run of a frozen simulation, and it is a record *about* public nuclear data.
Its numbers come from two clearly separated places, and the record keeps them separate throughout.

**Public canon (Kronos performance).** The breeder performance values are frozen public-canon anchors, carried verbatim from the
Kronos public freeze with their serials attached: fusion power 85.04 MW and gain Q 3.076 and plasma current 9.66 MA (BR-L1-A1);
neutron power 67.79 MW, about 0.800 of the fusion power, carried by 14.1 MeV DT neutrons (BR-OUT-3); and the negative triangularity
-0.30 (BR-L1-A7). The serials resolve in the Physics De-Risking Register (KFE-001). The breeder appears only as the 14.1 MeV
neutron source whose spectrum opens the reaction channels; it is not a net-electricity claim.

**Public evaluated nuclear data (ENDF/B-VIII.0, read 2026-12-02).** Every fast-channel cross section in this package is
ENDF/B-VIII.0 evaluated data (Brown et al. 2018), read directly from the official ENDF-6 neutron files distributed by the National
Nuclear Data Center at Brookhaven National Laboratory (https://www.nndc.bnl.gov/endf-b8.0/, file `ENDF-B-VIII.0_neutrons.zip`).
The files were read on 2026-12-02 with the two scripts included here:
- `scripts/KFE-123_endf_read.py`: a minimal ENDF-6 MF3 reader (pointwise cross section for a given MT, ENDF interpolation laws 1-5).
- `scripts/KFE-123_endf_build.py`: evaluates the eight channels (MT16 (n,2n), MT103 (n,p), MT107 (n,alpha)) at 14.1 MeV, averages
  them over a Gaussian DT line centred at 14.1 MeV with FWHM 0.25 MeV, and samples each excitation curve from 1 to 20 MeV in
  0.5 MeV steps.

The ENDF files themselves are not redistributed in this package; they are freely available from the NNDC at the address above.
Running the build script on them reproduces `data/KFE-123_sigma_14MeV.csv` and the two curve files exactly.

ENDF/B-VIII.0 at 14.1 MeV (pointwise / DT-line average, mb): 100Mo(n,2n)99Mo 1492.5 / 1492.4; 90Zr(n,2n)89Zr 617.2 / 616.9;
58Ni(n,p)58Co 343.2 / 343.3; 32S(n,p)32P 249.1 / 249.1; 64Zn(n,p)64Cu 170.9 / 170.9; 47Ti(n,p)47Sc 145.0 / 144.9;
27Al(n,alpha)24Na 121.2 / 121.1; 67Zn(n,p)67Cu 43.9 / 43.9.

**Quoted thermal values.** The thermal (n,gamma) capture values (98Mo(n,gamma)99Mo 0.13 b; 176Lu(n,gamma)177Lu about 2065 b;
186W 38.1 b; 165Ho 61.2 b) are quoted from the public libraries and were not re-derived in this rebuild: no resonance
reconstruction was performed.

**What has not been done.** The method intercompares ENDF/B-VIII.0 with TENDL-2021 (Koning et al.), JEFF-3.3 (Plompen et al.
2020), JENDL-5 (Iwamoto et al. 2023) and the IRDFF-II dosimetry and fusion file (Trkov, Griffin, Simakov et al. 2020), benchmarks
each curve against EXFOR (Otuka et al. 2014), and grades each channel by cross-library spread. Those four libraries were not
obtained for this edition, so no intercomparison, no EXFOR benchmarking, no cross-library spread and no data-quality ladder are
reported. That work is the next step.

## How the evidence was produced
This record stands on the public nuclear-data stack, married to the Kronos code family (KODEX).

| Domain | Code / library | Role |
|--------|----------------|------|
| Evaluated cross sections | ENDF/B-VIII.0 (read here); TENDL-2021, JEFF-3.3, JENDL-5, IRDFF-II (next step) | the (n,2n), (n,p) and (n,gamma) excitation functions |
| ENDF-6 reading | `KFE-123_endf_read.py`, `KFE-123_endf_build.py` (this package) | MF3 pointwise values, DT-line average, excitation curves |
| Experimental data | EXFOR | the measurements the evaluations are to be benchmarked against (next step) |
| Standards | IAEA neutron cross-section standards | 27Al(n,alpha)24Na as the 14 MeV anchor |
| Processing / covariances | NJOY, SANDY (type) | reconstruction and covariance handling of the evaluated data |
| Spectrum-averaging | OpenMC (type) | folding the pointwise data with a representative 14.1 MeV field |
| Kronos families | KISO (isotope), KBENCH (benchmarking) | drive the public engines; published at github.com/KronosFE/kronos-ml |

The figures in this package are regenerated from the ENDF/B-VIII.0 data by `scripts/KFE-123_make_figures.py`; the two
excitation curves and the 14.1 MeV bar chart read directly from the CSVs in `data/`.

## Validation standard
Two explicit tiers, never conflated:
- **Established**: a value read directly from the official ENDF/B-VIII.0 files with the included scripts, or a figure that follows
  directly from public canon (the 14.1 MeV source from 85.04 MW; the eight 14.1 MeV cross sections; the DT-line average).
- **Honest finding or pending step**: a real weak point in the public data (67Zn(n,p)67Cu, the smallest and most sparsely measured
  fast channel), a structural caveat (the thermal-spectrum (n,gamma) family), or a step of the method not yet carried out (the
  multi-library intercomparison and EXFOR benchmarking). None is a Kronos result.

## The honest gate
1. **No Kronos-specific cross section.** Every fast-channel value is ENDF/B-VIII.0 evaluated data, read and cited. No cross section
   is measured, fitted, or claimed by Kronos.
2. **One library.** The intercomparison against TENDL-2021, JEFF-3.3, JENDL-5 and IRDFF-II has not been performed; no
   cross-library spread is claimed.
3. **Copper-67 is thin.** 67Zn(n,p)67Cu is about 44 mb at 14.1 MeV in ENDF/B-VIII.0, the smallest of the fast channels, and is
   sparsely measured.
4. **The (n,gamma) family is thermal.** Radiative-capture routes are large only at thermal energies; at 14.1 MeV they are of order
   a millibarn, so a fusion source needs a moderated field to use them. Their thermal values are quoted, not re-derived here.

## Firewall (public-safe by construction)
This package is a public, public-baseline record. It contains no financials, no supply-chain or procurement specifics, no
intellectual-property framing, and no legal or review meta. Compute and facility descriptions are kept qualitative. The breeder
(Hyperion) is named by function as a 14.1 MeV neutron source with a fuel mission and no net-electricity claim. Production capacity,
economics and siting are programme-level matters outside this deposit.

`scripts/KFE-123_verify_canon.py` asserts the public canon anchors, the evaluated-library names, and the key ENDF/B-VIII.0
cross-section anchors are present in the paper and that the competing-interests line is exact.

## Record history
Original record, first published in the December 2026 Edition. It has no prior version and supersedes nothing. Built to the Dec
2026 Edition template: branded hero, visual abstract, banded-pill results scorecard, dark/light, print-clean, table of contents,
page-per-section PDF, DataCite interlinks, KODEX married in, and this reproducibility package. Data rebuilt on ENDF/B-VIII.0
on 2026-12-02.
