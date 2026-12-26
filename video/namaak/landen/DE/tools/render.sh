#!/bin/bash
# render.sh <nr> [nr ...]  : bouwt ad.html opnieuw en rendert de volledige video naar DE/definitief en DE/vergelijking
set -e
L=/home/claude/ollie-ad-assets/video/namaak/landen;B=$L/_tools/build.sh;O=_officers-2026-12-25
for n in "$@"; do python3 $L/DE/tools/bouw_de.py $n
case $n in
3) $B DE DE_3_toxic-man 3 $O/officer_nr5.mp4 31,22,1000 93,200,880 218 204 244 152 60 856;;
5) $B DE DE_5_fridge-space 5 $O/officer_nr5.mp4 50,22,1000 80,190,900 218 204 244 152 60 747;;
1) $B DE DE_1_hope-ur-good 1 v2-traded-privacy/out/grim_clip.mp4 3,12,1080 97,176,900 218 204 244 152 50 747;;
2) $B DE DE_2_over-him 2 $O/officer_nr8.mp4 104,8,1000 180,175,900 218 204 244 152 150 747;;
4) $B DE DE_4_im-fine 4 v4-over-him/out/off_clip2.mp4 106,30,1100 150,125,980 218 204 244 152 0 856;;
6) $B DE DE_6_soon 6 $O/officer_nr4.mp4 3,30,1000 44,222,920 218 204 244 152 0 747;;
7) $B DE DE_7_fights-man 7 v2-traded-privacy/out/grim_clip.mp4 3,12,1080 97,176,900 218 204 244 152 50 856;;
4AT) $B DE AT_4_im-fine 4 v4-over-him/out/off_clip2.mp4 106,30,1100 150,125,980 218 204 244 152 0 856;;
4CH) $B DE CH_4_im-fine 4 v4-over-him/out/off_clip2.mp4 106,30,1100 150,125,980 218 204 244 152 0 856;;
8) $B DE DE_8_fights-woman 8 v4-over-him/out/off_clip2.mp4 106,30,1100 150,125,980 218 204 244 152 0 856;;
esac; done
