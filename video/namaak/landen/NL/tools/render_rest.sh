#!/bin/bash
# render_rest.sh <4|1|8> : volledige bouw van NL 4, 1 en 8 met Brandons eigen NL-audio
B=/home/claude/ollie-ad-assets/video/namaak/landen/_tools/build.sh;O=_officers-2026-12-25
case $1 in
4) $B NL NL_4_im-fine 4 $O/officer_nr5.mp4 0,20,1150 91,173,900 218 203 244 151 60 856;;
1) $B NL NL_1_hope-ur-good 1 v4-over-him/out/off_clip.mp4 142,20,1090 248,122,900 218 203 244 151 0 747;;
8) $B NL NL_8_fights-woman 8 $O/officer_nr8.mp4 0,20,1180 118,173,900 218 203 244 151 50 856;;
esac
