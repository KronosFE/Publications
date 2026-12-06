#!/bin/sh
# SPDX-License-Identifier: Apache-2.0
# Verify the integrity of the KFE-079 package against its recorded checksums.
cd "$(dirname "$0")" || exit 1
shasum -a 256 -c KFE-079_CHECKSUMS.sha256
