#!/usr/bin/env bash
# Resumable: STUDIO_WORK=<work dir> render.sh. Waits for plates, then renders all missing frames with 2 workers.
cd "$STUDIO_WORK"; E=$(dirname "$(realpath "$0")"); export SPP=8; [ "${ASPECT:-}" = 16x9 ] && export RES=1138x640 || export RES=640x1138
while pgrep -f "scene.py plates" >/dev/null; do sleep 5; done
[ "$(ls w/pl/*.png 2>/dev/null | wc -l)" = 17 ] || b/bin/python "$E/scene.py" plates > w/plates.log 2>&1
mkdir -p w/fr; for l in w/fr/*.lock; do [ -e "${l%.lock}" ] || rm -f "$l"; done
b/bin/python "$E/scene.py" all > w/r1.log 2>&1 & b/bin/python "$E/scene.py" all > w/r2.log 2>&1 & wait
echo done "$(ls w/fr/*.png | wc -l)"
