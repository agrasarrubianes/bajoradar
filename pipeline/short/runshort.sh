#!/bin/bash
# uso: runshort.sh dir shortx
cd /home/claude/work/$1 && export SHORTX=$2
python3 audio_ss.py > audio.log 2>&1 && python3 subs_ss.py > subs.log 2>&1 || exit 1
N=$(python3 -c "import json;print(int(json.load(open('timeline_s4.json'))['total']*30)+1)")
python3 render_ss.py chunk 0 $N v.mp4 sub_s4.ass > render.log 2>&1
ffmpeg -y -v error -i v.mp4 -i audio/mix_s4.m4a -map 0:v -map 1:a -c:v copy -c:a copy -shortest final.mp4 && echo done > done.flag
