# Reproduce, KFE-077

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures** and the central **governance relations**; the underlying physics anchors are re-run
upstream with the named codes (see `KFE-077_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-077_make_figures.py
#    -> ../figures/KFE-077_fig1_authority_envelope.{png,svg}
#    -> ../figures/KFE-077_fig2_membership.{png,svg}
#    -> ../figures/KFE-077_fig3_pcmm_matrix.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-077_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-077_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the authority envelope, magnitude and rate authority rising monotonically with effective maturity, with
  irreversible actions unlocking only above the threshold mu* = 0.75.
- **Figure 2**: the runtime membership, near one inside the validated envelope and collapsing past the conformal quantile
  at r = q, where the membership equals one half.
- **Figure 3**: the PCMM credibility matrix, six subsystems by six axes, with the in-winding NV magnetometer at tier 0
  (representative) on model validation, the one open gate.
- **Canon check**: passes; all required public values present and the competing-interests statement exact.

## A one-line reproduction of two central claims
The credibility functional is a conservative weakest-link, and the gated command is always admissible:
```python
def maturity_index(ell, rho=-8.0):
    K = len(ell)
    if min(ell) == 0:
        return 0.0                       # weakest-link limit: an unvalidated axis cannot be rescued
    s = sum((1.0 / K) * (e ** rho) for e in ell)
    return (s ** (1.0 / rho)) / 3.0

assert round(maturity_index([3, 3, 3, 3, 3, 3]), 3) == 1.0      # machine-validated -> full maturity
assert maturity_index([2, 1, 2, 1, 0, 1]) == 0.0               # a tier-0 axis collapses m_s (the open gate)

# the gated command is the projection of a maturity-weighted blend onto the admissible band
u_safe, u_nom, band = 1.08, 1.22, (1.06, 1.25)
def gated(m_s, M, g=1.0):
    mu = m_s * M * g
    return min(max(mu * u_nom + (1 - mu) * u_safe, band[0]), band[1])
assert band[0] <= gated(0.90, 0.15) <= gated(0.90, 0.98) <= band[1]   # admissible and monotone
```

## Data inputs
- `data/KFE-077_pcmm_matrix.csv`, the subsystem-by-axis PCMM tiers, drives Figure 3.
- `data/KFE-077_authority_envelope.csv`, the magnitude and rate authority against effective maturity, drives Figure 1.
- `data/KFE-077_membership.csv`, the runtime membership against the calibrated nonconformity distance, drives Figure 2.
- `data/KFE-077_gated_law.csv`, the applied command and membership through an out-of-distribution excursion.
- `data/KFE-077_evidence.csv`, the four register-evidence pillars with their targets and verdicts.
- `data/KFE-077_ladder.csv`, the four-tier capability-activation ladder.
- `data/KFE-077_gates.csv`/`.json`, the public control-governance anchor roster (verdict and domain per anchor).
- `data/KFE-077_canonical_anchors.csv`, `inputs/KFE-077_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-077_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-077_CHECKSUMS.sha256
```
