#!/bin/bash
# render.sh <nr> : volledige bouw van een SG-video (build.sh = landen/_tools)
B=/home/claude/ollie-ad-assets/video/namaak/landen/_tools/build.sh;O=_officers-2026-12-25
case $1 in
3) $B SG SG_3_toxic-man 3 v2-traded-privacy/out/grim_clip.mp4 205,10,1180 320,180,900 218 188 244 151 300 856;;
1) $B SG SG_1_hope-ur-good 1 v4-over-him/out/off_clip.mp4 142,20,1090 248,122,900 218 188 244 151 0 747;;
2) $B SG SG_2_over-him 2 $O/officer_nr6.mp4 0,20,1180 118,173,900 218 188 244 151 50 747;;
7) $B SG SG_7_fights-man 7 $O/officer_nr5.mp4 0,20,1150 91,173,900 218 188 244 151 60 856;;
8) $B SG SG_8_fights-woman 8 $O/officer_nr8.mp4 0,20,1180 118,173,900 218 188 244 151 50 856;;
esac
