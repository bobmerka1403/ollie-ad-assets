#!/bin/bash
# strook.sh <nr> <map> <uit.png> : 12 momenten uit het eindbestand
F=/home/claude/ollie-ad-assets/video/namaak/landen/FR/definitief/$2_Ollie.mp4
if [ $1 = 3 -o $1 = 4 -o $1 = 7 -o $1 = 8 ]; then S="60 150 250 290 330 401 462 509 556 603 672 725 760 830";else S="60 150 250 290 330 376 401 462 509 556 603 640 670 720";fi
E=;for f in $S;do E="$E+eq(n\,$f)";done
ffmpeg -v error -y -i $F -vf "select='${E:1}',scale=288:-1,tile=7x2" -vsync 0 -frames:v 1 $3
