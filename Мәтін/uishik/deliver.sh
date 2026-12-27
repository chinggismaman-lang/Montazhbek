#!/bin/bash
# deliver.sh EP шығыс.mp4 : сурет+дыбыс қосу және тексеру
E=$1; O=../../.matin/uishik$E; V=../../Дайын/$2; S=$O/chk; mkdir -p $S
ffmpeg -v error -y -i $O/video.mp4 -i $O/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart $V; ls -la $V
ffprobe -v error -count_packets -show_entries stream=codec_name,duration,nb_read_packets -of csv=p=0 $V
ffmpeg -hide_banner -nostats -i $V -vn -af ebur128=peak=true:framelog=quiet -f null - 2>&1 | grep -E " I:|Peak:" &
ffmpeg -hide_banner -nostats -i $V -an -vf "scale=270:-1,freezedetect=n=0.0005:d=0.7" -f null - 2>&1 | grep freeze_start &
python3 edges.py $V & ffmpeg -v error -y -i $V -vf "fps=1/1.5,scale=170:-1,tile=13x5" -frames:v 1 $S/cs.jpg & wait
T=/tmp/claude-0/s/160644119322/scratchpad; H=$(python3 -c "import subprocess;print(float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','$V']))/2)")
ffmpeg -v error -y -i $V -t $H -vn $S/h1.wav; ffmpeg -v error -y -ss $H -i $V -vn $S/h2.wav
for i in 1 2; do python3 $T/trm.py $S/h$i.wav $S/h$i.json >/dev/null 2>&1 & done; wait
python3 - $E $S <<'P'
import json,re,difflib,sys
e,S=sys.argv[1:];n=lambda s:re.sub(r'\W','',s.lower())
h=''.join(n(w[0]) for f in('h1','h2') for w in json.load(open(f'{S}/{f}.json')))
t=n([l for l in open('texts.txt') if l[0]==e][0][2:]);print('дауыс сәйкестігі',round(difflib.SequenceMatcher(None,t,h,autojunk=False).ratio(),3))
P
