#!/bin/sh
# SPDX-License-Identifier: Apache-2.0
# One-command reproduction for KFE-115: regenerate every figure from the package
# data, then re-run the public-canon check. (Or run scripts/*_reproduce.ipynb.)
cd "$(dirname "$0")/scripts" || exit 1
python3 KFE-115_make_figures.py && python3 KFE-115_verify_canon.py
