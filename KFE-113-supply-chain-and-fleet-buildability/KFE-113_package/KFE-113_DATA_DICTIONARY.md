# Data dictionary - KFE-113

All values are frozen public-canon anchors. Masses in tonnes (t) or kilograms (kg); lengths in kilometres (km); enrichment and
assay in atom percent (at%); fluence in neutrons per square metre; life in full-power years (fpy). Cost content is excluded by
design.

### data/KFE-113_bom.csv - per-unit bill of materials (gate SC-BR-1)
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| material | str | - | critical-material item |
| basis | str | - | how the demand is computed from the closing geometry |
| per_unit_demand | num | kg / t / km | per-unit demand |
| unit | str | - | unit of `per_unit_demand` |
| bottleneck_rank | int | - | lead-time rank (1 = binding long-lead item) |
| note | str | - | feasibility note |
| gate | str | - | register gate serial |

### data/KFE-113_enrichment_tbr.csv - breeding vs Li-6 enrichment (gate SC-BR-5)
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| enrichment_at_percent | num | at% | Li-6 enrichment |
| relative_to_90at | num | - | net TBR relative to the 90 at% value |
| net_tbr_absolute | num | - | net tritium-breeding ratio (anchored to closing 1.0533 at 90 at%) |
| anchor | str | - | `yes` for a calibration anchor, `no` for a model point |
| note | str | - | description |
| gate | str | - | register gate serial |

### data/KFE-113_swu.csv - ideal separative work vs product assay (gate SC-BR-5)
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| product_assay_at_percent | num | at% | product assay x_p |
| swu_per_kg | num | SWU/kg | ideal separative work per kilogram of product (feed 7.59 at%, tails 2 at%) |
| relative_to_90at | num | - | SWU relative to the 90 at% specification |
| factor_less | num | - | factor by which SWU is reduced relative to 90 at% |
| breeding_vs_90at | num | - | net breeding relative to the 90 at% value |
| label | str | - | role of the assay point |
| gate | str | - | register gate serial |

### data/KFE-113_centrepost_shield.csv - centrepost shield trade (gate SC-BR-2)
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| shield_wc_cm | num | cm | tungsten-carbide shield thickness |
| fluence_rate_n_per_m2_per_fpy | num | n/m^2/fpy | fast-neutron fluence rate at the conductor |
| life_fpy | num | fpy | fluence-limited consumable life |
| net_tbr | num | - | net tritium-breeding ratio at this shield |
| swaps_per_fpy | num | fpy^-1 | cartridge swap cadence |
| status | str | - | configuration note |
| gate | str | - | register gate serial |

### data/KFE-113_li6_routes.csv - lithium-6 supply paths (gate SC-BR-5)
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| route | int | - | supply-route index |
| description | str | - | route description |
| coverage_of_771kg_load | str | - | how the route covers one 771 kg blanket load |
| lead_time_yr | str | yr | indicative lead time (ordinal, not a procured schedule) |
| status | str | - | route status |
| gate | str | - | register gate serial |

### data/KFE-113_canonical_anchors.csv - frozen public-canon anchors
| Column | Type | Units | Description |
|--------|------|-------|-------------|
| quantity | str | - | named quantity |
| value | num/str | - | frozen public value |
| unit | str | - | unit |
| note | str | - | description |
| gate | str | - | register gate serial |

### data/KFE-113_gates.csv / .json - register gate records
Gate serial, title, claim, and verification status for SC-BR-1, SC-BR-2, SC-BR-5 and the frozen design point BR-L1-A13.
