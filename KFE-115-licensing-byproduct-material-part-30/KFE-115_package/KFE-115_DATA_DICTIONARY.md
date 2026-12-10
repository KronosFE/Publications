# Data dictionary, KFE-115

### data/KFE-115_canonical_anchors.csv
| Column | Type | Description |
|--------|------|-------------|
| quantity | text | frozen design-point quantity |
| symbol | text | its symbol |
| value | text | public-canon value with units |
| gate | text | register serial anchoring the value |

### data/KFE-115_dose_distance.csv
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| distance_m | num | m | downwind distance |
| dose_rem_1g | num | rem | committed effective dose for a 1 g released HTO inventory (class F) |
| dose_rem_10g | num | rem | dose for a 10 g release |
| dose_rem_100g | num | rem | dose for a 100 g release |

### data/KFE-115_contour_vs_inventory.csv
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| released_g | num | g | released HTO inventory |
| r1_m_classF | num | m | distance to the 1 rem contour, stable class F (2 m/s) |
| r1_m_classD | num | m | distance to the 1 rem contour, neutral class D (4 m/s) |

### data/KFE-115_chiq.csv
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| distance_m | num | m | downwind distance |
| chiq_classF_s_per_m3 | num | s/m3 | Gaussian-plume dispersion factor, class F |
| chiq_classD_s_per_m3 | num | s/m3 | dispersion factor, class D |

### data/KFE-115_source_term_ladder.csv
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| label | text | | inventory name |
| grams | num | g | tritium mass |
| kind | text | | possession, released, or burner |

### data/KFE-115_waste_sof.csv
| Column | Type | Description |
|--------|------|-------------|
| component | text | activated component |
| sof_classC | num | 10 CFR 61.55 sum-of-fractions against the Class C limit (<= 1 means at or below Class C); representative of the frozen BR-L1-A10 verdict |

### data/KFE-115_decay_heat.csv
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| time_s | num | s | time after shutdown |
| power_MW | num | MW | activated-structure decay heat, power-law interpolation of the two frozen BR-L1-A9 points |

### data/KFE-115_neutron_ladder.csv
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| label | text | | machine or band |
| wall_load_MW_m2 | num | MW/m2 | first-wall neutron load |
| kind | text | | breeder, burner, or band |

### data/KFE-115_dose_table.csv
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| released_HTO_g | num | g | released inventory |
| contour_1rem_m | num | m | distance to the 1 rem contour (class F) |
| dose_at_500m_rem | num | rem | dose at a fixed 500 m boundary |

### data/KFE-115_gates.csv  (also _gates.json)
| Column | Type | Description |
|--------|------|-------------|
| serial | text | register serial |
| machine | text | breeder, burner, or shared |
| role | text | the quantity the serial anchors |
