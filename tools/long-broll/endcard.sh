#!/bin/bash
# endcard.sh in.mp4 picture.jpg t0 out.mp4 : blurred video behind, picture centered from t0 to end
in=$1; pic=$2; t0=$3; out=$4
ffmpeg -nostdin -v error -y -i "$in" -loop 1 -i "$pic" -filter_complex "\
[0:v]split[a][b];[b]trim=start=$t0,setpts=PTS-STARTPTS,boxblur=20:2,eq=brightness=-0.25[bg0];\
[1:v]scale=1080:-2,format=rgba,fade=in:st=0:d=0.35:alpha=1[p];\
[bg0][p]overlay=(W-w)/2:(H-h)/2:shortest=1[e];\
[a]trim=end=$t0,setpts=PTS-STARTPTS[s];[s][e]concat=n=2:v=1:a=0,format=yuv420p[v]" \
 -map "[v]" -map 0:a -c:v libx264 -preset medium -crf 18 -r 30 -c:a copy -movflags +faststart "$out"
