#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${LEMO_OPUSCAR_HOME:?Set LEMO_OPUSCAR_HOME to the pinned Lemo-Opuscar checkout. See README.md.}"
[ -f "$LEMO_OPUSCAR_HOME/core/render/mux.sh" ] || { echo 'Lemo mux script was not found.' >&2; exit 1; }
mkdir -p out
node export-timeline.cjs > out/timeline.json
node render.cjs --readcheck
node render.cjs --stills
python mix.py
node render.cjs --video
# The renderer already outputs limited-range BT.709; keep that color treatment.
LEMO_COLOR= sh "$LEMO_OPUSCAR_HOME/core/render/mux.sh" out/video.mp4 out/mix.wav gauntlet-loop-demo.mp4 24 0
python quality.py

