# Related records, KFE-028

This record is the structural, conductor-stress and quench-protection qualification of the burner's pacing magnet. The
plug coil at 26.49 T sets the confining potential of the D-3He tandem-mirror burner, so its qualification gates the
product. The paper takes the conductor as given and qualifies the plug as a mechanical and protection object; every
anchor carries a gate serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-005 | The REBCO High-Field Superconductor Basis | magnets | 10.5281/zenodo.24546746 |
| KFE-026 | Fused Quench Detection for NI-REBCO Magnets | magnets | 10.5281/zenodo.24546816 |
| KFE-003 | The Aegis Forward-Base Burner | burner | 10.5281/zenodo.24546742 |
| KFE-002 | Hyperion as a Strategic-Materials Platform | breeder | 10.5281/zenodo.24546741 |
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-023 | The Consumable Centrepost (coil integrity, fused quench detection) | breeder | 10.5281/zenodo.24546813 |

(DOIs for v2-built siblings are the Dec 2026 Edition records; companions not yet rebuilt point to their live v1
deposits.)

## How this record connects
- **Takes its conductor from** KFE-005 (the REBCO high-field superconductor basis): the coated-conductor and winding
  basis, shared across the breeder centrepost and the burner plug, is established there and taken as given here; this
  paper qualifies the plug as a mechanical and protection object on that conductor.
- **Takes its quench precursor from** KFE-026 (fused quench detection for NI-REBCO magnets): the fused, in-winding
  precursor that drives the detect-and-dump chain is demonstrated there; here it is matched to the plug's MIITs
  envelope.
- **Paces** KFE-003 (the Aegis forward-base burner) and the MetroVolt burner: the plug field sets the confining
  potential and the engineering gain, so the qualification of this magnet is a load-bearing step toward the product.
- **Is kept distinct from** KFE-002 (the Hyperion breeder platform): the breeder's 16.84 T centrepost and the burner's
  26.49 T plug are two different magnets in two different machines, modelled on separate critical surfaces and never
  conflated.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (BU-L1-A2, AG-CX-26, P3-FEA-10,
  SC-BU-1, KX-L1-A15, HX-10, HX-11, BV-09) are frozen register anchors.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard community
codes (the KRONOS analytic kernels for the magnetic pressure, the thick-wall Lame sizing, the conductor hoop screen and
the MIITs integral; CalculiX for the three-dimensional structural and conductor-hoop finite element; a parameterised
REBCO critical-surface model for the temperature-margin load lines; and sfepy for the owed overfield shell confirmation).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546820
- Harvard Dataverse mirror: https://doi.org/10.7910/DVN/QCVFEQ
- Edition front door: https://www.kronosfusionenergy.com/publications
