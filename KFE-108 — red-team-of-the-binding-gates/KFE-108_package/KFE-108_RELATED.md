# Related records, KFE-108

This record is the cross-cutting red-team layer of the Kronos program: it treats the binding engineering gates of the
breeder (Hyperion) and the burner (the deuterium-helium-3 tandem mirror) as adversarial targets, bounds each closing
lever with a conservative reduced-order model, ranks the alternatives, and reports the losers. Every anchor carries a
gate serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-011 | Negative-Triangularity Turbulence Suppression | breeder | 10.5281/zenodo.24546759 |
| KFE-018 | Current Drive and Bootstrap | breeder | 10.5281/zenodo.24546774 |
| KFE-014 | Free-Boundary Equilibrium and Ideal-MHD Stability | breeder | 10.5281/zenodo.24546764 |
| KFE-031 | The Blanket Tritium-Breeding Lever | breeder | 10.5281/zenodo.24546825 |
| KFE-063 | ECH-Sustained Thermal-Barrier Decoupling | burner | 10.5281/zenodo.24546874 |
| KFE-064 | Sloshing-Ion Ambipolar-Potential Formation | burner | 10.5281/zenodo.24546875 |
| KFE-105 | Two-Code Cross-Validation (TGLF confirms CGYRO) | breeder | 10.5281/zenodo.24546949 |
| KFE-104 | Verification-First Fusion Modeling | cross-cutting | 10.5281/zenodo.24546948 |
| KFE-106 | The Code-by-Code Verification Backbone | cross-cutting | 10.5281/zenodo.24546950 |

(DOIs for v2-built siblings are the Dec 2026 Edition records; companions not yet rebuilt point to their live v1
deposits.)

## How this record connects
- **Rests on** KFE-011 (negative-triangularity turbulence suppression): the W1 advanced beta-headroom point is admissible
  only because the confinement at higher pressure is itself de-risked, so the higher-pressure point is not bought with a
  turbulence penalty; KFE-105 is the quasilinear TGLF cross-check of the same suppression.
- **Develops the W1 lever with** KFE-018 (current drive and bootstrap): the bootstrap-aligned solenoid-free current
  sustainment that the advanced point relies on, and KFE-014 (free-boundary equilibrium and ideal-MHD stability): the
  Troyon and external-kink margins that set the beta headroom the current-drive burden is traded into.
- **Develops the W2 closure with** KFE-031 (the blanket tritium-breeding lever): the multiplier-independent margin stack
  that lifts net TBR to the sub-additive upper bound 1.204 above the 1.05 self-sufficiency threshold.
- **Develops the burner plug gate with** KFE-063 (ECH-sustained thermal-barrier decoupling): the hot-electron thermal
  barrier that lowers the required density ratio from 16 to about 3.5, and KFE-064 (sloshing-ion ambipolar-potential
  formation): the density-ratio-to-potential Pareto on which n_p/n_c = 16 is the robust knee.
- **Is verified by** KFE-104 and KFE-106 (the verification-first modeling and code-by-code provenance backbone): the
  independent-library gate reproduction and byte-for-byte provenance that stand behind the screening-bound anchors.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (BR-CX-07, BR-L2-A19, BR-L1-A5,
  BR-L2-A11h, BR-SX-12, BR-SX-02, AG-CX-02, AG-CX-05, AG-DR-03, BR-L2-A1c, HX-17, KX-L1-A5, KX-L1-A15) are frozen
  register anchors.

The lifetime-constrained operating-window synthesis (the source-strength-versus-centrepost-life trade that reports the
W3 higher-current lever as a life-trading negative, Ford and Kulcinski) is a companion in the Kronos 2026 series and is
referenced in prose here without a live link until it is rebuilt to this edition.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard community
codes (the KRONOS_TOOLKIT reduced-order gate evaluator and min-max search, nonlinear gyrokinetics for the
negative-triangularity confinement basis, OpenMC coupled to CAD geometry through DAGMC for the tritium anchors, a
particle-in-cell solver for the plug microstability, and a free-boundary-equilibrium solver with a quasilinear TGLF
cross-check for the beta headroom).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546954
- Edition front door: https://www.kronosfusionenergy.com/publications
