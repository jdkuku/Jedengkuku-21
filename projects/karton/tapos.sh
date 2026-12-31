#!/bin/bash
# tapos.sh <frames dir> <mix.wav> <grade.cube> <out.mp4>: grade, join with the sound, -14 LUFS (a film without captions)
set -e; [ -e "$4" ] && { echo "$4 exists"; exit 1; }
J=$(ffmpeg -hide_banner -nostats -i "$2" -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p'); v() { echo "$J" | grep "\"$1\"" | grep -o '[-0-9.]*"$\|[-0-9.]*",$' | tr -d '",'; }
ffmpeg -v error -framerate 30 -i "$1/f%04d.jpg" -i "$2" -vf "lut3d=$3,vignette=PI/13,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -af "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(v input_i):measured_TP=$(v input_tp):measured_LRA=$(v input_lra):measured_thresh=$(v input_thresh):offset=$(v target_offset):linear=false,alimiter=limit=.84:level=false,aresample=48000" -c:v libx264 -preset medium -crf 17 -profile:v high -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 256k -shortest -movflags +faststart "$4"
ffmpeg -hide_banner -nostats -i "$4" -af ebur128=peak=true -f null - 2>&1 | tail -12 | grep -E "I:|Peak:"; ffprobe -v error -show_entries format=duration,size:stream=codec_name,width,height,nb_frames -of compact "$4"
