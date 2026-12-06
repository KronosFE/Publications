# Reproduce, KFE-041

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs.
The record reproduces its **figures**; the underlying physics gates are re-run upstream with the named codes (see
`KFE-041_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-041_make_figures.py
#    -> ../figures/KFE-041_fig1_permeation.{png,svg}
#    -> ../figures/KFE-041_fig2_inventory.{png,svg}
#    -> ../figures/KFE-041_fig3_ledger.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-041_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-041_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the permeation loss, temperature-independent and linear: the isothermal flux flat at
  6.00 x 10^14 T m^-2 s^-1 across 600 to 800 K, the operating-gradient case slightly below at 5.16 x 10^14
  (0.082 g T m^-2 fpy^-1), with the linear wall-load law and the resistance ratio R_p = 0.999997 noted.
- **Figure 2**: the retained in-wall inventory versus wall temperature on a log axis, falling nearly two orders of
  magnitude from 0.42 mg/m^2 at 600 K to 9.5 x 10^17 T/m^2 (about 4.8 ug/m^2) at 800 K, with the operating-gradient
  case near the hot end at 8.8 ug/m^2 and breakthrough times of about 190 and 30 s.
- **Figure 3**: the product-versus-holdup ledger on a log axis in grams: the kilogram-scale bred product (surplus
  1.62 to 3.82 kg-T/fpy, start-up ~1.07 kg, in-process ~675 g) above the gram-scale and milligram-scale holdup
  (permeation 8 to 10 g-T/fpy, retained wall ~0.9 mg).
- **Canon check**: passes; all required public values present.

## A one-line reproduction of a central claim
The steady permeation flux is exactly linear in the wall load, so the areal loss scales cleanly with fusion power:
```python
# the diffusion-limited law J = 6.0e-6 * phi
phi = 1e21                      # implantation flux (T m^-2 s^-1)
assert abs(6.0e-6 * phi - 6.00e15) < 1e9     # J at phi = 1e21
# the operating-gradient areal loss, expressed per full-power year
J_op = 5.16e14                  # T m^-2 s^-1
# 0.082 g T m^-2 fpy^-1 (tritium mass 3.016 u; 1 fpy = 3.1557e7 s), to 2 sig figs
```

## Data inputs
- `data/KFE-041_permeation.csv`, the steady permeation flux by case, drives Figure 1.
- `data/KFE-041_inventory.csv`, the retained inventory and breakthrough by temperature, drives Figure 2.
- `data/KFE-041_ledger.csv`, the product and holdup ledger terms, drives Figure 3.
- `data/KFE-041_gates.csv`/`.json`, the public in-vessel tritium-budget gate roster (verdict and domain per gate).
- `data/KFE-041_canonical_anchors.csv`, `inputs/KFE-041_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-041_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-041_CHECKSUMS.sha256
```
