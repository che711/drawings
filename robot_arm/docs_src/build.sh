#!/usr/bin/env bash
# Builds both PDF descriptions and the dimensions drawing into build/.
# ./build.sh          build only
# ./build.sh install  build, then replace the PDFs and images/dimensions.png in robot_arm/
set -euo pipefail
cd "$(dirname "$0")"
PY=${PYTHON:-python3}; CHROME=${CHROME:-google-chrome}
mkdir -p build
PROFILE=$(mktemp -d); trap 'rm -rf "$PROFILE"' EXIT
chrome(){ "$CHROME" --headless=new --disable-gpu --no-first-run --user-data-dir="$PROFILE" "$@" >/dev/null 2>&1; }
for l in en ru; do
  "$PY" doc.py $l
  chrome --no-pdf-header-footer --print-to-pdf="$PWD/build/doc_$l.pdf" "file://$PWD/build/doc_$l.html"
done
"$PY" dims.py
chrome --hide-scrollbars --force-device-scale-factor=1.4 --window-size=1020,616 --screenshot="$PWD/build/dimensions.png" "file://$PWD/build/dimensions.html"
"$PY" check.py
if [ "${1:-}" = install ]; then
  cp build/doc_en.pdf ../robot_arm_description.pdf
  cp build/doc_ru.pdf ../robot_arm_description_ru.pdf
  cp build/dimensions.png ../images/dimensions.png
fi
