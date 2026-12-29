#!/bin/bash
# render-shots.sh <composition> <work dir> <cuts.txt> <frames> [shortest part] [parts at once] [only these parts, e.g. "3 17"]
# Draws a long film in parts that begin and end on a cut, each in its own browser. Parts that are done are kept, so it can be
# stopped and started again; to redo a shot, delete its part (or name it) and run it again. ../finish.sh joins the parts.
set -e; cd "$(dirname "$0")"; ID=$1; W=$2; CUTS=$3; N=$4; MIN=${5:-90}; J=${6:-3}; ONLY=$7; mkdir -p "$W"
awk -v n="$N" -v m="$MIN" -F, '{ a = $1; for (i = 2; i <= NF; i++) if ($i - a >= m) { print a, $i - 1; a = $i } print a, n - 1 }' "$CUTS" > "$W/parts.txt"
npm run -s world; B="$W/bundle.$$"; npx remotion bundle src/index.ts --out-dir "$B" --log=error >/dev/null
part() { local f; f=$(printf '%s/s%05d-%05d.mp4' "$W" "$1" "$2"); [ -s "$f" ] && return 0
  npx remotion render "$B" "$ID" "$f.tmp.mp4" --frames="$1-$2" --muted --concurrency=1 --crf=15 --log=error 2>&1 | grep -v "GPU stall" || true
  [ -s "$f.tmp.mp4" ] && [ "$(ffprobe -v error -select_streams v -count_packets -show_entries stream=nb_read_packets -of csv=p=0 "$f.tmp.mp4")" = "$(($2 - $1 + 1))" ] && mv "$f.tmp.mp4" "$f" && echo "$(date +%T) $1-$2"; }
export -f part; export W B ID
if [ -n "$ONLY" ]; then for k in $ONLY; do sed -n "$((k + 1))p" "$W/parts.txt"; done; else cat "$W/parts.txt"; fi | xargs -P "$J" -L 1 bash -c 'part $0 $1' || true
rm -r "$B"; echo "$(ls "$W"/s*-?????.mp4 | wc -l) of $(wc -l < "$W/parts.txt") parts"
