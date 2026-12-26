#!/bin/bash
# t.sh <nr> : bouwen, controleframes renderen en naast het origineel leggen (/tmp/gen/TH/t/c<nr>*.png)
set -e
cd $(dirname $(readlink -f $0));N=../../..;python3 bouw_th.py $1;H=$(ls -d ../TH_$1_*)/src/ad.html;T=../../_tools;G=/tmp/gen/TH
F=60,140,160,176,190,210,250,315,330,347,351,359,366,382,390,401,410,462,509,556,603,640,701,740
case $1 in 3|4|7|8) F=$F,621,641,652,659,680,690,720,840;; esac
node $N/render.js $H $G/t$1 $F
python3 $T/cmp.py $G/t$1 $G/o$1/fr 60,140,160,176,190,210,250,410 $G/t/c$1a.png .9
python3 $T/cmpc.py $G/t$1 $G/o$1/fr 315,330,347,351,359,366,382,390,401 $G/t/c$1b.png 216 487 .8
python3 $T/cmp.py $G/t$1 $G/o$1/fr 462,509,556,603 $G/t/c$1c.png 1.5
case $1 in 3|4|7|8) python3 $T/cmp.py $G/t$1 $G/o$1/fr 621,641,680,720,840 $G/t/c$1d.png 1.2;; *) python3 $T/cmp.py $G/t$1 $G/o$1/fr 640,701,740 $G/t/c$1d.png 1;; esac
