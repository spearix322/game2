#!/usr/bin/env bash
# One-time setup: Blender (bpy), Kokoro TTS and Python environments.
set -euo pipefail
: "${STUDIO_WORK:?set STUDIO_WORK to a scratch directory outside the repo}"
mkdir -p "$STUDIO_WORK/w" "$STUDIO_WORK/models"; cd "$STUDIO_WORK"
[ -d b ] || { uv venv -q -p 3.13 b; uv pip install -q -p b/bin/python bpy==5.3.1; }
[ -d t ] || { uv venv -q -p 3.12 t; uv pip install -q -p t/bin/python kokoro-onnx soundfile scipy pillow onnx; }
B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
for f in kokoro-v1.0.onnx voices-v1.0.bin; do [ -f models/$f ] || curl -fsSL -o models/$f $B/$f; done
