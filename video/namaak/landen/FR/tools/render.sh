#!/bin/bash
# render.sh <nr> : volledige bouw via _tools/build.sh. Officier-uitsnedes afgesteld op Brandon FR (frame 60 en 290).
B=/home/claude/ollie-ad-assets/video/namaak/landen/_tools/build.sh;O=_officers-2026-12-25;Y="218 203 244 151"
case $1 in
1) $B FR FR_1_hope-ur-good 1 $O/officer_nr5.mp4 35,15,1020 70,150,900 $Y 0 747;;
2) $B FR FR_2_over-him 2 $O/officer_nr4.mp4 0,0,1180 78,185,900 $Y 0 747;;
3) $B FR FR_3_toxic-man 3 v2-traded-privacy/out/grim_clip.mp4 262,8,1160 318,189,900 $Y 300 856;;
4) $B FR FR_4_im-fine 4 v4-over-him/out/off_clip2.mp4 125,5,1130 175,115,930 $Y 0 856;;
5) $B FR FR_5_fridge-space 5 $O/officer_nr5.mp4 12,15,1020 62,150,900 $Y 0 747;;
6) $B FR FR_6_soon 6 $O/officer_nr6.mp4 0,5,1130 22,142,930 $Y 0 747;;
7) $B FR FR_7_fights-man 7 v2-traded-privacy/out/grim_clip.mp4 262,8,1160 318,189,900 $Y 300 856;;
8) $B FR FR_8_fights-woman 8 $O/officer_nr8.mp4 0,12,1180 97,158,900 $Y 0 856;;
esac
