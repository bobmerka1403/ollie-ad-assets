#!/bin/bash
# t.sh <nr> <map> frames : controleframes
N=/home/claude/ollie-ad-assets/video/namaak; rm -rf /tmp/gen/FR/t$1; node $N/render.js $N/landen/FR/$2/src/ad.html /tmp/gen/FR/t$1 $3 >/dev/null
