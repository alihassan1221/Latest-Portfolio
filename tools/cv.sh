#!/bin/sh
# Render tools/cv.html to assets/Ali_Hassan_CV.pdf with headless Chrome.
cd "$(dirname "$0")/.." || exit 1
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
  --headless=new --disable-gpu --no-pdf-header-footer --virtual-time-budget=2000 \
  --print-to-pdf="$PWD/assets/Ali_Hassan_CV.pdf" "file://$PWD/tools/cv.html"
