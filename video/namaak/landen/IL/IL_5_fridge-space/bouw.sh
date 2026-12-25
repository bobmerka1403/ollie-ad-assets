#!/bin/bash
# Bouwt IL_5 opnieuw: bash bouw.sh <scratch-framemap>
cd $(dirname $(readlink -f $0))/.. && python3 tools/patch5.py && bash tools/build.sh IL_5_fridge-space 5 $1 ../../_officers-2026-12-25/officer_nr5.mp4 111,66,800 229,227,600 218 203 244 151 747
