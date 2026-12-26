#!/bin/bash
# Rendert alle 8 PT-video's met officier en geluid, en zet daarna de echte logo's op het eindscherm.
cd /home/claude/ollie-ad-assets/video/namaak/landen
O=_officers-2026-12-25; G=v2-traded-privacy/out/grim_clip.mp4; B=_tools/build.sh
r(){ bash $B PT "$@"; }
if [ -z "$1" ] || [ "$1" = a ]; then
r PT_1_hope-ur-good 1 $O/officer_nr5.mp4 73,81,916 124,209,790 218 189 244 152 0 747
r PT_3_toxic-man 3 $G 0,73,1000 11,195,878 218 203 244 151 0 856
r PT_5_fridge-space 5 $O/officer_nr5.mp4 4,14,993 101,235,760 218 203 245 150 0 747
r PT_7_fights-man 7 $G 26,80,1000 67,176,940 218 203 244 151 40 856
else
r PT_2_over-him 2 v4-over-him/out/off_clip2.mp4 194,62,1000 191,155,950 218 189 244 152 0 747
r PT_4_im-fine 4 $O/officer_nr4.mp4 35,134,940 87,264,818 218 203 244 152 0 856
r PT_6_soon 6 $O/officer_nr6.mp4 107,108,857 131,206,766 218 195 245 150 0 747
r PT_8_fights-woman 8 $O/officer_nr8.mp4 106,105,828 134,182,791 218 203 245 150 0 856
fi
