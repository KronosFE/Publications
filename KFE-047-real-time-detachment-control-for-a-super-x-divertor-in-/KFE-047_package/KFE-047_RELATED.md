# Related records, KFE-047

This record is the real-time detachment control for the breeder power exhaust. It establishes the plant from a
converged edge solve, states the Super-X scrape-off-layer transport, the two-point detachment model, the Lengyel
impurity-radiation integral and the coronal radiation budget as explicit equations, shows that deuterium alone cannot
detach at the design parallel heat flux so that impurity seeding is mandatory, and specifies three coupled controllers,
a detachment-front regulator, a radiated-power-fraction controller, and a radiative-collapse guard cast as a
control-barrier quadratic program that renders the core-radiation safe set forward-invariant. The geometric seed ladder
these controllers act against is the stacked detachment portfolio and the concept down-select; the cooling curves and
the core-radiation budget are the collisional-radiative impurity-radiation study; the density envelope the seeding
respects is the Greenwald-limit study; and the certified guard applied here to the exhaust is the core-plasma
control-barrier safety filter. Every anchor carries a gate serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition, built records)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-002 | Hyperion as a Strategic-Materials Platform | breeder | 10.5281/zenodo.24546741 |
| KFE-044 | A Stacked Detachment Portfolio (Super-X, Double-Null, Snowflake) | breeder | 10.5281/zenodo.24546853 |
| KFE-045 | A Divertor-Exhaust Concept Down-Select | breeder | 10.5281/zenodo.24546854 |
| KFE-048 | Collisional-Radiative Impurity-Radiation Modeling | breeder | 10.5281/zenodo.24546857 |
| KFE-021 | The Greenwald-Fraction Density Limit and the Radiative Boundary | breeder | 10.5281/zenodo.24546809 |
| KFE-076 | A Certified Control-Barrier Safety Filter for Fusion Control | breeder | 10.5281/zenodo.24546899 |
| KFE-082 | A Real-Time Control Suite for a Compact NT Breeder | breeder | 10.5281/zenodo.24546910 |
| KFE-051 | Blanket and Divertor Thermal-Hydraulics | breeder | 10.5281/zenodo.24546860 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Acts on the seed ladder of** KFE-044 (a stacked detachment portfolio): the Super-X, double-null and snowflake
  stacking that walks the required argon seed from 6.4% to 0.5% or less is developed there as the full portfolio; these
  controllers hold the window that stacking widens.
- **Follows the selection of** KFE-045 (a divertor-exhaust concept down-select): the down-select that chose the
  solid-target Super-X divertor as the primary sets the geometry whose detachment these controllers regulate.
- **Takes its atomic data from** KFE-048 (collisional-radiative impurity-radiation modeling): the argon and tungsten
  cooling curves, the 0.19 MW-per-ppm tungsten tolerance and the 4.670 MW core-radiation budget that set the guard-rails
  are the closed core and edge radiated-power budget developed there.
- **Respects the density envelope of** KFE-021 (the Greenwald-fraction density limit and the radiative boundary): the
  one-to-two-times-Greenwald conclusion that makes seeding mandatory is mapped in full there.
- **Applies the guard of** KFE-076 (a certified control-barrier safety filter): the forward-invariance clamp proven for
  the core plasma is applied here to the exhaust, so a seeding command can never request a radiative collapse.
- **Sits in the suite of** KFE-082 (a real-time control suite): the profile, shape, vertical-stability, q-profile and
  solenoid-free ramp controllers run alongside this exhaust controller in one maturity-gated architecture.
- **Takes its heat-flux-limiter margin from** KFE-051 (blanket and divertor thermal-hydraulics): the 95.2 MW thermal
  budget with passive decay-heat rejection below 710 degC is the wall headroom the limiter acts against.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (BR-L2-A21, BR-L2-A29, BR-L2-A30,
  HX-14, HX-15, BR-CX-02, BR-L2-A11-SUM, BR-SX-09, BR-L2-A27, BR-L1-A9, BR-L1-A12, BR-L2-A11b-s3) are frozen register
  anchors.
- **Underpins** KFE-002 (the breeder platform): whether Hyperion can hold its own exhaust steady at full power is
  decided at the divertor control loop, which is the question this record answers.

## Companion studies referenced in prose (deeper topical companions)
The flowing-lithium vapor-box divertor with in-loop tritium extraction (KFE-046, 10.5281/zenodo.24546855) is the
companion radiation-free exhaust path, orthogonal to impurity-seeded detachment; it is referenced in the prose and
carries its own Dec 2026 Edition record.

## Breeder, not burner
The divertor treated here serves the deuterium-tritium breeder (Hyperion). Its mission is tritium, helium-3 and
14 MeV neutrons, never net electricity; the power exhaust is a heat-handling and control problem, not a net-power claim.
The D-3He tandem-mirror burner is a distinct machine in a distinct fuel cycle, named by function throughout and kept
separate.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard
community codes (the two-dimensional edge fluid code UEDGE for the detachment scan; radas and ColRadPy over ADAS atomic
data for the cooling curves and tungsten tolerance; the binary-collision code RustBCA cross-checked against SRIM for the
sputter yields; the free-boundary Grad-Shafranov solver FreeGS for the double-null split; cfspopcon for the systems and
collapse-boundary context; and a reduced-order control model with two-point-model feedforward, proportional-integral
feedback with anti-windup, a reference governor and a control-barrier quadratic program, with the full-fidelity
SOLPS-ITER solve coupled to EIRENE as the queued two-dimensional arbiter).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546856
- Harvard Dataverse mirror: https://doi.org/10.7910/DVN/QCVFEQ
- Edition front door: https://www.kronosfusionenergy.com/publications
