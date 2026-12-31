#!/bin/bash
# render_all.sh <frames dir> <a-b> [w=1080] [query]: J=4 browsers, continues where it stopped, a browser that dies is started again
D="$(cd "$(dirname "$0")" && pwd)"; export PROJ="$D:$D/../init:$D/../karton:$D/../kariton:$D/../kotse:$D/../yero:$D/../palayok:$D/../tubo"; cd "$D/../bote"
J=${J:-4}; for j in $(seq 0 $((J-1))); do (for k in 1 2 3 4; do RESUME=1 JOB=$j/$J node render.mjs "$1" "$2" ${3:-1080} 1 "$4" > "$1.$j.log" 2>&1 && break; sleep 5; done) & done; wait; ls "$1" | grep -c 'jpg$'; grep -h ERR "$1".*.log | head -3
