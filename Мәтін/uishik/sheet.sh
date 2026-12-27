#!/bin/bash
# sheet.sh "t1,t2,..." out.jpg cols  -> кадрлар торы
O=$(mktemp -d); C=${3:-6}
node render.js frames "$1" "$O" || exit 1
N=$(ls "$O" | wc -l)
ffmpeg -v error -y -i "$O/f%02d.jpg" -vf "scale=360:-1,pad=368:648:4:4:color=0x222222,tile=${C}x$(( (N+C-1)/C ))" -frames:v 1 -q:v 3 "$2"
