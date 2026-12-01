"""Narration for "Did Feminism Kill Korea's Birth Rate?" with Gemini TTS.

Run in the background:
  mac/Linux:   export GEMINI_API_KEY=your_key
               nohup python doc_sound.py > doc_sound.log 2>&1 &
               tail -f doc_sound.log            # watch progress
  Windows:     $env:GEMINI_API_KEY="your_key"
               Start-Process python -ArgumentList "doc_sound.py" -RedirectStandardOutput doc_sound.log -NoNewWindow

  python doc_sound.py 5 12      # re-generate only these lines

Output: voices_doc/vo_XX.wav (24 kHz mono, trimmed). Zip the folder and upload it.
Standard library only. Safe to re-run: finished lines are skipped.
"""
import array, base64, json, os, sys, time, urllib.error, urllib.request, wave

MODEL = os.environ.get("TTS_MODEL", "gemini-3.8-flash-tts")
KEY = os.environ.get("GEMINI_API_KEY")
VOICE = os.environ.get("TTS_VOICE", "Charon")   # calm, informative narrator; try "Orus" or "Kore" too
OUT = "voices_doc"
SR = 24000

# Written the way it should be SPOKEN (numbers spelled out where TTS stumbles).
LINES = [
    # Scene 1 - Hook
    "In nineteen sixty, the average woman in South Korea had six children. By twenty twenty-three, that number was zero point seven two. The lowest in the world.",
    "Online, everyone has a culprit. Feminism. Corporations. Housing. The gender war. Some say society itself is dying. So who's right? We went through the data, the history, and the arguments on every side. Let's start where it all began.",
    # Scene 2 - History
    "July, eighteen forty-eight. Seneca Falls, New York. Elizabeth Cady Stanton and Lucretia Mott organise the first women's rights convention in the United States, and demand something radical for the time: the right to vote.",
    "That first wave fought for the vote and for property rights. In the US, it won the vote in nineteen twenty. The second wave, from the nineteen sixties, went further: work, family, sexuality, equal pay.",
    "A third wave arrived in the nineteen nineties, and a fourth with social media and MeToo. Even the word wave came later: a journalist coined it in a nineteen sixty-eight New York Times article.",
    "For most of this history, feminism was about legal rights. But by the nineteen twenties, someone else had noticed the movement too. Companies.",
    # Scene 3 - Corporations
    "In nineteen twenty-nine, smoking in public was taboo for women. The American Tobacco Company wanted to change that, so it hired Edward Bernays, the father of modern public relations.",
    "Bernays hired women to march in New York's Easter Parade, lighting Lucky Strike cigarettes and calling them torches of freedom. The woman who recruited them posed as a women's rights advocate. No link to the tobacco company was allowed.",
    "The next day, newspapers across America ran the story. A product had been sold as liberation. Though historians note Bernays later exaggerated how much the stunt changed.",
    "Decades later, a feminist philosopher made an uncomfortable argument. Nancy Fraser wrote that mainstream feminism had been co-opted by capitalism for its own ends. The old system kept women at home. The new one simply needed everyone at work.",
    "Fraser praised feminism's original goals. Her point was that business borrowed its language. Other scholars say she's wrong, and that nineteen seventies feminism was never as anti-capitalist as she claims.",
    "You may have heard that the Rockefeller family created feminism to tax women. That claim comes from one two thousand six interview by filmmaker Aaron Russo, who said a Nick Rockefeller told him so. In the same interview, he claimed the man predicted nine eleven. There is no evidence this man was a Rockefeller, and the first wave began sixty-five years before the Rockefeller Foundation was founded in nineteen thirteen.",
    # Scene 4 - Two-income trap
    "Here's where it gets personal, for men and women alike. In two thousand four, Elizabeth Warren and her daughter Amelia Warren Tyagi published The Two-Income Trap.",
    "Their claim: a two-income family earned seventy-five percent more than a one-income family a generation earlier, but had twenty-five percent less left to spend. Why? Families with two salaries bid against each other for homes in good school districts, and prices rose to match.",
    "If that's true, nobody won. Women gained jobs, men lost the single-salary family, and the extra money went to house prices.",
    "But economists push back. Critics argue Warren exaggerated the costs and underplayed the gains, and that most two-earner households today are better off than one-earner couples in the nineteen sixties.",
    "Hold on to that idea of housing costs. Because in Korea, it comes up again and again.",
    # Scene 5 - Korea's collapse
    "After the Korean War, South Korea was one of the poorest countries on earth. In nineteen sixty, women had six children on average.",
    "Here's the part most people never hear. The fall didn't start with feminism. It started with the government. From the early nineteen sixties, the state ran a national family-planning campaign alongside its economic plan.",
    "It worked. By nineteen eighty-four, Korea was below the replacement level of two point one children, and it never came back. What took the United States around a hundred and seventy years, Korea did in about sixty. Six children, to under one. The fastest fall in recorded history.",
    "By twenty eighteen, it was under one child per woman. By twenty twenty-three, zero point seven two. That year, no other OECD country was below one.",
    # Scene 6 - The case against feminism
    "So where does feminism fit? Critics make a serious case.",
    "First, politics. During his presidential campaign, Yoon Suk Yeol, who went on to become president, said structural sexism no longer existed in Korea. He pledged to abolish the gender equality ministry, and blamed feminism for the low birth rate.",
    "Second, four B. A radical movement whose members reject four things: dating men, marriage, sex with men, and having children.",
    "Third, the bigger pattern. Around the world, as women get more education and paid work, families have fewer children. Researchers have found this again and again.",
    "Put those together, critics say, and the story writes itself: feminism told women that marriage and children were a trap, and a generation listened.",
    # Scene 7 - The case against that case
    "But the evidence pushes back hard.",
    "Four B is small. Researchers call it fringe in Korea, and say it has since declined there. Much of its fame came from TikTok, where it was sensationalised as the root cause of the birth rate.",
    "Now look at Iran. An Islamic republic, with no feminist movement in the Western sense. Its fertility rate fell from around six and a half in the mid nineteen eighties to about two by two thousand five. The fastest countrywide drop in UN records. Today, it's below one and a half.",
    "What drove it? Girls' education, rural development, free health care, and family planning. The same forces critics blame on feminism, without the feminism.",
    "And when Koreans are asked why they aren't having children, the top answers are jobs and housing. A government housing institute found real estate prices were the single biggest factor, intensifying since twenty ten.",
    "Korea also has the biggest gender pay gap in the OECD, nearly thirty-two percent. Long work hours, and a culture that punishes parental leave, make career and family hard to combine.",
    "Even the global research is messy. Some studies find fertility falls when gender equality first rises, then recovers. Others find no recovery at all. And the most equal countries, like the Nordics, are falling too.",
    # Scene 8 - Twist
    "And then, something unexpected. In twenty twenty-four, Korea's birth rate rose for the first time in nine years. In twenty twenty-five, it rose again, to zero point eight. Two hundred and fifty-four thousand babies. The most since twenty twenty-one.",
    "The biggest jump came from women in their late thirties, as weddings rebounded. Feminism didn't disappear in those two years. So was it ever the main cause?",
    # Scene 9 - Ending
    "A government that told families even two children were too many. Companies that sold freedom, to sell products. Houses priced for two salaries. Jobs that punish parents. And a gender war online.",
    "Maybe the real question isn't whether feminism killed Korea's birth rate. It's who profited while it fell.",
]


def tts(text):
    body = {
        "contents": [{"parts": [{"text": text}]}],   # line only: no stage directions, so nothing extra is read aloud
        "generationConfig": {
            "responseModalities": ["AUDIO"],
            "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": VOICE}}},
        },
    }
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent"
    req = urllib.request.Request(url, data=json.dumps(body).encode(), method="POST",
                                 headers={"Content-Type": "application/json", "x-goog-api-key": KEY})
    res = None
    for attempt in range(5):
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                res = json.load(r)
            part = next(p for p in res["candidates"][0]["content"]["parts"] if "inlineData" in p)
            return base64.b64decode(part["inlineData"]["data"])
        except urllib.error.HTTPError as e:
            msg = e.read().decode()[:400]
            if e.code in (429, 500, 503) and attempt < 4:
                wait = 10 * (attempt + 1)
                print(f"    {e.code}, retrying in {wait}s", flush=True); time.sleep(wait); continue
            sys.exit(f"Gemini error {e.code}: {msg}")
        except (KeyError, StopIteration, urllib.error.URLError, TimeoutError) as e:
            if attempt < 4:
                print(f"    {type(e).__name__}, retrying", flush=True); time.sleep(5); continue
            sys.exit(f"No audio: {e} {json.dumps(res)[:300] if res else ''}")


def clean(pcm_bytes):
    """Trim silence at both ends and drop the short loud burst Gemini adds after the last word."""
    s = array.array("h"); s.frombytes(pcm_bytes)
    if sys.byteorder == "big":
        s.byteswap()
    win = int(0.01 * SR)
    env = []
    for i in range(0, len(s), win):
        seg = s[i:i + win]
        env.append((sum(v * v for v in seg) / len(seg)) ** 0.5 if seg else 0)
    loud = [e > 330 for e in env]                 # RMS ~ -40 dBFS
    if not any(loud):
        return pcm_bytes
    first = loud.index(True)
    last = len(loud) - 1 - loud[::-1].index(True)
    j, run = last, 0                              # last pause >= 0.08 s followed by < 0.5 s of sound -> cut
    while j > first:
        if not loud[j]:
            run += 1
            if run >= 8:
                if (last - (j + run) + 1) * win / SR < 0.5:
                    k = j
                    while k > first and not loud[k]:
                        k -= 1
                    last = k
                break
        else:
            run = 0
        j -= 1
    out = s[max(0, first - 3) * win: min(len(s), (last + 6) * win)]
    if sys.byteorder == "big":
        out.byteswap()
    return out.tobytes()


def main():
    if not KEY:
        sys.exit("Set GEMINI_API_KEY first.")
    os.makedirs(OUT, exist_ok=True)
    only = {int(x) for x in sys.argv[1:]}
    total = 0.0
    for i, text in enumerate(LINES, 1):
        if only and i not in only:
            continue
        path = os.path.join(OUT, f"vo_{i:02d}.wav")
        if os.path.exists(path) and not only:
            print(f"skip {i:02d}", flush=True); continue
        pcm = clean(tts(text))
        with wave.open(path, "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm)
        d = len(pcm) / 2 / SR; total += d
        print(f"ok   {i:02d}/{len(LINES)}  {d:5.1f}s  {text[:60]}...", flush=True)
        time.sleep(1.5)
    print(f"\nDone ({total / 60:.1f} min of new audio). Zip '{OUT}' and upload it.", flush=True)


if __name__ == "__main__":
    main()
