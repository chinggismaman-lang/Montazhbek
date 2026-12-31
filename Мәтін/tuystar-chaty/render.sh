#!/bin/bash
# 4 бөлікті қатар рендерлеп, дыбыспен біріктіреді: render.sh <жұмыс папкасы> <шығыс.mp4>
set -e -o pipefail
N=3438; Q=860; pids=()
for k in 0 1 2 3; do a=$((k*Q)); b=$(( k==3 ? N : a+Q ))
 (node render.js seg $a $b | ffmpeg -v error -y -f image2pipe -c:v mjpeg -framerate 30 -i - -vf "scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p" -c:v libx264 -preset fast -crf 19 -maxrate 6M -bufsize 12M -threads 1 -colorspace bt709 -color_primaries bt709 -color_trc bt709 "$1/$k.mp4") & pids+=($!); done
for p in "${pids[@]}"; do wait $p; done
printf "file '%s'\n" $1/{0,1,2,3}.mp4 > $1/l.txt
ffmpeg -v error -y -f concat -safe 0 -i $1/l.txt -i dybys.wav -c:v copy -c:a aac -b:a 192k -t 114.6 -movflags +faststart "$2"
