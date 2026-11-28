#!/usr/bin/env bash
# header.html -> header.png at 2x, with headless Chrome or Chromium.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
chrome=${CHROME:-$(command -v chromium || command -v google-chrome || command -v chromium-browser)}
"$chrome" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=2 --window-size=1280,320 \
  --virtual-time-budget=3000 --screenshot="$here/header.png" "file://$here/header.html" 2>/dev/null
echo "$here/header.png"
