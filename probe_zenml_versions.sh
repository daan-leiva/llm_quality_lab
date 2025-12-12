#!/usr/bin/env bash
set -euo pipefail

# list of zenml versions to test, newest last
VERSIONS=(
  "0.74.0"
  "0.80.0"
  "0.80.2"
  "0.82.1"
  "0.84.3"
  "0.85.0"
  "0.90.0"
  "0.91.0"
)

# path to your scripts
CLEAN_ZENML="./clean_zenml.sh"
CLEAN_WS="./clean_workspace.sh"

if [ ! -x "$CLEAN_ZENML" ]; then
  echo "clean_zenml.sh not found or not executable"
  exit 1
fi

if [ ! -x "$CLEAN_WS" ]; then
  echo "clean_workspace.sh not found or not executable"
  exit 1
fi

echo "Starting ZenML version probe..."
echo "Python: $(python --version)"

for v in "${VERSIONS[@]}"; do
  echo
  echo "=================================================="
  echo ">>> Testing zenml==$v"
  echo "=================================================="

  # 1) install zenml without touching other deps
  if ! pip install --no-deps "zenml==${v}"; then
    echo "[FAIL] pip install zenml==${v} failed"
    exit 1
  fi

  # 2) reset zenml state
  if ! "$CLEAN_ZENML"; then
    echo "[FAIL] clean_zenml.sh failed for zenml==${v}"
    exit 1
  fi

  # 3) rebuild project / editable install
  if ! "$CLEAN_WS"; then
    echo "[FAIL] clean_workspace.sh failed for zenml==${v}"
    exit 1
  fi

  # 4) run your pipeline
  if python run_eval_pipeline.py; then
    echo "[OK] zenml==${v} ran pipeline successfully"
  else
    echo "[FAIL] zenml==${v} could NOT run the pipeline"
    echo "First failing version: ${v}"
    exit 1
  fi
done

echo
echo "All tested ZenML versions worked 🎉"
