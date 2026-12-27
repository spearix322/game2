#!/usr/bin/env bash
# Usage: render.sh <episode dir>. Resumable; run it in the background (about 75 min on 4 cores).
set -euo pipefail
EP=$(cd "$1" && pwd); cd "$STUDIO_WORK"
export SPP=8 DQ=FAST MB=3 DB=1
for l in w/fr/*.lock; do [ -e "$l" ] && [ ! -s "${l%.lock}" ] && rm -f "$l"; done || true
b/bin/python "$EP/scene.py" all > w/r1.log 2>&1 & p1=$!
b/bin/python "$EP/scene.py" all > w/r2.log 2>&1 & p2=$!
wait $p1; wait $p2; ls w/fr/*.png | wc -l
