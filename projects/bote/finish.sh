#!/bin/bash
# finish.sh <frames dir> <mix.wav> <out.mp4> <seconds>: captions + sound (LUT=<grade.cube> grades the picture first, PRE=<filter> runs before it), 1080x1920 30 fps, -14 LUFS / -2 dBTP. Never overwrites.
set -e; D="$(cd "$(dirname "$0")" && pwd)"; [ -e "$3" ] && { echo "exists: $3"; exit 1; }
T=$(mktemp -d); python3 -I "$D/captions.py" "$T/c.ass" "$4" >/dev/null
AF="atrim=0:$4,asetpts=N/SR/TB,afade=t=out:st=$(python3 -c "print(round($4-.06,3))"):d=0.06"
I=$(ffmpeg -hide_banner -nostats -i "$2" -af "$AF,ebur128" -f null - 2>&1 | awk '/^ *I:/{v=$2} END{print v}')
[ -n "$I" ] || { echo 'loudness measurement failed'; exit 1; }
LN="volume=$(python3 -c "print(round(-14-($I)+${TRIM:-0},2))")dB,aresample=192000,alimiter=limit=0.76:level=false:attack=1:release=50" # gain, then a true-peak limiter
ffmpeg -v error -framerate 30 -i "$1/f%04d.jpg" -i "$2" -t "$4" -vf "${PRE:+$PRE,}${LUT:+lut3d=$LUT,vignette=PI/13,scale=out_color_matrix=bt709:out_range=tv,}subtitles=$T/c.ass:fontsdir=$D/web,format=yuv420p" -af "$AF,$LN,aresample=48000" -c:v libx264 -preset medium -crf ${CRF:-19} -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -movflags +faststart "$3"
rm -r "$T"
