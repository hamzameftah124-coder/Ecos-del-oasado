#!/bin/bash
# usage: one2.sh name "a-b,c-d" "HOOK"
set -e
cd "$(dirname "$0")/.."
n=$1; segs=$2; hook=$3
i=0; : > facts/$n.vlist; : > facts/$n.alist
for sg in ${segs//,/ }; do
  a=${sg%-*}; b=${sg#*-}; d=$(python3 -c "print(round($b-$a,3))")
  NOHUD=1 python3 render.py range v $a $b facts/$n.v$i.mp4 2>/dev/null
  ffmpeg -y -loglevel error -ss $a -t $d -i work/mix_full.wav -af "afade=t=in:d=0.04,afade=t=out:st=$(python3 -c "print($d-0.2)"):d=0.2" -ar 44100 -ac 1 facts/$n.a$i.wav
  echo "file '$n.v$i.mp4'" >> facts/$n.vlist; echo "file '$n.a$i.wav'" >> facts/$n.alist
  i=$((i+1))
done
ffmpeg -y -loglevel error -f concat -safe 0 -i facts/$n.vlist -c copy facts/$n.v.mp4
ffmpeg -y -loglevel error -f concat -safe 0 -i facts/$n.alist facts/$n.a.wav
cat > facts/$n.ass <<ASS
[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: H,Inter Black,76,&H0000D4FF,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,0,0,1,8,0,8,40,40,90,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 0,0:00:00.00,0:10:00.00,H,,0,0,0,,{\fad(0,0)\t(0,180,\fscx112\fscy112)\t(180,360,\fscx100\fscy100)}$hook
ASS
ffmpeg -y -loglevel error -i facts/$n.v.mp4 -i facts/$n.a.wav -vf "ass=facts/$n.ass" -map 0:v -map 1:a -c:v libx264 -crf 20 -preset veryfast -pix_fmt yuv420p -r 30 -c:a aac -b:a 192k -ar 44100 -ac 1 -shortest facts/$n.s.mp4
echo "file '$n.s.mp4'" > facts/$n.cat; echo "file 'card.mp4'" >> facts/$n.cat
ffmpeg -y -loglevel error -f concat -safe 0 -i facts/$n.cat -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k -movflags +faststart facts/$n.final.mp4
echo DONE $n
