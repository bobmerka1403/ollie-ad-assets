#!/bin/bash
# prep.sh <nr> <scratch> : origineel uitpakken en leestegels maken
n=$1;S=$2;T=$(dirname $(readlink -f $0));O=$(ls $T/../../../../../concurrenten/brandon-generaal-wv03-2026-12-25/IT/IT_${n}_*.mp4)
mkdir -p $S/o$n/fr $S/t$n; ffmpeg -v error -y -i $O $S/o$n/fr/%04d.png; ls $S/o$n/fr|wc -l
t="python3 $T/tile.py"
$t $S/t$n/a.png 2 $S/o$n/fr 60,150,190,245,290 0 640
$t $S/t$n/st.png 2 $S/o$n/fr 313,341,345,349,353,357,361,365,368,372,376,380,384,388,392,396,401 422 452 1
$t $S/t$n/ch.png 2 $S/o$n/fr 315,322,330,336,343,348,353,358 216 405 4
$t $S/t$n/rp1.png 2.2 $S/o$n/fr 462,509 0 640
$t $S/t$n/rp2.png 2.2 $S/o$n/fr 556,603 0 640
