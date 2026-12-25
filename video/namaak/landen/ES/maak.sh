#!/bin/bash
# maak.sh <map, bv ES_6_soon> <origineel.mp4> <frames-map> <officier-clip> <uitsnede A> <uitsnede B> [yA hA yB hB]
# Zet de officier in de gerenderde frames, legt de originele audio eronder en maakt eindbestand en vergelijking.
set -e; cd "$(dirname "$0")"; N=$1; O=$2; FR=$3; CL=$4; A=$5; B=$6; shift 6
python3 comp_officer_es.py "$CL" "$FR" "$A" "$B" ${@:-218 203 245 150}
ffmpeg -v error -y -i "$O" -vn -c:a copy $N/out/brandon_audio.m4a
ffmpeg -v error -y -framerate 30 -i "$FR/%04d.jpg" -i $N/out/brandon_audio.m4a -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart definitief/${N}_Ollie.mp4
ffmpeg -v error -y -i "$O" -i definitief/${N}_Ollie.mp4 -filter_complex "[0:v]scale=540:960[a];[1:v]scale=540:960[b];[a][b]hstack" -map 1:a -c:v libx264 -crf 20 -pix_fmt yuv420p -c:a copy vergelijking/${N}_vergelijking.mp4
ffprobe -v error -show_entries format=duration,size -of csv=p=0 definitief/${N}_Ollie.mp4
