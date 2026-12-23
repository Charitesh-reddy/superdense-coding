#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
[ -x venv/bin/python ] || python3 -m venv venv
echo "Installing packages (the first run takes a few minutes)..."
venv/bin/python -m pip install -q -r requirements.txt
venv/bin/python -m streamlit run app.py --server.showEmailPrompt false "$@"
