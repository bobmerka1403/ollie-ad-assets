#!/bin/bash
# render.sh <nr> : volledige bouw van een IN-video (build.sh = landen/_tools). Officier afgesteld op Brandon IN (frame 60 en 290).
B=/home/claude/ollie-ad-assets/video/namaak/landen/_tools/build.sh;O=_officers-2026-12-25;G=v2-traded-privacy/out/grim_clip.mp4;V=v4-over-him/out;Y="218 188 244 151"
case $1 in
3) $B IN IN_3_toxic-man 3 $G 243,10,1180 338,180,900 $Y 300 856;;
5) $B IN IN_5_fridge-space 5 $O/officer_nr5.mp4 20,20,1150 91,173,900 $Y 60 747;;
1) $B IN IN_1_hope-ur-good 1 $V/off_clip.mp4 180,20,1090 272,122,900 $Y 0 747;;
2) $B IN IN_2_over-him 2 $V/off_clip2.mp4 142,20,1090 180,122,900 $Y 0 747;;
4) $B IN IN_4_im-fine 4 $O/officer_nr4.mp4 0,20,1180 40,178,900 $Y 0 856;;
6) $B IN IN_6_soon 6 $O/officer_nr6.mp4 40,20,1180 138,173,900 $Y 50 747;;
7) $B IN IN_7_fights-man 7 $O/officer_nr5.mp4 20,20,1150 91,173,900 $Y 60 856;;
8) $B IN IN_8_fights-woman 8 $G 243,10,1180 338,180,900 $Y 300 856;;
esac
