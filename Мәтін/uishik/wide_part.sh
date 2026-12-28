#!/bin/bash
# YouTube нұсқасының бір бөлімі: wide_part.sh EP -> .matin/youtube/epN.mp4 (тарау картасы + бөлім)
export EP=$1; O=../../.matin/youtube; mkdir -p $O
read a b < <(node wide_render.js shots | python3 -c "import json,sys;j=json.load(sys.stdin);print(-round(j['intro']*30),round(j['cut']*30))"); n=$((b-a)); p=(); : > $O/l$EP.txt
for i in 0 1 2 3; do ( set -o pipefail; node wide_render.js video $((a+n*i/4)) $((a+n*(i+1)/4)) | ffmpeg -v error -y -f image2pipe -framerate 30 -c:v mjpeg -i - -c:v libx264 -preset fast -threads 1 -crf 17 -maxrate 10M -bufsize 20M -pix_fmt yuv420p -vf scale=out_color_matrix=bt709:out_range=tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 $O/e${EP}_$i.mp4 ) & p+=($!); echo "file 'e${EP}_$i.mp4'" >> $O/l$EP.txt; done
for x in ${p[@]}; do wait $x || exit 1; done; ffmpeg -v error -y -f concat -safe 0 -i $O/l$EP.txt -c copy $O/ep$EP.mp4 && echo "EP$EP $n"
