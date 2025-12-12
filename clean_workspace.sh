#!/usr/bin/env bash
set -e
echo "---- Cleaning workspace for llm_quality_lab ----"

cd "$(dirname "$0")"

echo "Removing Python cache files..."
find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null
find . -type f -name "*.pyc" -delete 2>/dev/null

echo "Removing build artifacts..."
rm -rf build dist *.egg-info src/*.egg-info 2>/dev/null || true

echo "Reinstalling project in editable mode..."
if [ -z "$VIRTUAL_ENV" ]; then
    echo "No venv active, sourcing .venv312"
    source .venv312/bin/activate
fi

python -m pip install -e .

echo "Verifying import..."
python -c "import llm_quality_lab; print('llm_quality_lab import OK from', llm_quality_lab.__file__)"

echo "---- Workspace cleanup complete ----"
