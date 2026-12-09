#!/bin/bash
# Montaje de la v1 (4 clips Hailuo encadenados + cierre). Rutas originales del entorno de nube; ajustar B.
# Resultado: 17,1 s. Problemas: sonidos sintéticos colocados "a ojo", aceleración 2x constante, sonrisa repetida.
B=/tmp/claude-0/s/882392115494/scratchpad
V="scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1"
cd $B/edit
ffmpeg -y -i ../clips/c1.mp4 -vf "$V,setpts=PTS/2,fps=30" -an s1.mp4     # implantes, 2x
ffmpeg -y -i ../clips/c2.mp4 -vf "$V,setpts=PTS/2,fps=30" -an s2.mp4     # prótesis + alejamiento, 2x
ffmpeg -y -i ../clips/c3.mp4 -filter_complex "[0]$V,split[a][b];[a]trim=0:2.5,setpts=(PTS-STARTPTS)/1.5[x];[b]trim=2.5,setpts=PTS-STARTPTS[y];[x][y]concat=n=2:v=1,fps=30" -an s3.mp4
ffmpeg -y -i ../clips/c4.mp4 -loop 1 -framerate 30 -i ../build/endcard.png -filter_complex "[0]$V,trim=2.4,setpts=PTS-STARTPTS,fps=30,tpad=stop_mode=clone:stop_duration=2.6[v];[1]format=rgba,fade=in:st=2.9:d=0.6:alpha=1[e];[v][e]overlay=shortest=1" -t 6.1 -an s4.mp4
printf "file s1.mp4\nfile s2.mp4\nfile s3.mp4\n" > l.txt
ffmpeg -y -f concat -i l.txt -loop 1 -framerate 30 -i ../build/watermark.png -filter_complex "[0][1]overlay=shortest=1" -c:v libx264 -crf 18 -pix_fmt yuv420p a.mp4
printf "file a.mp4\nfile s4.mp4\n" > l2.txt
ffmpeg -y -f concat -i l2.txt -c:v libx264 -crf 18 -pix_fmt yuv420p v.mp4
# Efectos sintéticos (ffmpeg aevalsrc). Ejemplo del "ting":
# ffmpeg -f lavfi -i "aevalsrc='0.35*exp(-9*t)*(sin(2*PI*1800*t)+0.7*sin(2*PI*3120*t)+0.5*sin(2*PI*5410*t)+0.3*sin(2*PI*7900*t))':d=0.6" ting.wav
ev="whoosh:0:0.8 ting:1100:1 ting:1400:0.9 ting:1700:1 ting:2000:0.9 whoosh:2950:1 snap:3900:1 boom:3920:0.6 sparkle:4300:0.8 whoosh:4800:0.7 whoosh:6200:0.9 sparkle:9900:0.9 boom:11000:1 sparkle:12600:0.7 ting:13950:0.8 boom:13950:0.5"
in=""; fc=""; i=0
for e in $ev; do IFS=: read n ms vol <<< "$e"; in="$in -i ../sfx/$n.wav"; fc="$fc[$i]adelay=${ms}|${ms},volume=$vol[a$i];"; i=$((i+1)); done
mix=""; for j in $(seq 0 $((i-1))); do mix="$mix[a$j]"; done
ffmpeg -y $in -filter_complex "${fc}${mix}amix=inputs=$i:normalize=0,alimiter=limit=0.9,apad=whole_dur=17.1[o]" -map "[o]" -ar 48000 -ac 2 sfx.wav
ffmpeg -y -i v.mp4 -i sfx.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart piloto.mp4
