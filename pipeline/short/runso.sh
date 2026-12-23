#!/bin/bash
# uso: runsm.sh K
cd /home/claude/work/s$1 && export SHORTO=$1
python3 audio_so.py > audio.log 2>&1 && python3 subs_ss.py > subs.log 2>&1 || exit 1
N=$(python3 -c "import json;print(int(json.load(open('timeline_s4.json'))['total']*30)+1)")
python3 render_so.py chunk 0 $N v.mp4 sub_s4.ass > render.log 2>&1
ffmpeg -y -v error -i v.mp4 -i audio/mix_s4.m4a -map 0:v -map 1:a -c:v libx264 -preset veryfast -crf 25 -maxrate 3M -bufsize 6M -c:a copy -shortest final.mp4 && echo done > done.flag
