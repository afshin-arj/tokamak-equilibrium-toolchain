#!/usr/bin/env bash
set -euo pipefail
PYTHON_BIN="${PYTHON_BIN:-python3}"
VENV_DIR="${VENV_DIR:-.venv}"
DEPS_MODE="${DEPS_MODE:-vendor}"

if [ ! -d "${VENV_DIR}" ]; then
  "${PYTHON_BIN}" -m venv "${VENV_DIR}"
fi
# shellcheck disable=SC1091
source "${VENV_DIR}/bin/activate"
python -m pip install -U pip
pip install -e ".[dev]"

if [ "${DEPS_MODE}" = "pypi" ]; then
  python tools/install_deps.py --mode pypi
  exit 0
fi

mkdir -p vendor
clone_or_skip () {
  local url="$1"; local dir="$2"; local ref="$3"
  if [ -d "$dir" ]; then exit 0; fi
  git clone --depth 1 --branch "$ref" "$url" "$dir" || git clone --depth 1 "$url" "$dir"
}
clone_or_skip "https://github.com/FusionComputingLab/freegsnke" "vendor/freegsnke" "v2.1.0"
clone_or_skip "https://github.com/tokamak-energy/gsfit" "vendor/gsfit" "v0.0.3"
clone_or_skip "https://github.com/tokamak-energy/rtgsfit" "vendor/rtgsfit" "v0.1.0-rollback"
python tools/install_deps.py --mode vendor
