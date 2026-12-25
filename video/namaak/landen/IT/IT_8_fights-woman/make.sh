#!/bin/bash
# make.sh [hook-fontsize] : verse kopie van het sjabloon + patch8.py -> src/ad.html
d=$(dirname $(readlink -f $0)); cp $d/../../../v28-fights-woman/src/ad.html $d/src/ad.html && python3 $d/patch8.py $d/src/ad.html $1
