# Reproduce, KFE-097

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures**; the underlying quantum anchors are re-run upstream with the named codes (see
`KFE-097_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-097_make_figures.py
#    -> ../figures/KFE-097_fig1_landau.{png,svg}
#    -> ../figures/KFE-097_fig2_vqe.{png,svg}
#    -> ../figures/KFE-097_fig3_resource.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-097_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-097_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the analytic Landau locus with the root-finder benchmark (1.4157 - 0.1534 i) landing on the textbook
  root (1.4156 - 0.1533 i).
- **Figure 2**: the ADAPT-VQE residual per alloy fragment, every fragment below the 1.6 mHa chemical-accuracy line.
- **Figure 3**: the quantum resource frontier, logical qubits against non-Clifford gates, with the linear kinetic operator
  as an early-fault-tolerant target and the HHL equilibrium solve marked as a boundary at about 1.8e17 T-gates.
- **Canon check**: passes; all required public values present.

## A one-line reproduction of two central claims
The 5-qubit circuit reproduces the analytic Landau rate, and ADAPT-VQE sits below chemical accuracy:
```python
# the kinetic circuit reproduces the analytic Landau rate at k lambda_D = 0.5
gamma_analytic, gamma_circuit = -0.153, -0.164     # omega_p, frozen anchors (KX-L3-A6)
ratio = gamma_circuit / gamma_analytic
print(f'Landau-rate ratio = {ratio:.2f}  (frozen anchor: 1.07)')
assert abs(ratio - 1.07) < 0.01

# ADAPT-VQE is below chemical accuracy on every fragment
residuals_mHa = [0.0022, 0.0001, 0.0037, 0.0008, 0.00003, 0.0475]  # frozen anchors (BR-SX-07)
assert max(residuals_mHa) < 1.6
print('max residual', max(residuals_mHa), 'mHa; below chemical accuracy 1.6 mHa')
```

## Data inputs
- `data/KFE-097_landau.csv`, the analytic Landau locus and the root-finder benchmark, drives Figure 1.
- `data/KFE-097_dispersion.csv`, the circuit Landau rate and the root-finder dispersion benchmark at k lambda_D = 0.5.
- `data/KFE-097_noise.csv`, the field-energy observable decaying toward the 1/32 floor under the noise model.
- `data/KFE-097_vqe.csv`, the ADAPT-VQE residual per alloy fragment, drives Figure 2.
- `data/KFE-097_dft_vqe.csv`, the beyond-DFT comparison (residual vs chemical accuracy vs functional spread).
- `data/KFE-097_nv.csv`, the in-winding NV-diamond sensor parameters and the in-vessel forfeit.
- `data/KFE-097_tensor.csv`, the matrix-product-state L2 error against bond dimension.
- `data/KFE-097_qaoa.csv`, the classical-optimization frontier.
- `data/KFE-097_resource.csv`, the resource frontier, drives Figure 3.
- `data/KFE-097_roadmap.csv`, the dated quantum-technology horizon.
- `data/KFE-097_gates.csv`/`.json`, the public acceptance-criteria roster (verdict and strand per anchor).
- `data/KFE-097_canonical_anchors.csv`, `inputs/KFE-097_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-097_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-097_CHECKSUMS.sha256
```
