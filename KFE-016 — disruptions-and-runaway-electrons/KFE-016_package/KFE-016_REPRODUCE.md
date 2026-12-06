# Reproduce, KFE-016

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs.
The record reproduces its **figures**; the underlying physics gate is re-run upstream with the named codes (see
`KFE-016_PROVENANCE.md`) and frozen here as public-canon anchors.

## Environment
- **OS:** any (macOS / Linux / Windows)
- **Python:** 3.9 or newer
- **Dependencies:** `matplotlib` (for the figures). The CSV/JSON data read with the standard library.
  Optional: `jupyter` to run the notebook.

```bash
python3 -m pip install matplotlib        # only dependency
```

## Steps
```bash
cd scripts

# 1) regenerate all three figures from data/
python3 KFE-016_make_figures.py
#    -> ../figures/KFE-016_fig1_cq.{png,svg}
#    -> ../figures/KFE-016_fig2_runaway.{png,svg}
#    -> ../figures/KFE-016_fig3_loads.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-016_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-016_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the current-quench time tau_CQ = L_p/R_p versus post-thermal-quench electron temperature for
  effective charge 1, 2 and 3; the frozen 7-19 ms band maps to 5-10 eV, and the 7 ms fast end is the binding
  mitigation deadline.
- **Figure 2**: the field hierarchy on a log axis (critical field 0.31, radiative effective field ~1.1, Dreicer
  field ~9.3, induced field 345 V/m, giving E_par/E_c ~ 1128 and ~280 against the effective field) and the
  close-collision avalanche gain across 20-39 e-foldings saturating the beam at 0.70 I_p ~ 6.8 MA.
- **Figure 3**: the disruption energy budget (119 MJ magnetic + 21 MJ thermal = 140 MJ, magnetic dominant about
  six to one) and the halo-current load (0.35 I_p ~ 3.38 MA, representative line force ~17 MN/m).
- **Canon check**: passes; all required public values present.

## Data inputs
- `data/KFE-016_cq_tau.csv`, drives Figure 1 (the current-quench clock).
- `data/KFE-016_fields.csv`, `data/KFE-016_avalanche.csv`, drive Figure 2 (the runaway drive and avalanche gain).
- `data/KFE-016_loads.csv`, drives Figure 3 (the energy budget and halo load).
- `data/KFE-016_gates.csv`/`.json`, the public disruption gate (serial, domain, verdict).
- `data/KFE-016_canonical_anchors.csv`, `inputs/KFE-016_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-016_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-016_CHECKSUMS.sha256
```
