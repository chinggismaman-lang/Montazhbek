#!/bin/bash
# дауыс + репозиторийдегі әуен + дыбыс эффектілері. Репо түбірінен іске қосылады (sfx2.wav-ты music.py жасайды)
W=.matin/eki-juma-2027
ffmpeg -v error -y -i $W/voice.wav -ss 68.04 -t 38 -i "music/әсерлі/romantic-inspiration.mp3" -i $W/sfx2.wav -filter_complex "[0:a]loudnorm=I=-16:TP=-2:LRA=7,aresample=48000,asplit[v][k];[1:a]aresample=48000,loudnorm=I=-21:TP=-4:LRA=14,aresample=48000,equalizer=f=2600:t=q:w=1.1:g=-2.5,afade=t=in:d=0.25,afade=t=out:st=35.8:d=2.15[m];[m][k]sidechaincompress=threshold=0.03:ratio=2.4:attack=60:release=450[d];[2:a]volume=0.8[s];[v][d][s]amix=3:normalize=0:duration=longest,atrim=0:37.97,volume=2.3dB,alimiter=limit=0.84:level=0[a]" -map "[a]" -ar 48000 -ac 2 $W/mix.wav
