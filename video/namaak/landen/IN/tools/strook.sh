#!/bin/bash
# strook.sh <nr> <uit.png> : 14 momenten uit de vergelijkingsvideo (links Brandon, rechts Ollie)
F=$(ls /home/claude/ollie-ad-assets/video/namaak/landen/IN/vergelijking/IN_$1_*)
case $1 in 3|4|7|8) S="60 150 250 290 330 401 462 509 556 603 672 725 760 830";; *) S="60 150 250 290 330 376 401 462 509 556 603 640 670 720";; esac
E=;for f in $S;do E="$E+eq(n\,$f)";done
ffmpeg -v error -y -i $F -vf "select='${E:1}',scale=460:-1,tile=7x2" -vsync 0 -frames:v 1 $2
