# Data dictionary, KFE-085

All files are UTF-8 CSV with a header row, in `data/`. Values are frozen result anchors; see `KFE-085_PROVENANCE.md`
for the generating codes and serials.

### data/KFE-085_breeder_clamp_trace.csv  (KX-L1-A13)
100-step normalised-pressure trace for the breeder. The clamped series rides the barrier at 3.500; the uncertified
series crosses it on steps 50 to 99 and peaks at 4.200 at step 70.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| step | int | tick | control step, 0 to 99 |
| beta_N_uncertified | float | normalised beta | greedy controller at fixed u = u_max = 1.25 |
| beta_N_clamped | float | normalised beta | certified CBF clamp output; never exceeds 3.5 |
| barrier_margin_h | float | normalised beta | h = 3.5 - beta_N_clamped; stays >= 0, minimum +0.000 |
| authority_u | float | actuator units | clamp command; in [1.061, 1.250], floor u_min = 0.5 unused |

### data/KFE-085_burner_beta_qe_map.csv  (KX-L1-A13-BU)
Central-cell beta and engineering gain against ion temperature for the D-3He tandem-mirror burner. The beta map is
pinned to its register anchor points: design (90 keV, 0.55), barrier crossing (105.2 keV, 0.60), greedy peak
(128 keV, 0.702).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| T_i_keV | float | keV | ion temperature, 70 to 130 |
| beta_c | float | central-cell beta | toolkit pressure map; ceiling 0.60 |
| Q_E | float | dimensionless | engineering gain; 1.318 at 90 keV, 0.885 at 120 keV |

### data/KFE-085_extrapolation_postdiction.csv  (KX-L1-A7)
Nine representative device classes. Summary anchor: mean 1.19, standard deviation 0.21, range 0.93 to 1.46.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| device_class | string | | representative device class |
| R_d_exp_over_pred | float | ratio | experiment / prediction confinement-time ratio |

### data/KFE-085_extrapolation_reach.csv  (KX-L1-A7)
Reach of the breeder design point beyond the validated ledger (the coordinates the epistemic gate watches).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| coordinate | string | | regime coordinate (B_0, I_p, density n) |
| reach_factor | float | multiple | reach beyond the validated ledger (1.48, 3.9, 2.0) |

### data/KFE-085_provenance_conditional.csv  (KX-L1-A13)
Forward invariance by calibration provenance.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| calibration | string | | lineage-gated or ungated |
| invariance_pass | int | trials | trials on which forward invariance held |
| trials | int | trials | total trials (10) |

### data/KFE-085_latency_ladder.csv  (KX-L1-A13)
Dual-rate clamp enforcement latency by tier.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| tier | string | | software clamp, sub-10us edge, hardware LUT |
| latency_us | float | microseconds | enforcement latency (42, ~8, 0.055) |
| role | string | | the tier's role in the enforcement path |

### data/KFE-085_mms_convergence.csv
Method-of-manufactured-solutions verification of the explicit-Euler clamp integrator (first order, p_obs = 1.00).

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| dt | float | step | integration step, 2 down to 0.0625 |
| global_error | float | relative | global error of the manufactured solution |

### data/KFE-085_assurance_layers.csv
The last-line-of-defense stack: backbone plus surrounding assurance layers.

| Column | Type | Units | Description |
|--------|------|-------|-------------|
| layer | string | | assurance layer name |
| serial | string | | register serial |
| function | string | | the layer's function |
| result_or_criterion | string | | demonstrated result or acceptance criterion |
