#!/bin/bash
# render.sh <nr> : bouwt video <nr> volledig (html eerst maken met bouw_th.py). Officier-uitsnedes gemeten op Brandons TH-versies (off.py).
set -e
B=$(dirname $(readlink -f $0))/../../_tools/build.sh; V=v4-over-him/out; O=_officers-2026-12-25; G=v2-traded-privacy/out/grim_clip.mp4
case $1 in
1) $B TH TH_1_hope-ur-good 1 $G 58,85,935 92,171,860 218 203 244 151 40 747;;
2) $B TH TH_2_over-him 2 $V/off_clip2.mp4 137,20,1135 205,113,990 218 203 244 151 0 747;;
3) $B TH TH_3_toxic-man 3 $O/officer_nr6.mp4 10,43,1040 39,163,900 218 203 244 151 0 856;;
4) $B TH TH_4_im-fine 4 $O/officer_nr5.mp4 75,105,860 88,189,770 218 203 244 151 0 856;;
5) $B TH TH_5_fridge-space 5 $V/off_clip.mp4 127,6,1138 211,142,1012 218 203 244 151 0 747;;
6) $B TH TH_6_soon 6 $O/officer_nr5.mp4 0,67,1000 25,167,900 218 203 244 151 0 747;;
7) $B TH TH_7_fights-man 7 $G 58,85,935 92,171,860 218 203 244 151 40 856;;
8) $B TH TH_8_fights-woman 8 $O/officer_nr4.mp4 75,95,1100 104,213,980 218 203 244 151 110 856;;
esac
