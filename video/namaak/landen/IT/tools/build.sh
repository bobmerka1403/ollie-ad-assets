#!/bin/bash
# build.sh <map> <nr> <scratch-frames> <officier.mp4> <A x,y,w> <B x,y,w> <yA hA yB hB> <laatste frame>
set -e
d=$1;n=$2;F=$3;T=$(dirname $(readlink -f $0));N=$T/../../..;O=$(ls $N/../../concurrenten/brandon-generaal-wv03-2026-12-25/IT/IT_${n}_*.mp4)
rm -rf $F; node $N/render.js $d/src/ad.html $F 0 ${@: -1}
python3 $N/comp_officer.py $4 $F $5 $6 $7 $8 $9 ${10}
mkdir -p $d/out; ffmpeg -v error -y -i $O -vn -c:a copy $d/out/brandon_audio.m4a
b=$(basename $d)
ffmpeg -v error -y -framerate 30 -start_number 0 -i $F/%04d.jpg -i $d/out/brandon_audio.m4a -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart $T/../definitief/${b}_Ollie.mp4
ffmpeg -v error -y -i $O -i $T/../definitief/${b}_Ollie.mp4 -filter_complex "[0:v]scale=540:960[a];[1:v]scale=540:960[b];[a][b]hstack" -map 1:a -c:v libx264 -crf 20 -pix_fmt yuv420p -c:a copy $T/../vergelijking/${b}_vergelijking.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 $O; ffprobe -v error -show_entries format=duration -of csv=p=0 $T/../definitief/${b}_Ollie.mp4
