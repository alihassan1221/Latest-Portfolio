#!/bin/sh
# Render tools/og.html to assets/img/og.png (1200x630 link preview image) with headless Chrome.
cd "$(dirname "$0")/.." || exit 1
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
  --headless=new --disable-gpu --hide-scrollbars --allow-file-access-from-files \
  --force-device-scale-factor=1 --window-size=1200,630 --virtual-time-budget=3000 \
  --screenshot="$PWD/assets/img/og.png" "file://$PWD/tools/og.html"
# Smaller JPEG copy for link previews (WhatsApp on phones skips large images).
sips -s format jpeg -s formatOptions 82 "$PWD/assets/img/og.png" --out "$PWD/assets/img/og.jpg" >/dev/null
