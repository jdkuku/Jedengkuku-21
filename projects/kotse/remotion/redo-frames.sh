#!/bin/bash
# redo-frames.sh <composition> <parts dir of render-shots.sh> <new parts dir> <frames.txt: one frame number per line> [at once 3]
# Draws only the listed frames again and puts them into the finished parts (written to a new folder, the old parts stay as they are).
# Can be started again: pictures that exist are kept.
set -e; cd "$(dirname "$0")"; ID=$1; W=$(cd "$2" && pwd); mkdir -p "$3/png"; O=$(cd "$3" && pwd); L=$(realpath "$4"); J=${5:-3}
todo() { while read -r f; do [ -s "$(printf '%s/png/%05d.png' "$O" "$f")" ] || echo "$f"; done < "$L"; }
if [ -n "$(todo)" ]; then npm run -s world; B="$O/bundle.$$"; npx remotion bundle src/index.ts --out-dir "$B" --log=error >/dev/null; todo > "$O/todo.txt"; split -n "l/$J" -d "$O/todo.txt" "$O/todo."
  for t in "$O"/todo.[0-9]*; do [ -s "$t" ] && split -l 60 -d "$t" "$t.p"; done
  job() { for q in "$1".p*; do [ -s "$q" ] || continue; d="$O/new_${q//[^0-9]/_}"; npx remotion render "$B" "$ID" "$d" --frames="$(paste -sd, "$q")" --image-format=png --concurrency=1 --muted --log=error 2>&1 | grep -v "GPU stall" || true
      for p in "$d"/*.png; do n=$(basename "$p" .png | grep -o '[0-9]*$'); mv "$p" "$(printf '%s/png/%05d.png' "$O" "$((10#$n))")"; done; rm -r "$d" "$q"; echo "$(date +%T) $(ls "$O/png" | wc -l) pictures"; done; }
  for t in "$O"/todo.[0-9][0-9]; do job "$t" & done; wait; rm -rf "$B" "$O"/todo.*; fi
[ -z "$(todo)" ] || { echo "still missing: $(todo | wc -l)"; exit 1; }
python3 -I patch-parts.py "$W" "$O"
