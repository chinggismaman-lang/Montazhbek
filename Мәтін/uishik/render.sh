#!/bin/bash
# 4 бөлікке бөліп қатар рендерлеу -> .matin/uishik/video.mp4
export EP=${1:-1}; N=${2:-2601}; O=../../.matin/uishik; [ $EP != 1 ] && O=$O$EP; mkdir -p $O; P=4; pids=()
for i in 0 1 2 3; do a=$((N*i/P)); b=$((N*(i+1)/P))
 ( set -o pipefail; node render.js video $a $b | ffmpeg -v error -y -f image2pipe -framerate 30 -c:v mjpeg -i - -c:v libx264 -preset fast -threads 1 -crf 17 -maxrate 8M -bufsize 16M -pix_fmt yuv420p -vf "scale=out_color_matrix=bt709:out_range=tv" -colorspace bt709 -color_primaries bt709 -color_trc bt709 $O/p$i.mp4 ) & pids+=($!); done
for p in "${pids[@]}"; do wait $p || exit 1; done
for i in 0 1 2 3; do echo "file 'p$i.mp4'"; done > $O/l.txt
ffmpeg -v error -y -f concat -safe 0 -i $O/l.txt -c copy $O/video.mp4 && ffprobe -v error -count_packets -show_entries stream=nb_read_packets,width,height $O/video.mp4
