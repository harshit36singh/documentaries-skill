---
name: anime-shorts-prompts
description: Write copy-paste Google Flow (Veo) prompt packs for anime/story YouTube Shorts and image carousels: 8s clips, style blocks, titles, SEO, pinned comment, thumbnail.
---

# Anime Shorts Prompt Pack

Produce ready-to-paste prompts for faceless anime / pop-culture / story YouTube Shorts made in **Google Flow (Veo 3)**, plus all upload text. The user pastes prompts into Flow, stitches clips in CapCut, and posts. Keep replies terse; every prompt in its own code block.

## 1. Workflow

1. **Pick / confirm the idea.** If the user asks "first tell me the idea", pitch 1–3 concepts (title + one-line hook + why it gets views/comments) and stop. Otherwise pick the strongest concept and build it.
2. **Fact-check** anything factual (anime trivia, history, release dates, "this year's best") with web search before writing. Cite claims in the reply. If facts come from memory of the story, say so in one line.
3. **Write the pack** (section 3) in one reply.
4. **Fix blocks fast** when the user pastes a Flow error (section 5): return only the corrected prompt + one line of why.

## 2. Clip rules (Flow)

- Flow renders **8 seconds per generation**. Default: **6 clips × 8s ≈ 48s** (hook → 4 beats → outro/question). Up to 10 clips if the user wants depth (Shorts allow up to 3 min).
- If the user asks for **one single prompt**, write it as scenes with timestamps and keep it **under 2,000 characters** (count with `wc -m` when close). Note that Flow may only render the first 8s.
- Every prompt is fully self-contained: repeat the whole style block each time (Flow has no memory).
- **Audio first**: start each prompt with the narrator line, e.g. `Female narrator speaks in an energetic, friendly voice, clear American English, audible throughout: "..."` then music, then visuals. Narration ≤ ~20–25 words per 8s clip. Same narrator description in every clip (default: young female narrator).
- **Continuity**: `OPENS ON:` matches the previous clip's `ENDS ON:` (light fill, petals, smoke, paper sweep, etc.). Tip: Frames-to-Video with the previous clip's last frame.
- Minimal, controlled motion: one slow camera move per clip + a few subtle element motions.
- If no voice is produced: tell the user to use Veo 3 (Quality/Fast) in Text-to-Video, keep the voice line at the top, or add narration via CapCut TTS.

## 3. Deliverables (default pack)

1. Clip prompts (code blocks, labelled with timing).
2. **Title** (+2 alternatives) — curiosity gap, emoji, `#shorts` + topic hashtag.
3. **Description** — hook line, emoji bullet recap, comment question, subscribe line, ≤15 hashtags (YouTube ignores all if >60).
4. **Tags** — comma list under 500 characters.
5. **Pinned comment** — vote options with emojis + a debate/part-2 bait line.
6. **Thumbnail prompt** — 9:16, one big focal point, short huge text (2–4 words + small stamp line), "text is clean, centered and perfectly spelled", "no logos, no other text". Prefer curiosity-gap or before/after split-contrast compositions. Offer adding text in Canva if the generator garbles it.
7. CapCut notes only when needed (names/text to overlay, search-bar typing text, etc.).

## 4. Style blocks (reuse verbatim)

**Vox paper collage** (facts, explainers, comparisons; inspired by alisa0808/vox-director):
`Mixed-media hand-cut PAPER COLLAGE, editorial zine style: torn and scissor-cut paper edges, tape corners, halftone dots, newspaper scraps, real paper drop shadows, printed-texture cut-outs, flat 2D, not 3D, keep print grain, 9:16 vertical.` + layered cut-outs + `on a bold flat {color} paper background` (one color per clip) + `Torn-paper banner with big bold headline "{2–4 WORDS}".` + `Motion: slow {push-in|pan|tilt|pull-back}, cut-outs drift with parallax and pop in with a small bounce, halftone pulses.`

**Colored-pencil diary** (emotional underdog/origin stories; from gnipbao/story-to-handdrawn-video):
`Hand-drawn colored-pencil diary illustration on a pure white page: blunt wobbly black felt-tip outlines, oversized rounded heads and short compact bodies, simple expressive faces, visible short colored-pencil strokes with white gaps, small palette of dusty blue, brick red, charcoal, beige, tan and muted yellow, lots of empty white space, 9:16 vertical. Not anime, not vector, no gradients.` + handwritten caption + `The drawing appears in stages from left to right: handwritten caption, then black ink line art, then colored pencil fills in.`

**Soft cinematic anime film** (twist stories, emotional / "Your Name" look):
`Soft cinematic 2D Japanese anime film style, hyper-detailed hand-painted backgrounds, luminous skies, lens flares, soft god rays, sparkling light particles, soft cel-shaded original characters, rich colour grading, 9:16 vertical. Minimal subtle animation, one slow camera move.`

**Dark cinematic anime** (villain philosophy, dark edits):
`Dark cinematic 2D Japanese anime style, cel-shaded, hand-painted backgrounds, chiaroscuro lighting, muted palette with deep red and violet accents, rain and drifting ash, 9:16 vertical.`

**Gritty red comic carousel** ("Darkest things X has done" image posts):
`Gritty horror comic-book illustration, bold black ink linework, cross-hatching, halftone dot shading, ink splatters and grunge texture, crimson red and sepia palette with deep black shadows, dramatic close-up framing, vertical 9:16.` + `Just below the center of the image, large bold white condensed sans-serif text with a black drop shadow, on two lines, reading: "{N. fact}". Text is clean, sharp and perfectly spelled. No other text.`
Countdown: cover + #9…#1 = 10 slides (YouTube image posts allow up to 10 images in one post; 1:1 is the feed's suggested ratio).

## 5. Flow block avoidance (learned the hard way)

- **Real people** ("prominent people" error): never name or depict real people (e.g. Bruce Lee, Miyazaki, Kishimoto, Tezuka). Say "a legendary martial arts star", "the God of Manga", "a young animator"; the user adds names in CapCut.
- **Minors** ("harmful content related to minors"): anime faces read young. Always write characters as adults ("young adult man/woman in their twenties", "office worker around 28 in a blazer with a lanyard"). Never combine kids/teens/schoolkids with death, danger, romance, "alone at night", or a stranger giving gifts. Show loss through symbols (flower, umbrella, empty seat) or hands-only close-ups.
- **Third-party IP** ("interests of third-party content providers"): anime titles/character names can trigger it. Use original look-alike descriptions without signature features; drop the name from that clip and overlay it in CapCut.
- Don't write prompts that recreate copyrighted characters exactly; use original characters and silhouettes, put names in text overlays.
- Avoid rapid flashing/strobe visuals (seizure risk) — steady colors only.
- Long on-screen sentences (search bars, dates) garble: leave blank and type them in CapCut.

## 6. Engagement patterns that worked

Facts lists ("X facts you didn't know"), myth-busting (anime vs real), comparisons ("same story?!"), countdown carousels, villain philosophy (2 clips per villain: origin + belief), funny "characters as real jobs / college students / Google search history", twist stories with a planted clue in clip 1 ("rewatch and spot it"). End every Short on a comment question; pin a comment that takes a side.
