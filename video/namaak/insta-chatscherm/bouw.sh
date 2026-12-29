#!/bin/bash
# bouw.sh <versie> <origineel.mp4> <uit.mp4> : frames tekenen, geluid van het origineel eronder, vergelijking ernaast
v=$1;o="$2";u=$3;n=$(ffprobe -v error -select_streams v -show_entries stream=nb_frames -of csv=p=0 "$o"|tr -d ,);n=${n:-1275}
node render.js $v /tmp/f_$v 0 $((n-1)) && ffmpeg -y -v error -framerate 30 -i /tmp/f_$v/%04d.jpg -i "$o" -map 0:v -map 1:a -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -c:a copy -movflags +faststart -shortest "$u"
ffmpeg -y -v error -i "$o" -i "$u" -filter_complex "[0:v]scale=540:960[a];[1:v]scale=540:960[b];[a][b]hstack" -map 1:a -c:v libx264 -crf 22 -pix_fmt yuv420p -c:a copy "${u%.mp4}_vergelijking.mp4"; ls -la "$u"
