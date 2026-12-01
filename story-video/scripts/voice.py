"""Narrate every line of plan.json with Gemini TTS -> <plan dir>/voices/vo_XX.wav

  python voice.py path/to/plan.json            # all missing lines
  python voice.py path/to/plan.json 5 12       # redo only lines 5 and 12
Needs GEMINI_API_KEY in the environment. Optional: TTS_VOICE (default Charon), TTS_MODEL.
"""
import json, os, sys, time, wave
import tts_core as T

def main():
    if not T.KEY:
        sys.exit("Set GEMINI_API_KEY first.")
    plan = sys.argv[1]
    lines = json.load(open(plan, encoding="utf-8"))["lines"]
    out = os.path.join(os.path.dirname(os.path.abspath(plan)), "voices"); os.makedirs(out, exist_ok=True)
    only = {int(x) for x in sys.argv[2:]}
    for i, text in enumerate(lines, 1):
        p = os.path.join(out, f"vo_{i:02d}.wav")
        if (only and i not in only) or (os.path.exists(p) and not only):
            continue
        pcm = T.clean(T.tts(text))
        with wave.open(p, "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(T.SR); w.writeframes(pcm)
        print(f"ok {i:02d}/{len(lines)} {len(pcm) / 2 / T.SR:5.1f}s {text[:50]}", flush=True)
        time.sleep(1.5)
    print("voices done", flush=True)

if __name__ == "__main__":
    main()
