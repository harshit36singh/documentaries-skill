"""Two-pass loudness master: <plan dir>/doc_final.mp4 -> <plan dir>/final.mp4 (-14 LUFS, -1.5 dBTP)
  python finish.py path/to/plan.json
"""
import json, os, re, subprocess, sys
d = os.path.dirname(os.path.abspath(sys.argv[1])); src, dst = os.path.join(d, "doc_final.mp4"), os.path.join(d, "final.mp4")
f = "loudnorm=I=-14:TP=-1.5:LRA=11"
log = subprocess.run(["ffmpeg", "-hide_banner", "-i", src, "-af", f + ":print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
m = json.loads(re.findall(r"\{[^{}]+\}", log)[-1])
f2 = (f + f":measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
      f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,aresample=48000")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-c:v", "copy", "-af", f2, "-c:a", "aac", "-b:a", "192k", dst], check=True)
print("final:", dst)
