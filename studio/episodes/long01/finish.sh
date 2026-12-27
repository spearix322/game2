#!/usr/bin/env bash
# STUDIO_WORK=<work dir> finish.sh <out.mp4>  composite in 4 parts, encode, check
set -euo pipefail
E=$(dirname "$(realpath "$0")"); OUT=$(realpath -m "$1"); cd "$STUDIO_WORK"; [ "${ASPECT:-}" = 16x9 ] && export RES=1138x640 || export RES=640x1138; N=$(ls w/fr/*.png | wc -l); Q=$(((N+3)/4)); rm -f w/seg*.mp4
P=(); for k in 0 1 2 3; do t/bin/python "$E/comp.py" $((k*Q)) $(((k+1)*Q)) w/seg$k.mp4 & P+=($!); done; for p in "${P[@]}"; do wait $p; done
printf "file seg%s.mp4\n" 0 1 2 3 > w/seg.txt
ffmpeg -v error -y -i w/mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=9 -ar 48000 w/mixn.wav
ffmpeg -v error -y -f concat -i w/seg.txt -i w/mixn.wav -map 0:v -map 1:a -vf setsar=1 -c:v libx264 -preset medium -crf 21 -maxrate 3000k -bufsize 6000k -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 160k -ac 2 -shortest -movflags +faststart "$OUT"
echo frames $N; ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration -of csv=p=0 "$OUT"; ls -l "$OUT"
