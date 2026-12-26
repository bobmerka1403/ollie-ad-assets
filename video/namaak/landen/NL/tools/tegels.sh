#!/bin/bash
# tegels.sh <map> <frames,komma> <uit.jpg> : controleframes naast elkaar
N=/home/claude/ollie-ad-assets/video/namaak; t=/tmp/nlt/$(basename $1); rm -rf /tmp/nlt/$(basename $1); mkdir -p $t
node $N/render.js $N/landen/NL/$1/src/ad.html $t $2
montage $t/*.jpg -resize 432x -tile 5x -geometry +6+6 -background '#777' -quality 88 $3
