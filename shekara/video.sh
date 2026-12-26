#!/bin/bash
# video.sh <бөлім> <ұзақтық сек> <жұмыс папкасы> — 4 бөлікке бөліп рендерлеу
set -e; cd "$(dirname "$0")"; n=$1; F=$(python3 -c "print(int($2*30))"); o=$3; mkdir -p $o; pids=()
for i in 0 1 2 3; do (set -o pipefail; node render.js $n video $((F*i/4)) $((F*(i+1)/4)) 30 | ffmpeg -v error -y -f image2pipe -c:v mjpeg -r 30 -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -preset fast -crf 17 -threads 1 -colorspace bt709 -color_primaries bt709 -color_trc bt709 $o/v$i.mp4) & pids+=($!); done
for p in ${pids[@]}; do wait $p; done
for i in 0 1 2 3; do echo "file 'v$i.mp4'"; done > $o/l.txt; ffmpeg -v error -y -f concat -safe 0 -i $o/l.txt -c copy $o/video.mp4; echo VIDEO OK
