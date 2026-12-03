#!/usr/bin/env bash
set -euo pipefail
NAME="Bilal-Charni-Portfolio"
ARCH="$(uname -m)"
rm -rf build dist
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
pyinstaller app.spec
codesign --force --deep --sign - "dist/${NAME}.app"
codesign -dv "dist/${NAME}.app"
OUT="${NAME}-mac-${ARCH}.zip"
ditto -c -k --sequesterRsrc --keepParent "dist/${NAME}.app" "$OUT"
mkdir -p downloads
mv "$OUT" downloads/
test -s "downloads/${OUT}"
echo "OK -> downloads/${OUT}"