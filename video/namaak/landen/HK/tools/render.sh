#!/bin/bash
# render.sh <nr> : bouwt video <nr> volledig (html moet al gemaakt zijn met bouw_hk.py). Officier-uitsnedes gemeten op Brandons HK-versies.
set -e
B=$(dirname $(readlink -f $0))/../../_tools/build.sh; V=v4-over-him/out; O=_officers-2026-12-25; G=v2-traded-privacy/out/grim_clip.mp4; Y="218 203 244 151"
case $1 in
1) $B HK HK_1_hope-ur-good 1 $V/off_clip.mp4 99,6,1138 149,120,1012 $Y 0 747;;
2) $B HK HK_2_over-him 2 $V/off_clip2.mp4 84,40,1135 170,150,990 $Y 0 747;;
3) $B HK HK_3_toxic-man 3 $G 75,85,935 90,171,860 $Y 40 856;;
4) $B HK HK_4_im-fine 4 $O/officer_nr4.mp4 75,95,1100 104,213,980 $Y 110 856;;
5) $B HK HK_5_fridge-space 5 $O/officer_nr5.mp4 19,93,947 51,190,838 $Y 0 747;;
6) $B HK HK_6_soon 6 $O/officer_nr6.mp4 0,28,1040 52,163,900 $Y 0 747;;
7) $B HK HK_7_fights-man 7 $G 84,85,935 90,171,860 $Y 40 856;;
8) $B HK HK_8_fights-woman 8 $O/officer_nr5.mp4 0,67,1000 25,167,900 $Y 0 856;;
esac
