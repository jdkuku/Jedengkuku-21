#!/bin/bash
# sound.sh <sfx dir> <music dir>: mixes the sound of the acting test into ../remotion/public/audio/test.wav, at -15 LUFS
set -e; H=$(cd "$(dirname "$0")" && pwd); O=$H/../remotion/public/audio; mkdir -p "$O"; T=$(mktemp -d)
NOVO=1 PROJ=$H ${PY:-python3} "$H/../../bote/mix.py" none "$1" "$2" "$T/m.wav" 18.5
G=$(ffmpeg -hide_banner -nostats -i "$T/m.wav" -af ebur128 -f null - 2>&1 | awk '/^ *I:/{v=$2} END{print -15-v}')
ffmpeg -v error -y -i "$T/m.wav" -af "volume=${G}dB,alimiter=limit=.80:attack=3:release=80:level=0" -ar 48000 -c:a pcm_s16le "$O/test.wav"
ffmpeg -hide_banner -nostats -i "$O/test.wav" -af ebur128=peak=true -f null - 2>&1 | grep -E "^ *(I|Peak):" | tail -2
