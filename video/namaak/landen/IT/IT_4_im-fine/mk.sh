#!/bin/bash
# mk.sh: verse kopie van het sjabloon + patch4.py
d=$(dirname $(readlink -f $0)); cp $d/../../../v27-im-fine/src/ad.html $d/src/ad.html && python3 $d/patch4.py $d/src/ad.html
