#!/bin/bash
# Bouwt IL_1 opnieuw: bash bouw.sh <scratch-framemap>
# Officier: v4-over-him/out/off_clip.mp4, alleen opnieuw getimed (retime.py, zie daar); uitsnede A 204,20,980 en B 186,73,958; banden 218 204 244 152
set -e
D=$(dirname $(readlink -f $0)); cd $D/..
python3 IL_1_hope-ur-good/patch1.py
mkdir -p $(dirname $1); C=$(dirname $1)/off_clip_il1.mp4
python3 IL_1_hope-ur-good/retime.py ../../v4-over-him/out/off_clip.mp4 $C
bash tools/build.sh IL_1_hope-ur-good 1 $1 $C 215,23,1040 106,76,1150 218 204 244 152 747
