#!/bin/bash
# finish.sh <frames dir> <voice.wav> <out.mp4> <seconds>: captions + voice, 1080x1920 30 fps, -14 LUFS / -2 dBTP. Never overwrites.
set -e; D="$(cd "$(dirname "$0")" && pwd)"; [ -e "$3" ] && { echo "exists: $3"; exit 1; }
T=$(mktemp -d); python3 -I "$D/captions.py" "$T/c.ass" "$4" >/dev/null
AF="atrim=0:$4,asetpts=N/SR/TB,afade=t=out:st=$(python3 -c "print(round($4-.06,3))"):d=0.06"
M=$(ffmpeg -hide_banner -nostats -i "$2" -af "$AF,loudnorm=I=-14:TP=-2:LRA=11:print_format=json" -f null - 2>&1 | sed -n '/^{/,/^}/p')
[ -n "$M" ] || { echo 'loudness measurement failed'; exit 1; }
g() { echo "$M" | python3 -c "import json,sys; print(json.load(sys.stdin)['$1'])"; }
LN="loudnorm=I=-14:TP=-2:LRA=11:linear=true:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset)"
ffmpeg -v error -framerate 30 -i "$1/f%04d.jpg" -i "$2" -t "$4" -vf "subtitles=$T/c.ass:fontsdir=$D/web,format=yuv420p" -af "$AF,$LN,aresample=48000" -c:v libx264 -preset medium -crf 17 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -movflags +faststart "$3"
rm -r "$T"
