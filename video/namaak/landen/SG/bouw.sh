#!/bin/bash
# build_sg.sh <SG_dir> <lastframe> <orig> <officerclip rel video/namaak> <yA> <hA> <yB> <hB> [padL]   (CROPA/CROPB optional)
set -e
N=/home/claude/ollie-ad-assets/video/namaak
v=$1; last=$2; orig=$3; clip=$4; shift 4
cd $N/landen/SG/$v
FR=/tmp/fr_$v; rm -rf $FR
node $N/render.js src/ad.html $FR 0 $last
cp $N/$clip out/off_clip.mp4
python3 $N/comp_officer.py out/off_clip.mp4 $FR ${CROPA:-0,20,1180} ${CROPB:-60,178,700} "$@"
ffmpeg -v error -y -framerate 30 -i $FR/%04d.jpg -i out/brandon_audio.m4a -c:v libx264 -crf 17 -preset medium -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart ../definitief/${v}_Ollie.mp4
ffmpeg -v error -y -i $orig -i ../definitief/${v}_Ollie.mp4 -filter_complex "[0:v]scale=540:960:flags=lanczos[a];[1:v]scale=540:960:flags=lanczos[b];[a][b]hstack" -map 1:a -c:v libx264 -crf 20 -pix_fmt yuv420p -c:a copy ../vergelijking/${v}_vergelijking.mp4
rm -rf $FR
echo done $v
