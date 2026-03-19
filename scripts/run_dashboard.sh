#!/bin/bash
# Run the Genomics Data Explorer dashboard locally

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"

cd "$PROJECT_ROOT"

# Ensure the package is installed
if ! python -c "import entegral" 2>/dev/null; then
    echo "Installing entegral package..."
    pip install -e .
fi

echo "Starting Genomics Data Explorer..."
streamlit run src/entegral/dashboard/app.py "$@"
