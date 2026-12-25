#!/bin/bash
# kopieert het sjabloon opnieuw en past beide patches toe
d=$(dirname $(readlink -f $0)); cp $d/../../../v26-soon/src/ad.html $d/src/ad.html && python3 $d/patch6.py $d/src/ad.html && python3 $d/patch6b.py $d/src/ad.html
