#!/usr/bin/env bash
# pixel.sh <epNN> audio | video <out.mp4>      pixel-game look; needs STUDIO_WORK with t/ and models/ (run fast/tts.py first)
set -euo pipefail; P=$(dirname "$(realpath "$0")"); export EP=$P/../episodes/$1 PYTHONDONTWRITEBYTECODE=1; [ "$2" != video ] || O=$(realpath -m "$3"); cd "$STUDIO_WORK"; PY=t/bin/python
case $2 in
audio) $PY $P/../fast/mix.py; ffmpeg -v error -y -i w/mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=9 -ar 48000 w/mixn.wav;;
video) Q=(); for k in 0 1 2 3; do $PY $P/render.py $k 4 w/px$k.mp4 & Q+=($!); done; for p in "${Q[@]}"; do wait $p; done; printf "file px%s.mp4\n" 0 1 2 3 > w/px.txt
  ffmpeg -v error -y -f concat -i w/px.txt -i w/mixn.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 17 -maxrate 9000k -bufsize 18000k -g 60 -flags +cgop -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart -use_editlist 0 "$O"
  ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration -of csv=p=0 "$O"; ls -l "$O";;
esac
