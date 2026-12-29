#!/bin/bash
# finish.sh <work dir of render-shots.sh> <mix.wav> <out.mp4> <seconds>: joins the parts, burns in the captions, adds the sound at -14 LUFS. Never overwrites. CRF=22 PRE=slow makes a smaller file.
set -e; D="$(cd "$(dirname "$0")" && pwd)"; [ -e "$3" ] && { echo "exists: $3"; exit 1; }
T=$(mktemp -d); python3 -I "$D/captions_long.py" "$T/c.ass" "$4" >/dev/null
while read -r a b; do f=$(printf '%s/s%05d-%05d.mp4' "$(cd "$1" && pwd)" "$a" "$b"); [ -s "$f" ] || { echo "missing $f"; exit 1; }; echo "file '$f'"; done < "$1/parts.txt" > "$T/l.txt"
AF="atrim=0:$4,asetpts=N/SR/TB,afade=t=out:st=$(python3 -c "print(round($4-.06,3))"):d=0.06"
I=$(ffmpeg -hide_banner -nostats -i "$2" -af "$AF,ebur128" -f null - 2>&1 | awk '/^ *I:/{v=$2} END{print v}')
[ -n "$I" ] || { echo 'loudness measurement failed'; exit 1; }
LN="volume=$(python3 -c "print(round(-14-($I)+${TRIM:-0},2))")dB,aresample=192000,alimiter=limit=0.76:level=false:attack=1:release=50"
ffmpeg -v error -f concat -safe 0 -i "$T/l.txt" -i "$2" -map 0:v -map 1:a -t "$4" -vf "subtitles=$T/c.ass:fontsdir=$D/../bote/web,format=yuv420p" -af "$AF,$LN,aresample=48000" -r 30 -c:v libx264 -preset ${PRE:-medium} -crf ${CRF:-18} -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -movflags +faststart "$3"
rm -r "$T"
