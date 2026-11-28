import json, base64, urllib.request, numpy as np, soundfile as sf, concurrent.futures as cf, time, os, sys
VOICE = "9287676d-f0cc-423f-ac03-3b3c7242f091"  # Adrian - Explorer
SR = 44100
paras = [p.strip() for p in open("ep3/script_long.txt").read().split("\n\n") if p.strip()]
os.makedirs("ep3/tts_long", exist_ok=True)
def tts(i):
    fn = f"ep3/tts_long/p{i:03d}.json"
    if os.path.exists(fn): return i, "cached"
    body = json.dumps({"model_id": "sonic-3", "transcript": paras[i], "voice": {"mode": "id", "id": VOICE}, "language": "en",
                       "output_format": {"container": "raw", "encoding": "pcm_f32le", "sample_rate": SR}, "add_timestamps": True}).encode()
    for attempt in range(4):
        try:
            req = urllib.request.Request("https://api.cartesia.ai/tts/sse", data=body, method="POST",
                headers={"Cartesia-Version": "2025-04-16", "Authorization": "Bearer dummy", "Content-Type": "application/json"})
            pcm = b""; words = []
            with urllib.request.urlopen(req, timeout=180) as r:
                for raw in r:
                    line = raw.decode().strip()
                    if not line.startswith("data:"): continue
                    ev = json.loads(line[5:])
                    if ev.get("type") == "chunk" and ev.get("data"): pcm += base64.b64decode(ev["data"])
                    elif ev.get("type") == "timestamps":
                        wt = ev["word_timestamps"]; words += [[w, s, e] for w, s, e in zip(wt["words"], wt["start"], wt["end"])]
                    elif ev.get("type") == "error": raise RuntimeError(str(ev))
            a = np.frombuffer(pcm, dtype=np.float32)
            sf.write(f"ep3/tts_long/p{i:03d}.wav", a, SR)
            json.dump(words, open(fn, "w"))
            return i, "ok"
        except Exception as e:
            time.sleep(2 + attempt * 3); err = e
    return i, f"FAIL {err}"
with cf.ThreadPoolExecutor(3) as ex:
    for i, st in ex.map(tts, range(len(paras))):
        if st != "ok": print(i, st, flush=True)
print("done", len(paras))
