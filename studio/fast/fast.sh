#!/usr/bin/env bash
# fast.sh <epNN> prep | still <f,f> | plates | render | finish      needs STUDIO_WORK with b/ t/ models/ and w/win_*.png
set -euo pipefail; [ "$2" != finish ] || set -- "$1" finish "$(realpath -m "$3")"
F=$(dirname "$(realpath "$0")"); export EP=$F/../episodes/$1 PYTHONDONTWRITEBYTECODE=1 RES=${RES:-640x1138}; cd "$STUDIO_WORK"; mkdir -p w/cap w/fr w/pl; PY=t/bin/python
case $2 in
prep) rm -f w/cap/*; $PY $F/tts.py; $PY $F/caps.py > w/caps.log & $PY $F/mix.py & $PY -c "
import sys,os;sys.path[:0]=[os.environ['EP'],'$F'];import screens as s,kit
from PIL import Image
N=[l for l in kit.tl['lines'] if l['shot'][0]=='s'];o=Image.new('RGB',(len(N)*330,990))
for j,l in enumerate(N):
    for r,q in enumerate((.35,.65,.98)): o.paste(s.draw(l['shot'],l['t0']+(l['t1']-l['t0'])*q).resize((324,324),3),(j*330,r*330))
if N: o.save('w/scr.png')" & wait;;
plates) b/bin/python $F/scene.py plates > w/plates.log 2>&1;;
render) for l in w/fr/*.lock; do [ -e "${l%.lock}" ] || rm -f "$l"; done; [ "$(ls w/pl | wc -l)" -ge "$($PY -c "import json;print(sum(l['shot'][0]=='s' for l in json.load(open('w/tl.json'))['lines']))")" ] || b/bin/python $F/scene.py plates > w/plates.log 2>&1
  for k in 1 2; do SPP=8 b/bin/python $F/scene.py all > w/r$k.log 2>&1 & done; wait; ls w/fr/*.png | wc -l;;
finish) O=$(realpath -m "$3"); N=$(ls w/fr/*.png | wc -l); Q=$(((N+3)/4)); P=(); for k in 0 1 2 3; do $PY $F/comp.py $((k*Q)) $(((k+1)*Q)) w/seg$k.mp4 & P+=($!); done; for p in "${P[@]}"; do wait $p; done
  printf "file seg%s.mp4\n" 0 1 2 3 > w/seg.txt; ffmpeg -v error -y -i w/mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=9 -ar 48000 w/mixn.wav
  ffmpeg -v error -y -f concat -i w/seg.txt -i w/mixn.wav -map 0:v -map 1:a -vf setsar=1 -c:v libx264 -preset slow -crf 18 -maxrate 4800k -bufsize 9600k -g 48 -flags +cgop -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 128k -ac 2 -shortest -movflags +faststart -use_editlist 0 "$O"
  D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$O"); ffmpeg -v error -y -i "$O" -vf "fps=30/$D,scale=240:-1,tile=10x3" -frames:v 1 w/final.jpg & 
  ffmpeg -hide_banner -nostats -i "$O" -vf blackdetect=d=0.05,freezedetect=d=0.5 -af ebur128=peak=true -f null - 2>&1 | grep -E "black_|freeze_|^    I:|^    Peak:"; wait; ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration -of csv=p=0 "$O"; ls -l "$O";;
esac
