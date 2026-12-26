#!/bin/bash
# render.sh <nr> [nr ...] : volledige bouw van een Ierse video, daarna de logo's op het eindscherm
L=/home/claude/ollie-ad-assets/video/namaak/landen;B=$L/_tools/build.sh;O=_officers-2026-12-25;G=v2-traded-privacy/out/grim_clip.mp4;V=v4-over-him/out;Y="218 188 244 151"
for n in "$@"; do case $n in
3) d=IE_3_toxic-man; bash $B IE $d 3 $G 243,10,1180 338,180,900 $Y 300 856;;
5) d=IE_5_fridge-space; bash $B IE $d 5 $O/officer_nr5.mp4 20,20,1150 91,173,900 $Y 60 747;;
1) d=IE_1_hope-ur-good; bash $B IE $d 1 $V/off_clip.mp4 180,20,1090 272,122,900 $Y 0 747;;
2) d=IE_2_over-him; bash $B IE $d 2 $V/off_clip2.mp4 142,20,1090 180,122,900 $Y 0 747;;
4) d=IE_4_im-fine; bash $B IE $d 4 $O/officer_nr4.mp4 0,20,1180 40,178,900 $Y 0 856;;
6) d=IE_6_soon; bash $B IE $d 6 $O/officer_nr6.mp4 40,20,1180 138,173,900 $Y 50 747;;
7) d=IE_7_fights-man; bash $B IE $d 7 $O/officer_nr5.mp4 20,20,1150 91,173,900 $Y 60 856;;
8) d=IE_8_fights-woman; bash $B IE $d 8 $O/officer_nr8.mp4 0,20,1180 118,173,900 $Y 50 856;;
esac
python3 $L/_tools/zet_logos.py $L/IE/definitief/${d}_Ollie.mp4 /tmp/lg/$d.mp4 $L/_tools/logos/WhatsApp.png $L/_tools/logos/Instagram.png && mv /tmp/lg/$d.mp4 $L/IE/definitief/${d}_Ollie.mp4
done
