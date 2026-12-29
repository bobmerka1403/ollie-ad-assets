#!/bin/bash
export NODE_PATH=$(npm root -g); cd $1; O=/mnt/user-data/outputs/r/$3.mp4; U=/home/claude/uit/$4/Videos; mkdir -p $U; T=/tmp/m_$5; mkdir -p $T
n=$(ffprobe -v error -select_streams v -show_entries stream=nb_frames -of csv=p=0 $O|tr -d ,); h=$((n/2))
node render.js $2 $T 0 $((h-1)) & node render.js $2 $T $h $((n-1)) & wait
ffmpeg -y -v error -stream_loop 1 -i $6 -framerate 30 -i $T/%04d.png -i $O -filter_complex "[0:v]fps=30,scale=1080:1920,setsar=1[b];[b][1:v]overlay=shortest=1[v]" -map "[v]" -map 2:a -c:a copy -c:v libx264 -crf 19 -pix_fmt yuv420p -movflags +faststart $U/$5.mp4 && find $T -name "*.png" -delete; echo "$5 $(ffprobe -v error -show_entries stream=duration -of csv=p=0 $U/$5.mp4|tr '\n' ' ') van $n frames" >> /home/claude/uit/log.txt
