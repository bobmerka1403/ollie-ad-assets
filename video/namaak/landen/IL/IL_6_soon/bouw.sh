#!/bin/bash
# Bouwt IL_6 opnieuw: bash bouw.sh <scratch-framemap>
cd $(dirname $(readlink -f $0))/.. && python3 IL_6_soon/patch6.py && bash tools/build.sh IL_6_soon 6 $1 ../../_officers-2026-12-25/officer_nr6.mp4 15,0,1000 91,163,880 218 203 244 151 747
