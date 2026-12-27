#!/usr/bin/env bash
# Usage: assemble.sh <output.mp4>. Needs finished frames, w/cap and w/mix.wav.
set -euo pipefail
OUT=$(realpath -m "$1"); cd "$STUDIO_WORK/w"; rm -rf up; mkdir up
ffmpeg -v error -y -i mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=9 -ar 48000 mixn.wav
ls fr/*.png | xargs -P4 -n8 sh -c 'for f; do n=$(basename "$f"); ffmpeg -v error -y -i "$f" -i "cap/$n" -filter_complex "[0]scale=1080:1920:flags=lanczos,unsharp=5:5:0.5[a];[a][1]overlay=0:0" -compression_level 1 "up/$n"; done' _
ffmpeg -v error -y -framerate 24 -i up/%05d.png -i mixn.wav -c:v libx264 -preset slow -crf 18 -maxrate 4800k -bufsize 9600k -g 48 -flags +cgop -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 128k -ac 2 -shortest -movflags +faststart -use_editlist 0 "$OUT"
ffprobe -v error -show_entries stream=codec_name,width,height,duration -of csv=p=0 "$OUT"; ls -la "$OUT"
