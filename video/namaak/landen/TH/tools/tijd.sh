#!/bin/bash
# tijd.sh <nr> : momenten waarop op de pagina's iets verschijnt, naast het origineel (y 80-480)
cd $(dirname $(readlink -f $0));H=$(ls -d ../TH_$1_*)/src/ad.html;F=420,424,433,436,444,450,467,472,478,485,491,497,514,517,524,530,535,543,549,564,568,573,578,583,592
node ../../../render.js $H /tmp/gen/TH/t$1 $F;python3 ../../_tools/cmpc.py /tmp/gen/TH/t$1 /tmp/gen/TH/o$1/fr $F /tmp/gen/TH/t/d$1.png 80 470 .5
