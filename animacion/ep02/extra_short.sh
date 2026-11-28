#!/bin/bash
# usage: extra_short.sh START END OUT.mp4
set -e
cd "$(dirname "$0")"
A=$1; B=$2; OUT=$3; T=xs_$$; mkdir -p $T
D=$(python3 -c "print($B-$A)")
python3 render.py range v $A $B $T/v.mp4 2>/dev/null
ffmpeg -y -loglevel error -ss $A -t $D -i work/mix_full.wav -af "afade=t=in:d=0.05,afade=t=out:st=$(python3 -c "print($D-0.15)"):d=0.15" -ar 44100 -ac 1 $T/a.wav
ffmpeg -y -loglevel error -i $T/v.mp4 -i $T/a.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest $T/s0.mp4
python3 endcard.py $T/card.mp4 2>/dev/null
ffmpeg -y -loglevel error -i $T/card.mp4 -f lavfi -t 2.4 -i anullsrc=r=44100:cl=mono -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest $T/s9.mp4
printf "file 's0.mp4'\nfile 's9.mp4'\n" > $T/list.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i $T/list.txt -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k $T/joined.mp4
ffmpeg -y -loglevel error -i $T/joined.mp4 -filter_complex "[0:v]setpts=PTS/1.12[v];[0:a]atempo=1.12[a]" -map "[v]" -map "[a]" -r 30 -c:v libx264 -preset veryfast -crf 21 -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -movflags +faststart $OUT
rm -rf $T
echo "done $OUT"
