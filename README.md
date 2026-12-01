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

## Example output
From *Did Feminism Kill Korea's Birth Rate?* (8 min), made with this pipeline:

![Frames from an example documentary](assets/preview.jpg)

Generated thumbnail:

<img src="assets/thumbnail.jpg" width="560" alt="Example thumbnail">

Shot types: title and chapter cards, character scenes (modern and sepia history), animated line and bar charts over photos, pop-in fact tags, source credit on every fact, burnt-in subtitles.

Characters and backgrounds are original. Never commit your API key.

---

# anime-shorts-prompts

A second skill in this repo. It writes copy-paste Google Flow (Veo 3) prompt packs for anime, pop-culture and story YouTube Shorts and image carousels: 8-second clip prompts with matching transitions, plus title, description, tags, pinned comment and a thumbnail prompt.

## Setup
Copy the `anime-shorts-prompts` folder to `~/.claude/skills/anime-shorts-prompts` (Windows: `C:\Users\<you>\.claude\skills\anime-shorts-prompts`). No API keys or installs needed; it only writes prompts.

## Use
In Claude: `make a Naruto facts short`, `One Piece vs Naruto similarities short`, or `darkest things Madara has done carousel`.

Includes five reusable style blocks (Vox paper collage, colored-pencil diary, soft cinematic anime, dark cinematic anime, gritty red comic carousel) and fixes for Flow's common blocks (real people, minors, anime IP, garbled on-screen text).
