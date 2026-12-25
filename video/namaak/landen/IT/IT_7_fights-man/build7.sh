#!/bin/bash
# build7.sh <scratch-framemap> : als tools/build.sh, maar met de linker verbreding (padL 40) die de ooglap-clip nodig heeft
# om het hoofd in band A even ver naar rechts te krijgen als bij Brandon. Eerst ./make.sh draaien.
set -e
d=$(dirname $(readlink -f $0));F=$1;T=$d/../tools;N=$d/../../..;O=$(ls $N/../../concurrenten/brandon-generaal-wv03-2026-12-25/IT/IT_7_*.mp4)
rm -rf $F; node $N/render.js $d/src/ad.html $F 0 856
python3 $N/comp_officer.py $N/v2-traded-privacy/out/grim_clip.mp4 $F 26,80,1000 67,176,940 218 203 244 151 40
mkdir -p $d/out; ffmpeg -v error -y -i $O -vn -c:a copy $d/out/brandon_audio.m4a
b=$(basename $d)
ffmpeg -v error -y -framerate 30 -start_number 0 -i $F/%04d.jpg -i $d/out/brandon_audio.m4a -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart $T/../definitief/${b}_Ollie.mp4
ffmpeg -v error -y -i $O -i $T/../definitief/${b}_Ollie.mp4 -filter_complex "[0:v]scale=540:960[a];[1:v]scale=540:960[b];[a][b]hstack" -map 1:a -c:v libx264 -crf 20 -pix_fmt yuv420p -c:a copy $T/../vergelijking/${b}_vergelijking.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 $O; ffprobe -v error -show_entries format=duration -of csv=p=0 $T/../definitief/${b}_Ollie.mp4
