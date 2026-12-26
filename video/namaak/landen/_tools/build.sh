#!/bin/bash
# build.sh <MK> <map-naam> <nr> <officier-clip t.o.v. video/namaak> <A x,y,w> <B x,y,w> <yA> <hA> <yB> <hB> <pad links, 0=geen> <laatste frame 747|856>
set -e
N=/home/claude/ollie-ad-assets/video/namaak;L=$N/landen/$1;F=/tmp/gen/$1/r$3;D=$L/$2;O=$(ls /home/claude/gen3/sd/$1/$1_$3_*.mp4)
mkdir -p $F $D/out $L/definitief $L/vergelijking; find $F -maxdepth 1 -name '*.jpg' -delete
exec 9>/tmp/gen/slot$(( $3 % 2 )); flock 9
node $N/render.js $D/src/ad.html $F 0 ${12}
P=${11}; if [ "$P" = 0 ]; then P=; fi
python3 $N/comp_officer.py $N/$4 $F $5 $6 $7 $8 $9 ${10} $P
ffmpeg -v error -y -i $O -vn -c:a copy $D/out/brandon_audio.m4a
ffmpeg -v error -y -framerate 30 -start_number 0 -i $F/%04d.jpg -i $D/out/brandon_audio.m4a -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart $L/definitief/$2_Ollie.mp4
ffmpeg -v error -y -i $O -i $L/definitief/$2_Ollie.mp4 -filter_complex "[0:v]scale=540:960[a];[1:v]scale=540:960[b];[a][b]hstack" -map 1:a -c:v libx264 -crf 22 -pix_fmt yuv420p -c:a copy $L/vergelijking/$2_vergelijking.mp4
echo "$2 orig $(ffprobe -v error -show_entries format=duration -of csv=p=0 $O) ons $(ffprobe -v error -show_entries format=duration -of csv=p=0 $L/definitief/$2_Ollie.mp4)"
