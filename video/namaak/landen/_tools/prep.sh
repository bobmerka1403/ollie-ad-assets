#!/bin/bash
# prep.sh <MK> <nr> : pakt het origineel uit in /tmp/gen/<MK>/o<nr>/fr/%04d.png (360x640, frame f = bestand f+1) en hd/ (720x1280, zelfde nummering, om tekst te lezen)
set -e
S=/tmp/gen/$1/o$2; mkdir -p $S/fr $S/hd; O=$(ls /home/claude/gen3/sd/$1/$1_$2_*.mp4)
ffmpeg -v error -y -i $O $S/fr/%04d.png; ffmpeg -v error -y -i /home/claude/gen3/hd/$1$2.mp4 -q:v 2 $S/hd/%04d.jpg; ls $S/fr | wc -l
