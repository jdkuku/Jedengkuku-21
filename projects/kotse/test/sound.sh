#!/bin/bash
# sound.sh <sfx dir> <music dir> [test|group]: mixes the sound of the acting test or the cast test into ../remotion/public/audio, at -15 LUFS
set -e; H=$(cd "$(dirname "$0")" && pwd); O=$H/../remotion/public/audio; mkdir -p "$O"; T=$(mktemp -d); N=${3:-test}; C=$H; D=18.5; [ "$N" = group ] && C=$H/group && D=10
NOVO=1 PROJ=$C ${PY:-python3} "$H/../../bote/mix.py" none "$1" "$2" "$T/m.wav" $D
G=$(ffmpeg -hide_banner -nostats -i "$T/m.wav" -af ebur128 -f null - 2>&1 | awk '/^ *I:/{v=$2} END{print -15-v}')
ffmpeg -v error -y -i "$T/m.wav" -af "volume=${G}dB,alimiter=limit=.80:attack=3:release=80:level=0" -ar 48000 -c:a pcm_s16le "$O/$N.wav"
ffmpeg -hide_banner -nostats -i "$O/$N.wav" -af ebur128=peak=true -f null - 2>&1 | grep -E "^ *(I|Peak):" | tail -2
