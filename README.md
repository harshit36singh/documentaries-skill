# documentaries-skill

A Claude Code skill that makes a researched, narrated, animated YouTube video on any topic that can be told as a story:
research → script → Gemini voice → render → loudness master → thumbnail → title, description, tags, hashtags, pinned comment.

## Setup
1. Copy the `story-video` folder to `~/.claude/skills/story-video` (Windows: `C:\Users\<you>\.claude\skills\story-video`).
2. `pip install pillow numpy` and install ffmpeg (on PATH).
3. Set `GEMINI_API_KEY` in your environment (Windows: `setx GEMINI_API_KEY "your_key"`, then reopen the terminal).

## Use
In Claude Code: `make a video on <topic>` or `find a trending topic and make a story video`.
Output lands in `videos/<slug>/`: `final.mp4`, `thumbnail.jpg`, `seo.md`, `plan.json`.

Manual run: `python story-video/scripts/run.py videos/<slug>/plan.json` (`--no-voice` to skip TTS).

Characters and backgrounds are original. Never commit your API key.
