#!/bin/bash
# build.sh <dir> <name> <ver> <lastframe> <orig> <def> <officerclip> <yA> <hA> <yB> <hB>
set -e
v=$1; nm=$2; ver=$3; last=$4; orig=$5; def=$6; clip=$7; shift 7
cd /home/claude/ollie-ad-assets/video/namaak/$v
FR=/tmp/fr_$v; rm -rf $FR
node ../render.js src/ad.html $FR 0 $last
cp ../$clip out/off_clip.mp4 2>/dev/null || true
python3 ../comp_officer.py out/off_clip.mp4 $FR ${CROPA:-0,20,1180} ${CROPB:-60,178,700} "$@"
ffmpeg -v error -y -framerate 30 -i $FR/%04d.jpg -i out/brandon_audio.m4a -c:v libx264 -crf 17 -preset medium -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart out/${nm}_ollie_$ver.mp4
ffmpeg -v error -y -i $orig -i out/${nm}_ollie_$ver.mp4 -filter_complex "[0:v]scale=540:960:flags=lanczos[a];[1:v]scale=540:960:flags=lanczos[b];[a][b]hstack" -map 1:a -c:v libx264 -crf 20 -pix_fmt yuv420p -c:a copy ../uit/${nm}_vergelijking_$ver.mp4
cp out/${nm}_ollie_$ver.mp4 ../definitief-2026-12-25/$def
rm -rf $FR
echo done $v
