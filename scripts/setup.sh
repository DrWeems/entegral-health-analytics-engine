#!/bin/bash
# Setup script for Streamlit deployment

set -e

mkdir -p ~/.streamlit/

cat > ~/.streamlit/credentials.toml << EOF
[general]
email = ""
EOF

cat > ~/.streamlit/config.toml << EOF
[server]
headless = true
enableCORS = false
port = ${PORT:-8501}
EOF

echo "Streamlit configuration complete."
