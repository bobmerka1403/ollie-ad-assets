#!/bin/bash
# Bouwt IL_4 opnieuw: bash bouw.sh <scratch-framemap>
# Zelfde stappen als tools/build.sh, maar met het extra laatste getal (110) voor comp_officer.py:
# officer_nr4 heeft het hoofd links in beeld, het beeld wordt links 110 px verbreed zodat het hoofd op Brandons plek komt.
set -e
d=$(dirname $(readlink -f $0)); F=$1; N=$d/../../..; L=$d/..
O=$(ls $N/../../concurrenten/brandon-generaal-wv03-2026-12-25/IL/IL_4_*.mp4)
python3 $d/patch4.py
rm -rf $F; node $N/render.js $d/src/ad.html $F 0 856
python3 $N/comp_officer.py $N/_officers-2026-12-25/officer_nr4.mp4 $F 72,85,1125 104,213,980 218 203 244 152 110
mkdir -p $d/out; ffmpeg -v error -y -i $O -vn -c:a copy $d/out/brandon_audio.m4a
ffmpeg -v error -y -framerate 30 -start_number 0 -i $F/%04d.jpg -i $d/out/brandon_audio.m4a -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart $L/definitief/IL_4_im-fine_Ollie.mp4
ffmpeg -v error -y -i $O -i $L/definitief/IL_4_im-fine_Ollie.mp4 -filter_complex "[0:v]scale=540:960[a];[1:v]scale=540:960[b];[a][b]hstack" -map 1:a -c:v libx264 -crf 20 -pix_fmt yuv420p -c:a copy $L/vergelijking/IL_4_im-fine_vergelijking.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 $O; ffprobe -v error -show_entries format=duration -of csv=p=0 $L/definitief/IL_4_im-fine_Ollie.mp4
