#!/usr/bin/env bash
set -euo pipefail
export MPLCONFIGDIR="$PWD/private/mpl" NUMBA_CACHE_DIR="$PWD/private/numba" HF_HUB_OFFLINE=1
python collect.py
python screen.py
python flow.py
bash weights.sh
python embed.py
python tail_check.py encode
python model.py
python trends.py
python verify.py
python review.py
python mesh.py
python tail_check.py
python model.py sensitivity
python diagnostics.py
python figures.py
python explorer.py
