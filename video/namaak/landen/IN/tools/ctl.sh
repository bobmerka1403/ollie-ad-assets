#!/bin/bash
# ctl.sh <nr> <frames> <uit.png> [schaal] : controleframes naast Brandon
D=$(ls -d /home/claude/ollie-ad-assets/video/namaak/landen/IN/IN_$1_*);T=/tmp/gen/IN/t$1;mkdir -p $T
node /home/claude/ollie-ad-assets/video/namaak/render.js $D/src/ad.html $T $2 >/dev/null
python3 /home/claude/ollie-ad-assets/video/namaak/landen/_tools/cmp.py $T /tmp/gen/IN/o$1/fr $2 $3 ${4:-.8}
