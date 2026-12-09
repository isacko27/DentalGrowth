#!/bin/bash
# Montaje de la v2 (4 clips Hailuo, un movimiento por clip, + clip4 de v1 como final). Sonido: mix_v2.py (Epidemic, normalizado por pico).
B=/tmp/claude-0/s/882392115494/scratchpad; cd $B/edit2
V="scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1"
seg(){ ffmpeg -y -i ../clips2/$1.mp4 -vf "$V,trim=$2:$3,setpts=(PTS-STARTPTS)/$4,fps=30" -an $5.mp4; }
seg a 1.5 5.9 1.5 s1; seg b 0.3 5.6 1.25 s2; seg c 1.4 5.9 1.25 s3; seg d 0.3 5.9 1.4 s4
printf "file s1.mp4\nfile s2.mp4\nfile s3.mp4\nfile s4.mp4\n" > l.txt
ffmpeg -y -f concat -i l.txt -loop 1 -framerate 30 -i ../build/watermark.png -filter_complex "[0][1]overlay=shortest=1" -c:v libx264 -crf 18 -pix_fmt yuv420p a.mp4
cp ../edit/s4.mp4 end.mp4; printf "file a.mp4\nfile end.mp4\n" > l2.txt
ffmpeg -y -f concat -i l2.txt -c:v libx264 -crf 18 -pix_fmt yuv420p v.mp4
python3 mix.py   # -> sfx.wav
ffmpeg -y -i v.mp4 -i sfx.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart piloto_v2.mp4
