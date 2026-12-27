#!/bin/bash
# G=1 draws the caption zone
# stills.sh <outname> <frames|shots> [w]  -> contact sheet; frames rendered by 3 parallel browsers
cd "$(dirname "$0")"; O=$S/out/$1; rm -rf "$O"; F=$2; W=${3:-540}
if [ "$F" = shots ]; then F=$(timeout 60 node render.mjs $O.probe 0 270 2>&1 | grep -o 'SHOTS .*' | cut -d' ' -f2); fi
for j in 0 1 2 3; do JOB=$j/4 timeout 280 node render.mjs "$O" "$F" $W & done 2>&1 | grep -v ReadPixels | cut -c1-500; wait
n=$(ls "$O"/*.jpg | wc -l); ffmpeg -v error -y -pattern_type glob -i "$O/f*.jpg" -vf "${G:+drawbox=x=iw*.22:y=ih*.655:w=iw*.56:h=ih*.052:color=red@.9:t=4,}scale=${T:-300}:-1,tile=${C:-9}x$(( (n + ${C:-9} - 1) / ${C:-9} ))" -frames:v 1 -q:v 2 "$O.jpg"; echo "$n stills: $F"
