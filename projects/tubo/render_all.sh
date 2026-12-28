#!/bin/bash
# render_all.sh <frames dir> <a-b>: full-size frames with 4 browsers; finished frames are skipped, so it can be restarted
export PROJ="$(cd "$(dirname "$0")" && pwd)"; cd "$PROJ/../bote"; mkdir -p "$1"
for j in 0 1 2 3; do RESUME=1 JOB=$j/4 node render.mjs "$1" "$2" 1080 > "$1.$j.log" 2>&1 & done; wait; ls "$1" | grep -c 'jpg$'; grep -h ERR "$1".*.log | head -3
