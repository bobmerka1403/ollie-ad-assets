#!/bin/bash
# bouw.sh <sjabloonmap> <inhoud.py> <doelmap> [OFF]  : kopieert het sjabloon en vervangt alleen de inhoud (vanuit video/namaak)
set -e; T=$1; C=$2; D=$3
mkdir -p $D/src $D/out; cp -rn $T/src/fonts $D/src/ 2>/dev/null || true
python3 $(dirname $0)/_gereedschap/bouw.py $T/src/ad.html $C $D/src/ad.html
