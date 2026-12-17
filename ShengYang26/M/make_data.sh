#!/bin/sh
# Regenerates every test (01..49) from scratch and checks it against checksums.sha256.
# Usage: sh make_data.sh   (from this folder; needs python3 and g++)
set -e
python3 gen.py
g++ -O2 -std=c++17 -o /tmp/sy26_M ../M.cpp
for f in [0-9][0-9].in; do /tmp/sy26_M < "$f" > "${f%.in}.ans"; done
python3 validator.py [0-9][0-9].in
sha256sum -c --quiet checksums.sha256 && echo "all tests match checksums.sha256"
