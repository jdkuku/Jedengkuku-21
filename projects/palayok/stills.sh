#!/bin/bash
# stills.sh <name> <frames|shots> [w=640] [extra query]: contact sheet at $S/out/<name>.jpg (4 browsers)
D="$(cd "$(dirname "$0")" && pwd)"; export PROJ="$D:$D/../tubo"; cd "$D/../bote"; O=$S/out/$1; rm -rf "$O"; F=$2; W=${3:-640}; Q="&ar=1.7777778${4:-}"
if [ "$F" = shots ]; then F=$(timeout 100 node render.mjs $O.probe 0 128 1 "$Q" 2>&1 | grep -o 'SHOTS .*' | cut -d' ' -f2); fi
for j in 0 1 2 3; do JOB=$j/4 timeout 280 node render.mjs "$O" "$F" $W 1 "$Q" & done 2>&1 | grep -v ReadPixels | cut -c1-600; wait
n=$(ls "$O"/*.jpg | wc -l); ffmpeg -v error -y -pattern_type glob -i "$O/f*.jpg" -vf "scale=${T:-$W}:-1,tile=${C:-3}x$(( (n + ${C:-3} - 1) / ${C:-3} ))" -frames:v 1 -q:v 2 "$O.jpg"; echo "$n stills: $F"
