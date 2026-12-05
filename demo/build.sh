#!/bin/sh
set -eu
cd "$(dirname "$0")"
# Reuse the approved original cinematic score without decoding or re-encoding it.
# Set DEMO_AUDIO_SOURCE to another film containing that exact AAC stream if needed.
DEMO_AUDIO_SOURCE="${DEMO_AUDIO_SOURCE:-../docs/assets/jp-proofcraft-demo.mp4}"
export DEMO_AUDIO_SOURCE
[ -f "$DEMO_AUDIO_SOURCE" ] || { echo 'Approved soundtrack source was not found. See README.md.' >&2; exit 1; }
mkdir -p out
node export-timeline.cjs > out/timeline.json
node render.cjs --readcheck
node render.cjs --stills
node render.cjs --video
# The renderer already outputs limited-range BT.709; keep that color treatment.
ffmpeg -y -v error -i out/video.mp4 -i "$DEMO_AUDIO_SOURCE" \
  -map 0:v:0 -map 1:a:0 -c copy -map_metadata -1 \
  -metadata title="JP Proofcraft — fictional workflow example" \
  -metadata artist="Jeferson Propheta" -movflags +faststart jp-proofcraft-demo.mp4
python quality.py

