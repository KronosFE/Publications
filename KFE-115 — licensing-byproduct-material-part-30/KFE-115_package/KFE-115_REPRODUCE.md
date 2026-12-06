# Reproduce, KFE-115

## Environment
- Python 3.10 or newer
- matplotlib (only dependency for the figures)
- optional: Jupyter, to run `scripts/KFE-115_reproduce.ipynb`

## Steps
1. `python3 scripts/KFE-115_make_figures.py`
   regenerates the five figures in `figures/` (PNG + SVG) from the CSVs in `data/`.
2. `python3 scripts/KFE-115_verify_canon.py`
   confirms the published paper carries the public-canon anchors and the fixed
   competing-interests statement.

## The dose model
The maximum-accident dose is the closed form of equation (9):
  TEDE(x) = a_T * m_rel * (1 / (pi * u * sigma_y(x) * sigma_z(x))) * B_dot * e_HTO
with a_T = 3.57e14 Bq/g, B_dot = 3.3e-4 m3/s, e_HTO = 1.8e-11 Sv/Bq, 1 Sv = 100 rem,
class F wind u = 2 m/s, and Briggs open-country coefficients
  sigma_y = 0.04 x (1 + 1e-4 x)^-1/2 ,  sigma_z = 0.016 x (1 + 3e-4 x)^-1 .
Rooting TEDE(r) = 1 rem gives the contour distances 239, 828 and 3566 m for 1, 10 and 100 g.

## Expected outputs
The regenerated figure PNG/SVG files match those shipped in `figures/`, and the CSV values in
`data/` are self-consistent with the contours and doses quoted in the paper. Checksums for
every package file are in `KFE-115_CHECKSUMS.sha256`.
