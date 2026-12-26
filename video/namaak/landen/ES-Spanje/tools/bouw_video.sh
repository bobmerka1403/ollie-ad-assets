#!/bin/bash
# bouw_video.sh <nr> : rendert de Spanje-versie; officier en geluid komen uit de al goedgekeurde ES-versie
set -e; cd "$(dirname "$0")/.."; n=$1; D=$(ls -d ES_${n}_*); K=$(ls ../ES/definitief/ES_${n}_*.mp4); F=/home/claude/esp/f$n
rm -rf /home/claude/esp/f$n; mkdir -p $F; last=747; case $n in 3|4|7|8) last=856;; esac
node ../../render.js $D/src/ad.html $F 0 $last
python3 - "$K" "$F" "$D/src/ad.html" <<'P'
import cv2,sys,re
k,F,h=sys.argv[1:];b=[(int(a),int(c)) for a,c in re.findall(r'class="band" style="top:(\d+)px;height:(\d+)px"',open(h).read())]
c=cv2.VideoCapture(k);i=0
while i<312:
    ok,im=c.read()
    if i<130 or i>=269:
        y,hh=b[0] if i<130 else b[1];p=f'{F}/{i:04d}.jpg';f=cv2.imread(p);f[y*3:(y+hh)*3]=im[y*3:(y+hh)*3];cv2.imwrite(p,f,[1,95])
    i+=1
P
ffmpeg -v error -y -framerate 30 -i $F/%04d.jpg -i $K -map 0:v -map 1:a -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a copy -shortest -movflags +faststart definitief/${D/ES_/ESP_}_Ollie.mp4
O=$(ls ../../../../concurrenten/brandon-generaal-wv03-2026-12-25/ES/ES_${n}_*.mp4)
ffmpeg -v error -y -i $O -i definitief/${D/ES_/ESP_}_Ollie.mp4 -filter_complex "[0:v]scale=540:960[a];[1:v]scale=540:960[b];[a][b]hstack" -map 1:a -c:v libx264 -crf 24 -pix_fmt yuv420p -c:a copy vergelijking/${D/ES_/ESP_}_vergelijking.mp4
echo klaar $n $(ffprobe -v error -show_entries format=duration,size -of csv=p=0 definitief/${D/ES_/ESP_}_Ollie.mp4)
