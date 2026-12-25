#!/bin/bash
# Bouwt IL_2 opnieuw: bash bouw.sh <scratch-framemap>
# Officier: v4-over-him/out/off_clip2.mp4 (ongewijzigd); uitsnede A 71,52,1135 en B 142,127,1060; banden 218 204 244 152
set -e
D=$(dirname $(readlink -f $0)); cd $D/..
python3 IL_2_over-him/patch2.py
bash tools/build.sh IL_2_over-him 2 $1 ../../v4-over-him/out/off_clip2.mp4 71,52,1135 142,127,1060 218 204 244 152 747
