#!/bin/bash
# maak.sh <map met render.js> <versie> <K-nummer origineel> <Taal> <naam>  : tekent alle frames, zet originele audio eronder
export NODE_PATH=$(npm root -g); cd $1; O=/mnt/user-data/outputs/r/$3.mp4; U=/home/claude/uit/$4/Videos; mkdir -p $U; T=/tmp/m_$5; mkdir -p $T
n=$(ffprobe -v error -select_streams v -show_entries stream=nb_frames -of csv=p=0 $O|tr -d ,); h=$((n/2))
node render.js $2 $T 0 $((h-1)) & node render.js $2 $T $h $((n-1)) & wait
A="-map 1:a? -c:a copy"; [ -n "$6" ] && A="-map 1:a -c:a aac -b:a 160k" && O="$6"
ffmpeg -y -v error -framerate 30 -i $T/%04d.jpg -i "$O" -map 0:v $A -c:v libx264 -crf 19 -pix_fmt yuv420p -movflags +faststart $U/$5.mp4 && find $T -name "*.jpg" -delete; echo "$5 $(ffprobe -v error -show_entries stream=duration -of csv=p=0 $U/$5.mp4|tr '\n' ' ') van $n frames" >> /home/claude/uit/log.txt
