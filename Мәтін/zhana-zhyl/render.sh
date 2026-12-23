#!/bin/bash
# музыка мен кадрлар қатар жасалады, соңында біріктіріледі
set -eo pipefail
D=Мәтін/zhana-zhyl; W=.matin/zhana-zhyl; J=$(nproc); [ $J -gt 4 ] && J=4; F=1020
python3 $D/music.py & PM=$!
P=(); : > $W/list.txt
for ((k=0;k<J;k++)); do echo "file 'p$k.mp4'" >> $W/list.txt
 ( node $D/render.js $W/data.json $((F*k/J)) $((F*(k+1)/J)) | ffmpeg -v error -y -f image2pipe -framerate 30 -c:v mjpeg -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -preset veryfast -crf 18 -threads 2 -colorspace bt709 -color_primaries bt709 -color_trc bt709 $W/p$k.mp4 ) & P+=($!)
done
for x in $PM "${P[@]}"; do wait $x; done
v=1; while [ -e Дайын/zhana-zhyl_v$v.mp4 ]; do v=$((v+1)); done
ffmpeg -v error -y -f concat -i $W/list.txt -i $W/mix.wav -c:v copy -af loudnorm=I=-14:TP=-1.5 -ar 48000 -c:a aac -b:a 192k -t 34 -movflags +faststart Дайын/zhana-zhyl_v$v.mp4
cp $W/rf/07.jpg Дайын/zhana-zhyl_обложка.jpg
ls -l Дайын
