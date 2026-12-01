"""Whole pipeline for one video: voices -> render -> master -> thumbnail
  python run.py path/to/plan.json            # --no-voice to render with estimated timing
"""
import os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); plan = os.path.abspath(sys.argv[1])
py = sys.executable
def run(*a, **env):
    print(">>", " ".join(a[1:]), flush=True)
    subprocess.run([py, *a], cwd=HERE, check=True, env={**os.environ, **env})
if "--no-voice" not in sys.argv:
    run(os.path.join(HERE, "voice.py"), plan)
run(os.path.join(HERE, "doc_video.py"), PLAN=plan)
run(os.path.join(HERE, "finish.py"), plan)
run(os.path.join(HERE, "thumb.py"), plan)
print("\nDONE ->", os.path.dirname(plan))
