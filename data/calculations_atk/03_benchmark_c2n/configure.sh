#!/bin/bash
# Rewrite every run.sh from server.toml (needs mxhetero installed on this machine).
cd "$(dirname "$0")"
python -m mxhetero.cli bundle-config .
