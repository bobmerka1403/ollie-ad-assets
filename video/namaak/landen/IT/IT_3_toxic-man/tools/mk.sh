#!/bin/bash
# herbouwt src/ad.html uit het sjabloon en rendert controleframes: mk.sh <frames>
cd /home/claude/ollie-ad-assets/video/namaak; cp v27-im-fine/src/ad.html landen/IT/IT_3_toxic-man/src/ad.html && python3 landen/IT/IT_3_toxic-man/tools/patch3.py landen/IT/IT_3_toxic-man/src/ad.html v17-marry-him/src/ad.html ${HOOK:-20.62} && node render.js landen/IT/IT_3_toxic-man/src/ad.html /tmp/claude-0/-home-claude-ollie-ad-assets/fcb8f075-15df-585d-b7b6-329b00f9a57c/scratchpad/a3/c $1
