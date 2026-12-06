# Reproduce, KFE-072

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures**; the underlying physics gates are re-run upstream with the named codes (see
`KFE-072_PROVENANCE.md`) and frozen here as public-canon anchors.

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

# 1) regenerate the figures from data/
python3 KFE-072_make_figures.py
#    -> ../figures/KFE-072_fig1_scaling.{png,svg}
#    -> ../figures/KFE-072_fig3_blackstart.{png,svg}
#    -> ../figures/KFE-072_fig4_symbiosis.{png,svg}
#    -> ../figures/KFE-072_fig5_burnlean.{png,svg}
#    -> ../figures/KFE-072_fig6_fleet.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-072_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-072_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the net-output scaling, net electric output against central-cell length on log axes; +104.2, +850.0 and
  +2831.9 MWe at 55, 440 and 1400 m, with the near-linear power-law fit P_net ~ 1.86 L^1.02.
- **Figure 3**: the black-start energy audit, the 18.4 MWh electrical store against the 8.0 MWh delivered energy and the
  earlier 7.4 MWh reference.
- **Figure 4**: the helium-3 symbiosis flows on a log axis, breeder banked 0.9 kg/yr, co-production 154 g/yr, self-bred
  tritium 32 kg/fpy, and the 170.2 kg/fpy net demand.
- **Figure 5**: the burn-lean neutron trade, neutron power 234 to 93.5 MW (60.0 percent removed) for a ~4 percent
  fusion-power cost.
- **Figure 6**: the fleet closure, breeders required per burner against the breeder net tritium-breeding ratio, from 191
  at TBR 1.186 to 45 at TBR 1.80.
- **Canon check**: passes; all required public values present.

## A one-line reproduction of a central claim
The black-start electrical store is the delivered start energy divided by the wall-plug efficiency, and the net fraction
delivered to the bus is 1 - 1/Q_E:
```python
E_deliv, eta_wp = 8.0, 0.435
assert round(E_deliv / eta_wp, 1) == 18.4      # the 18.4 MWh electrical store
Q_E = 1.318
assert round(1 - 1/Q_E, 3) == 0.241             # 24.1% of gross output reaches the bus
# burn-lean removes 60% of the neutron power:
assert round((234 - 93.5)/234 * 100, 1) == 60.0
```

## Data inputs
- `data/KFE-072_scaling.csv`, the net-output scaling with central-cell length, drives Figure 1.
- `data/KFE-072_blackstart.csv`, the black-start energy audit, drives Figure 3.
- `data/KFE-072_symbiosis.csv`, the breeder-burner helium-3 and tritium flows, drives Figure 4.
- `data/KFE-072_burnlean.csv`, the burn-lean neutron trade, drives Figure 5.
- `data/KFE-072_fleet.csv`, the breeders-per-burner fleet closure against breeding ratio, drives Figure 6.
- `data/KFE-072_loadfollow.csv`, the islanded load-following envelope parameters (buffer, lag, depth).
- `data/KFE-072_fuel.csv`, the one-year fuel-autonomy package.
- `data/KFE-072_gates.csv`/`.json`, the public burner gate roster (verdict and domain per gate).
- `data/KFE-072_canonical_anchors.csv`, `inputs/KFE-072_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-072_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-072_CHECKSUMS.sha256
```
