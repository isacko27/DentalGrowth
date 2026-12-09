#!/bin/bash
# usage: finish.sh clip.mp4 out.mp4 [tail_seconds]
set -e
B=/tmp/claude-0/s/882392115494/scratchpad
IN=$1; OUT=$2; T=${3:-3.2}; W=$(mktemp -d -p $B)
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$IN")
FPS=$(ffprobe -v error -select_streams v -show_entries stream=r_frame_rate -of csv=p=0 "$IN")
# main body, lanczos to 1080x1920
ffmpeg -v error -y -i "$IN" -vf "scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1" -an -c:v libx264 -crf 14 -pix_fmt yuv420p -r $FPS $W/body.mp4
# last frame -> smooth S-curve push-in (smoothstep), supersampled to avoid zoompan jitter
ffmpeg -v error -y -sseof -0.1 -i $W/body.mp4 -frames:v 1 -update 1 $W/last.png
N=$(python3 -c "print(round($T*float(eval('$FPS'))))")
ffmpeg -v error -y -loop 1 -i $W/last.png -vf "scale=4320:7680:flags=lanczos,zoompan=z='1+0.05*(3*pow(on/($N-1),2)-2*pow(on/($N-1),3))':x='iw/2-(iw/zoom/2)':y='ih*0.42-(ih/zoom*0.42)':d=$N:s=1080x1920:fps=$FPS" -frames:v $N -c:v libx264 -crf 16 -pix_fmt yuv420p $W/tail.mp4
printf "file '$W/body.mp4'\nfile '$W/tail.mp4'\n" > $W/l.txt
TOT=$(python3 -c "print($D+$T)")
ES=$(python3 -c "print($D+0.35)")
ffmpeg -v error -y -f concat -safe 0 -i $W/l.txt -loop 1 -i $B/build/watermark.png -loop 1 -i $B/build/endcard.png -filter_complex \
"[1]format=rgba,fade=out:st=$ES:d=0.4:alpha=1[wm];[2]format=rgba,fade=in:st=$ES:d=0.7:alpha=1[ec];[0][wm]overlay=shortest=1[a];[a][ec]overlay=shortest=1" \
-t $TOT -c:v libx264 -crf 17 -pix_fmt yuv420p -r $FPS $W/video.mp4
echo "$W/video.mp4 dur=$TOT body=$D"
