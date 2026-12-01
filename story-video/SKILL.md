---
name: story-video
description: Make a complete researched, narrated, animated YouTube video on any topic that can be storified (documentary, true story, explainer) - research, script, Gemini voice, render, thumbnail, title, description, SEO, hashtags, pinned comment. Use when asked to "make a video on X" or "find a topic and make a video".
---

# Story video pipeline

Scripts live in `scripts/` next to this file. Everything runs on this PC.
Needs: Python 3.10+, `pip install pillow numpy`, `ffmpeg` on PATH, `GEMINI_API_KEY` set in the environment.
If something is missing, tell the user exactly what to install, then stop.

## 1. Topic
If the user gave a topic, use it. If not, use WebSearch to find 3 trending, debatable topics that can be told as a story (a surprising number, a villain/twist, two sides), propose them in one short list, and go with the user's pick (or the first if they said "you choose").

## 2. Research
- At least 8 WebSearch/WebFetch lookups. Prefer primary sources (government stats, papers, major outlets).
- Every number in the script must come from a source you actually read. No invented figures.
- Cover both sides of anything contested. Keep it factual, never insulting to any group.

## 3. Write `videos/<slug>/plan.json`
Create the folder in the current working directory. Schema (the // comments are notes, not part of the file):

```json
{
  "title_line1": "DID FEMINISM KILL",            // opening title card, each line <= 22 chars
  "title_line2": "KOREA'S BIRTH RATE?",
  "endcard_question": "Who do you think is really responsible?",
  "lines": ["narration line 1", "line 2", "..."],  // 25-40 lines, 15-45 words each, spoken English only
  "sources": {"1": "OECD (2024)", "5": "History Today"},   // line number -> short credit shown on screen
  "shots": [ ... ],                                 // see below
  "thumb": {"left_label": "1960", "left_big": "6.0", "right_label": "2023", "right_big": "0.72",
            "middle": "BABIES PER WOMAN", "banner": "WAS IT FEMINISM?", "who": "jiwoo", "expr": "sad"},
  "seo": {"titles": ["3 title options, <= 70 chars"], "description": "...", "tags": ["..."],
          "hashtags": ["#..."], "pinned": "..."}
}
```

Lines: numbers written as words ("zero point seven two", "nineteen sixty") so the voice reads them right; subtitles convert them back. No stage directions, no brackets, no emojis.

### Shots (in order; each narration line used exactly once, in order)
Every shot with a `line` lasts as long as that line's voice clip.

| kind | params |
|---|---|
| `title` | `hold` seconds (no line). Put first or after a 1-3 line cold open |
| `chapter` | `num` ("I", "II"...), `title` (no line). 5-8 chapters |
| `bust` | `line`, `who`, `bg`, optional `expr`, `tags` (1-4 short CAPS labels), `slam` (one big word), `sepia` true for history |
| `line` | `line`, `title`, `data` [[x,y],...] (real numbers only), optional `photo`, `ref` [y,"label"], `color` [r,g,b] |
| `bars` | `line`, `photo`, `title`, `items` [[label, value, null or [r,g,b], "display text"], ...], optional `vmax` |
| `photo_push` | `line`, `photo`, optional `slam` |
| `slam` | `line`, `txt` (one or two words, e.g. "BUT...") |
| `endcard` | `hold` 5 (no line). Always last |

- `who`: `jiwoo` (young woman), `minjun` (young man in suit), `pr` (1920s ad man), `marcher` (1920s woman), `econ` (older professor), `student` (young woman student). Original characters, safe to use.
- `bg`: `street` (modern night city), `office` (modern office at night), `office1920`, `lecture`, `library`.
- `expr`: `neutral`, `sad`, `smile`.
- `photo`: only filenames that exist in `scripts/img/` (list the folder first). Free photos the user adds there can be used too.
- Mix kinds: never more than 3 `bust` in a row; use a chart or photo shot at least every 4 lines. Show a `source` for every line with a fact.

## 4. Build
```
python <skill>/scripts/run.py videos/<slug>/plan.json
```
Run it in the background and check its log; voices take ~2 s per line, render ~1x real time.
To redo some voice lines: `python <skill>/scripts/voice.py videos/<slug>/plan.json 5 12`, then run again with `--no-voice`.

## 5. Check
- Look at `stills.jpg` (`PLAN=... python doc_video.py stills`) and the thumbnail. Fix any text that runs off screen by shortening it.
- Confirm `final.mp4` exists and its duration matches the sum of voice clips.

## 6. SEO -> `videos/<slug>/seo.md`
- 3 titles (curiosity + the key number, <= 70 chars).
- Description: 2-line hook, chapter timestamps (from chapter shot start times: sum of shot durations, voice clip length + 0.55 s per line shot, `hold` for others), full source list, "All animation is original. Characters are fictional."
- Tags: 15-20, comma separated.
- Hashtags: max 15, most important 3 first.
- Pinned comment: a question that invites both sides.

Finish by telling the user where `final.mp4`, `thumbnail.jpg` and `seo.md` are.
