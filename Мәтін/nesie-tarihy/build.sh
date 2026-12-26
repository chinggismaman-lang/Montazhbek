#!/bin/bash
# бөліктер + дыбыс -> Дайын/nesie-tarihy_vN.mp4
set -e; cd "$(dirname "$0")/../.."; O=.matin/nesie; python3 Мәтін/nesie-tarihy/audio.py
printf "file 'p%d.mp4'\n" 0 1 2 3 > $O/l.txt
ffmpeg -v error -y -f concat -safe 0 -i $O/l.txt -i $O/mix.wav -map 0:v -map 1:a -vf scale=out_range=tv:out_color_matrix=bt709,format=yuv420p -c:v libx264 -preset fast -crf 20 -maxrate 6500k -bufsize 13M -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -af "volume=2.3dB,alimiter=limit=0.84:level=false,aresample=48000" -c:a aac -b:a 256k -movflags +faststart -t 57 "$1"
