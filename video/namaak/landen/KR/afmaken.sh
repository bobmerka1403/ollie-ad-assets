#!/bin/bash
# afmaken.sh <map> <origineel.mp4> <naam>  : audio uit het origineel, eindbestand en vergelijking (links Brandon, rechts Ollie)
set -e; D=$1; O=$2; N=$3
ffmpeg -v error -y -i "$O" -vn -c:a copy $D/out/brandon_audio.m4a
ffmpeg -v error -y -framerate 30 -i $D/fr/%04d.jpg -i $D/out/brandon_audio.m4a -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart definitief/${N}_Ollie.mp4
ffmpeg -v error -y -i "$O" -i definitief/${N}_Ollie.mp4 -filter_complex "[0:v]scale=540:960[a];[1:v]scale=540:960[b];[a][b]hstack" -map 1:a -c:v libx264 -crf 20 -pix_fmt yuv420p -c:a copy vergelijking/${N}_vergelijking.mp4
ffprobe -v error -show_entries format=duration,size -of csv definitief/${N}_Ollie.mp4
