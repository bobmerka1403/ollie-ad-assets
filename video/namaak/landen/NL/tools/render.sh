#!/bin/bash
# render.sh <map> <nr> <clip> <A> <B> <yA hA yB hB> <pad> <laatste frame>
set -e
N=/home/claude/ollie-ad-assets/video/namaak;L=$N/landen/NL;C=$N/../../concurrenten/brandon-generaal-wv03-2026-12-25;F=/tmp/nlr/$1
rm -rf /tmp/nlr/$1;mkdir -p $F $L/$1/out
node $N/render.js $L/$1/src/ad.html $F 0 ${11}
python3 $N/comp_officer.py $N/$3 $F $4 $5 $6 $7 $8 $9 ${10}
O=$(ls $C/IT/IT_$2_*.mp4)
ffmpeg -v error -y -i $O -vn -c:a copy $L/$1/out/brandon_audio.m4a
ffmpeg -v error -y -framerate 30 -start_number 0 -i $F/%04d.jpg -i $L/$1/out/brandon_audio.m4a -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart $L/definitief/$1_Ollie.mp4
ffmpeg -v error -y -i $O -i $L/definitief/$1_Ollie.mp4 -filter_complex "[0:v]scale=540:960[a];[1:v]scale=540:960[b];[a][b]hstack" -map 1:a -c:v libx264 -crf 22 -pix_fmt yuv420p -c:a copy $L/vergelijking/$1_vergelijking.mp4
echo $1 $(ffprobe -v error -show_entries format=duration,size -of csv=p=0 $L/definitief/$1_Ollie.mp4)
