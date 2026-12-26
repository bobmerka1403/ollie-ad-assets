#!/bin/bash
# render.sh <nr> : bouwt video <nr> volledig (html moet al gemaakt zijn met bouw_jp.py). Officier-uitsnedes gemeten op Brandons JP-versies.
set -e
B=$(dirname $(readlink -f $0))/../../_tools/build.sh; V=v4-over-him/out; O=_officers-2026-12-25; G=v2-traded-privacy/out/grim_clip.mp4
case $1 in
1) $B JP JP_1_hope-ur-good 1 $O/officer_nr5.mp4 28,72,925 88,196,751 218 203 244 151 0 747;;
2) $B JP JP_2_over-him 2 $O/officer_nr6.mp4 26,60,1085 48,169,986 218 203 244 151 40 747;;
3) $B JP JP_3_toxic-man 3 $G 28,64,988 36,148,936 218 203 244 151 40 856;;
4) $B JP JP_4_im-fine 4 $O/officer_nr4.mp4 75,95,1100 104,213,980 218 203 244 151 110 856;;
5) $B JP JP_5_fridge-space 5 $O/officer_nr5.mp4 19,58,1033 53,160,925 218 203 244 151 40 747;;
6) $B JP JP_6_soon 6 $V/off_clip.mp4 82,0,1198 165,119,1052 218 203 244 151 0 747;;
7) $B JP JP_7_fights-man 7 $G 28,64,988 36,148,936 218 203 244 151 40 856;;
8) $B JP JP_8_fights-woman 8 $O/officer_nr8.mp4 33,64,1013 56,174,902 218 203 244 151 0 856;;
esac
