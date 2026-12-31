#!/bin/bash
# bash Саудабай/render.sh 1 v1  (репо түбірінен) — 4 бөлік қатар
set -e; N=$1; D=.matin/saudabai-$N; T=$(python3 -c "import json;d=json.loads(open('$D/data.js').read().split('=',1)[1]);print(int(d['dur']*30))"); P=()
for k in 0 1 2 3; do node Саудабай/film.js $N video $((T*k/4)) $((T*(k+1)/4)) $D/p$k.mp4 & P+=($!); done; for p in ${P[@]}; do wait $p; done
printf "file 'p%d.mp4'\n" 0 1 2 3 > $D/list.txt
ffmpeg -v error -y -f concat -safe 0 -i $D/list.txt -i $D/mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:v libx264 -preset fast -crf 19 -maxrate 9M -bufsize 18M -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart Дайын/Саудабай_$N-күн_$2.mp4
