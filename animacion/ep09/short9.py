# usage: short9.py name a b "HOOK LINE 1|HOOK LINE 2"
import sys, os, json, subprocess
name, a, b, hook = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
D = os.path.dirname(os.path.abspath(__file__)); O = f"{D}/shorts"; os.makedirs(O, exist_ok=True)
a = round(a * 30) / 30; b = round(b * 30) / 30; d = b - a
env = dict(os.environ, NOSUB="1")
subprocess.run(["python3", f"{D}/r9f.py", "vid", str(a), str(b), f"{O}/{name}_raw.mp4"], env=env, stderr=subprocess.DEVNULL, check=True)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(a), "-t", str(d), "-i", f"{D}/mix.wav", "-af", f"afade=t=in:d=0.05,afade=t=out:st={d - 0.3}:d=0.3", "-ac", "1", "-ar", "44100", f"{O}/{name}.wav"], check=True)
W = [w for w in json.load(open(f"{D}/align.json"))["words"] if a <= w["s"] < b]
def ts(x):
    x = max(0, x); return f"{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}"
ev = []
cur = []
for w in W:
    cur.append(w)
    if len(cur) >= 3 or w["w"][-1] in ",.?!":
        ev.append(cur); cur = []
if cur: ev.append(cur)
lines = []
for i, ch in enumerate(ev):
    s0 = ch[0]["s"] - a; e0 = (ev[i + 1][0]["s"] - a) if i + 1 < len(ev) else ch[-1]["e"] - a + 0.3
    txt = " ".join(w["w"] for w in ch).upper()
    lines.append(f"Dialogue: 0,{ts(s0)},{ts(e0)},S,,0,0,0,,{{\\t(0,120,\\fscx108\\fscy108)\\t(120,240,\\fscx100\\fscy100)}}{txt}")
h1, h2 = (hook.split("|") + [""])[:2]
ass = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: H,Montserrat Black,88,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,0,0,1,9,0,8,40,40,200,1
Style: H2,Montserrat Black,96,&H002424E0,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,0,0,1,9,0,8,40,40,310,1
Style: S,Montserrat Black,74,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,0,0,1,8,0,2,60,60,330,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 0,0:00:00.00,0:10:00.00,H,,0,0,0,,{h1}
Dialogue: 0,0:00:00.00,0:10:00.00,H2,,0,0,0,,{h2}
""" + "\n".join(lines) + "\n"
open(f"{O}/{name}.ass", "w").write(ass)
vf = ("[0:v]split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:3,eq=brightness=-0.25[bg];"
      "[b]scale=1400:788,crop=1080:788[fg];[bg][fg]overlay=0:560,ass=" + f"{O}/{name}.ass[v]")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{O}/{name}_raw.mp4", "-i", f"{O}/{name}.wav", "-filter_complex", vf, "-map", "[v]", "-map", "1:a",
                "-c:v", "libx264", "-crf", "20", "-preset", "medium", "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-ac", "1", "-shortest", f"{O}/{name}_s.mp4"], check=True)
open(f"{O}/{name}.cat", "w").write(f"file '{name}_s.mp4'\nfile '{D}/../ep8b/facts/card.mp4'\n")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{O}/{name}.cat", "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
                f"/home/user/Ecos-del-oasado/videos/ep09/{name}.mp4"], check=True)
print("DONE", name)
