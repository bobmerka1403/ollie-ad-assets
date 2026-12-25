#!/bin/bash
# ../finish.sh <nr> <naam> <origineel-bestandsnaam> <officier-clip> [A-uitsnede] [B-uitsnede] [yA hA yB hB]
# Draai vanuit de videomap nadat fr/ volledig is gerenderd. Zet de officier erin, maakt eindbestand en vergelijking.
set -e
N=$1; NAME=$2; ORIG=../../../../../concurrenten/brandon-generaal-wv03-2026-12-25/BR/$3; CLIP=$4
A=${5:-0,20,1180}; B=${6:-60,178,700}
python3 ../../../comp_officer.py $CLIP fr $A $B ${7:-218} ${8:-187} ${9:-245} ${10:-150} ${11:-}
mkdir -p out; cp -n $CLIP out/off_clip.mp4 || true
ffmpeg -v error -y -i $ORIG -vn -c:a copy out/brandon_audio.m4a
ffmpeg -v error -y -framerate 30 -i fr/%04d.jpg -i out/brandon_audio.m4a -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart ../definitief/BR_${N}_${NAME}_Ollie.mp4
ffmpeg -v error -y -i $ORIG -i ../definitief/BR_${N}_${NAME}_Ollie.mp4 -filter_complex "[0:v]scale=540:960[a];[1:v]scale=540:960[b];[a][b]hstack" -map 1:a -c:v libx264 -crf 20 -pix_fmt yuv420p -c:a copy ../vergelijking/BR_${N}_${NAME}_vergelijking.mp4
ffprobe -v error -show_entries format=duration,size -of csv=p=0 ../definitief/BR_${N}_${NAME}_Ollie.mp4
