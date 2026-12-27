#!/bin/bash
# кадрлардың бір бөлігін 4 ағынмен шығару: part.sh EP басы соңы шығыс.mp4
export EP=$1; a=$2; n=$(($3-$2)); O=../../.matin/uishik$EP; p=(); : > $O/lp.txt
for i in 0 1 2 3; do ( set -o pipefail; node render.js video $((a+n*i/4)) $((a+n*(i+1)/4)) | ffmpeg -v error -y -f image2pipe -framerate 30 -c:v mjpeg -i - -c:v libx264 -preset fast -threads 1 -crf 17 -maxrate ${MR:-8M} -bufsize 16M -pix_fmt yuv420p -vf scale=out_color_matrix=bt709:out_range=tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 $O/q$i.mp4 ) & p+=($!); echo "file 'q$i.mp4'" >> $O/lp.txt; done
for x in ${p[@]}; do wait $x || exit 1; done; ffmpeg -v error -y -f concat -safe 0 -i $O/lp.txt -c copy $O/$4
