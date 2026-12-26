#!/bin/bash
# mux.sh <бөлім> <жұмыс папкасы> <дыбыс.wav>
cd "$(dirname "$0")"; o=../Дайын/shekara-$1_v1.mp4; ffmpeg -v error -y -i $2/video.mp4 -i $3 -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart $o; ls -la $o; ffprobe -v error -show_entries stream=codec_name,width,height,duration -of csv=p=0 $o
