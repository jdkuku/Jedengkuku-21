#!/bin/bash
# render-parts.sh <composition> <out.mp4> <frames> <audio.wav> [parts] [parts at once]
# Draws a video in parts, each in its own browser, then joins them and adds the sound. Without a graphics card all tabs
# of one browser share one core, so separate browsers are about three times faster. Parts that are already done are kept.
set -e; cd "$(dirname "$0")"; ID=$1; OUT=$2; N=$3; WAV=$4; K=${5:-3}; J=${6:-3}; W="$OUT.parts"; mkdir -p "$W"
npm run -s world; rm -rf "$W/bundle"; npx remotion bundle src/index.ts --out-dir "$W/bundle" --log=error >/dev/null
part() { local a=$(( $1 * N / K )) b=$(( ($1 + 1) * N / K - 1 )) f; f=$(printf '%s/p%03d.mp4' "$W" "$1"); [ -s "$f" ] && return 0
  npx remotion render "$W/bundle" "$ID" "$f.tmp.mp4" --frames=$a-$b --muted --concurrency=1 --crf=16 --log=error 2>&1 | grep -v "GPU stall" || true; [ -s "$f.tmp.mp4" ] && mv "$f.tmp.mp4" "$f"; echo "part $1: frames $a-$b"; }
export -f part; export W ID N K; seq 0 $((K - 1)) | xargs -P "$J" -I{} bash -c 'part {}'
: > "$W/list.txt"; for i in $(seq 0 $((K - 1))); do printf "file 'p%03d.mp4'\n" "$i" >> "$W/list.txt"; done
ffmpeg -v error -y -f concat -safe 0 -i "$W/list.txt" -i "$WAV" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart -t "$(awk "BEGIN{print $N/30}")" "$OUT"
ffprobe -v error -select_streams v -count_packets -show_entries stream=nb_read_packets,pix_fmt,color_space -of csv=p=0 "$OUT"
