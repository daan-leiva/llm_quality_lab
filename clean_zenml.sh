#!/usr/bin/env bash
# clean_zenml.sh
# Completely reset ZenML state for this user + this repo.
# Run this from the project root, with the venv you want already activated.

set -e

echo "---- Cleaning ZenML state ----"

PROJECT_ROOT="$(cd "$(dirname "$0")" && pwd)"
ZENML_HOME="${HOME}/.config/zenml"
REPO_ZEN_DIR="${PROJECT_ROOT}/.zen"

echo "Project root: ${PROJECT_ROOT}"
echo "ZenML home:   ${ZENML_HOME}"

# 1. Remove global ZenML store/config (this is where the 0.91.0 stuff lives)
if [ -d "${ZENML_HOME}" ]; then
  echo "Removing global ZenML dir: ${ZENML_HOME}"
  rm -rf "${ZENML_HOME}"
else
  echo "No global ZenML dir found at ${ZENML_HOME}"
fi

# 2. Remove repo-level ZenML config
if [ -d "${REPO_ZEN_DIR}" ]; then
  echo "Removing repo ZenML dir: ${REPO_ZEN_DIR}"
  rm -rf "${REPO_ZEN_DIR}"
fi

# 3. Re-init ZenML in this repo (this will recreate ~/.config/zenml and .zen with THIS ZenML version)
echo "Reinitializing ZenML in repo..."
cd "${PROJECT_ROOT}"
zenml init

echo "---- ZenML state cleaned and reinitialized ----"
echo "Active ZenML version in this venv is:"
zenml --version
