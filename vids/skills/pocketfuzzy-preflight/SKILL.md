---
name: "pocketfuzzy-preflight"
description: "Check Pocketfuzzy episodes before generating or posting: scores hooks, lints captions, checks VO length, and runs the pack's production checklist with fixes."
---

# Pocketfuzzy preflight

Run this on a whole pack, a few episodes, or a single hook or caption, before spending generator credits or posting. Start right away.

## Growth playbook (Dec 12): template v2 checks

Use the repo's vids/tools/preflight.py. For episodes marked `**Template:** v2` it also flags: a missing or sub-7 `**Topic score:**` (Familiar, Picture, Feeling, Send target, Question, 0-2 each), a missing `**Trial hook B:**` (only once Trial Reels are on: TRIAL_REELS in preflight.py, after 200 followers), a missing `**Flavor:**`, a hook card outside 2-4 words, no "but" beat between setup and answer, and VO length outside the format's range (loops about 9-16s of VO, stories about 21-32s). Judge by hand whether the hook gives the answer away: it should leave a why or how that the last line answers.

## Run the checks

Use the repo's `vids/tools/preflight.py` (Higgins662/Testing1) when it's in the workspace: it's newer and also checks hook cards, Format lines and YouTube titles. Otherwise write the script below to `preflight.py`. Then run one of:
- **A whole pack:** `python3 preflight.py vol1.md vol2.md` on the packs exported as Markdown. The packs are Google Docs in Drive > Vids: "Pocketfuzzy Did You Know Pack (Vol 1)" (doc ID `1HzbLPTaOeejR0k-ONxX-A7aXOp04THam7c__-Ut4SV8`) and "(Vol 2)" (`19YzBiI2QKU7u8OH4YY1N59oFuxfshdqptdVvwB991q0`). Later volumes go in the same folder, so find them by title with Drive search. Export each with Drive `download_file_content` and `exportMimeType: "text/markdown"`, then pass the saved files. The script reads Google's export format as-is.
- **One item:** `python3 preflight.py --hook "…"`, `--caption "…"` or (repo version) `--title "…"`. The flags can repeat.

What it checks:
- **Hook score (0–100).** Five properties, 20 points each: FRONTLOAD (subject first), FITS SHOT 1 (speakable in ~5s at 150 wpm), SPECIFIC (number or name), SURPRISE (breaks a belief or claims an extreme), OPEN LOOP (a second beat the payoff resolves). Filler openers ("Did you know", "Let's talk", "Hey", "Stop scrolling") are dealbreakers and cap the score at 40. Hooks that only make sense if you saw the news get a LEANS ON TREND flag.
- **Caption lint.** Every episode posts to Instagram Reels, TikTok and YouTube Shorts. The **Caption** is pasted as the Instagram caption, the TikTok caption and the YouTube description. Its visible line before "more" must be ≤100 chars (TikTok cuts sooner than Instagram's 125). At most 5 hashtags, including #didyouknow. A topic word from the hashtags must appear in the caption text, because Instagram and TikTok search read the text. At most one call to action. Total length ≤2,200.
- **YouTube title.** Each episode needs a `**YouTube title:**` line under its Caption: ≤100 chars (YouTube's hard limit), aim for ≤70 so it shows in full, topic word in the first 40, no hashtags (YouTube takes those from the description). Usually the hook in one line plus the episode's emoji.
- **VO timing.** Script words at 150 wpm must land anywhere in the flexible 20–30s range. Per Vol 1's Retention playbook, aim for 20–24s: suggest a trim above 24s, but don't count it as a failure.
- **Retention playbook (your judgment, not the script).** Check each episode against the playbook in Vol 1's Global settings: something is already moving in frame one, a bold 3–5 word hook overlay lands in the first 3 seconds, each beat has one short overlay, and the Format line fits the script: loop only when the hook works as the payoff and the last line leads back into it; otherwise standard, ending on the payoff.

The scores are heuristics. They reliably catch weak hooks, but they can't pick a winner between two decent ones, and a surprising fact can deserve its score without a "twist word." Use judgment, and say so when you overrule the script.

## Fix, don't just flag

Apply fixes in the pack's Google Doc, in place, with the Google Docs connector. Load the google-workspace skill before the first edit. Never re-create a pack doc or keep an edited copy elsewhere, and re-export after editing to confirm the fix scores as expected. The GitHub repo (Higgins662/Testing1) keeps only the scripts and `vids/posting_log.tsv`.

For each flagged item, give a ready-to-paste replacement:
- **Hook rated WEAK or OK, or flagged LEANS ON TREND:** three rewrites using different formulas (myth flip, hidden origin, number shock, strange trait, used to, extreme). Re-score them and recommend one. Keep any rewrite true to the episode's source and accuracy guardrails.
- **YouTube title missing or too long:** write one from the hook ("Poinsettias aren't red flowers. They're red leaves 🌺") and add it under the Caption line.
- **SEARCH WORD fail:** rewrite the first line so the topic noun appears naturally, keeping the joke ("Sea otters: everyone needs a pocket rock 🦦").
- **VO outside 20–30s:** if it's too long, cut the slowest line rather than speeding up the voice. If it's too short, add one concrete detail.
- **HOOK CARD missing or not 2–6 words** (the repo's `vids/tools/preflight.py` flags it): write a 2–6 word card that stops the scroll with the sound off ("NOT A CAR.", "BATHROOM TILES?!") and add it to the pack as a **Hook overlay:** line. The renderer shows it from frame 0 to 3s.
- **Format doesn't fit** (a loop whose ending is really a punchline, reveal, PSA card or question, or a standard episode whose ending falls flat): switch the Format line. Loops are about 3 in 4 since Audit 4. For a loop, write a new last line that leads into the hook, and say which shot the video should end on so the last frame matches the first. Ep 16's loop cut is the model: it ends "…something's beeping outside at 3 AM, remember:" and restarts on "That car alarm at 3 AM might not be a car." Keep the new line true to the episode's source and accuracy guardrails.

## Production checklist (ask or confirm for each episode about to be made)

- The **Never draw** line has been re-read, and no trend, brand or franchise names are in the generator prompts.
- The style block is appended to every visual prompt. The Fuzz is armless and consistent (fixed seed or reference image).
- The assigned voice isn't the same as the previous episode's. The music is the next style in rotation (folk → jazz → lo-fi → bossa nova → synthwave → ambient).
- Captions are timed to the speech, and the bottom-left `pocketfuzzy` watermark is at 70%. Non-loop episodes end with the end tag in the last 2s. Loop cuts have no end tag and no fades, and their last frame matches the first (render them with loop mode in `vids/render`).
- Frame one is already moving, the bold hook overlay lands in the first 3 seconds, and each beat has one short overlay.
- Time-sensitive facts (prices, "this week", ages, records) have been re-checked on posting day, with web search if available.
- Sensitive-news episodes end on their kindness/PSA card.

Output one table per run: `Ep | Hook score | Rating | Overlay | Format | Caption | VO time | Fix`. Put the paste-ready fixes below it.

## preflight.py

```python
#!/usr/bin/env python3
"""Pocketfuzzy preflight: score hooks, lint captions, check VO timing.

Usage:
  python3 preflight.py pack.md [more_packs.md ...]      # check every episode in a pack
  python3 preflight.py --hook "Otters have pockets."    # score one hook (repeatable)
  python3 preflight.py --caption "Text #didyouknow #otters"
The scores are lexical heuristics: good at catching weak hooks, not at picking hits.
"""
import re, sys, statistics

WPM = 150                      # house VO pace
SHOT1_SECONDS = 4              # the hook has to land inside shot 1
HASHTAG_CAP = 5                # Instagram's current per-post cap
VISIBLE_CHARS = 100            # TikTok's feed cuts near 100 chars before "more" (Instagram ~125)
CAPTION_MAX = 2200
MIN_SECONDS = 20               # house length range from the packs' global settings:
MAX_SECONDS = 30               # anything from 20 to 30 seconds is fine

DEALBREAKERS = [r"^did you know", r"^hey\b", r"^hi\b", r"^welcome", r"^fun fact",
                r"stop scrolling", r"wait for it", r"you won'?t believe",
                r"in this video", r"^today we", r"^so,? let'?s", r"let'?s talk"]
SLOW_OPENERS = [r"^there'?s\b", r"^there (is|are)\b", r"^so\b", r"^okay\b", r"^ok\b",
                r"^here'?s\b", r"^this is\b", r"^let me\b"]
REVERSAL = [r"n'?t\b", r"\bnot\b", r"\bmyth\b", r"\bactually\b", r"\bused to\b",
            r"\bmade up\b", r"\bsecretly\b", r"\bfake\b", r"\bwrong\b", r"\bweirder\b",
            r"\bnamed (after|by)\b", r"\bwas a prank\b", r"\bturned into\b", r"\bmight have been\b"]
EXTREME = [r"\w+est\b", r"\bmost\b", r"\bfirst\b", r"\bonly\b", r"\bnever\b",
           r"\bevery\b", r"\boldest\b", r"\bbiggest\b"]
TREND_LEAN = [r"\bthis week\b", r"\bright now\b", r"\bis here\b", r"\bfrom the movies?\b",
              r"\beveryone'?s talking\b", r"\bthat (bird|guy|thing|meme|video)\b", r"\b20\d\d is\b"]
NUMBER_WORDS = r"\b(one|two|three|four|five|six|seven|eight|nine|ten|hundred|thousand|million|billion|half|dozen|forty|fifty)\b"
FUNCTION_WORDS = {"a", "an", "the", "this", "that", "these", "those", "there's", "there", "it", "it's",
                  "you", "your", "we", "i", "in", "on", "every", "one", "so", "here's", "what", "why", "how"}
GENERIC_TAGS = {"didyouknow", "animalfacts", "nature", "science", "history", "gross", "cute",
                "weirdscience", "wholesome", "mythbusting", "facts", "funfacts", "learn",
                "tech", "food", "travel", "november", "birds"}
CTA = [r"\bfollow\b", r"\bcomment\b", r"\bshare\b", r"\bsave this\b", r"\btag\b",
       r"\blink in bio\b", r"\bsend this\b", r"\bdm\b"]


def any_re(pats, text):
    return [p for p in pats if re.search(p, text, re.I)]


def score_hook(hook):
    h = hook.strip().strip('"“”')
    low = h.lower()
    words = re.findall(r"[\w'’$@.,-]+", h)
    n = len(words)
    secs = n / WPM * 60
    notes, props = [], {}

    # FRONTLOAD: the subject arrives first, no throat-clearing
    fl = 20
    if any_re(SLOW_OPENERS, low):
        fl -= 8; notes.append("slow opener: put the subject first")
    props["FRONTLOAD"] = fl

    # FITS SHOT 1: speakable inside the first shot
    props["FITS SHOT 1"] = 20 if secs <= SHOT1_SECONDS + 1 else 14 if secs <= 6 else 8 if secs <= 7.5 else 2
    if secs > SHOT1_SECONDS + 1:
        notes.append(f"{n} words ≈ {secs:.1f}s; shot 1 is ~{SHOT1_SECONDS}s, cut words")

    # SPECIFIC: a number or a proper noun
    sentences = re.split(r"(?<=[.!?…])\s+", h)
    proper = any(re.search(r"\s[A-Z][a-z]+", " " + " ".join(s.split()[1:])) for s in sentences)
    has_num = bool(re.search(r"\d", h) or re.search(NUMBER_WORDS, low))
    first = re.sub(r"[^a-z']", "", words[0].lower()) if words else ""
    concrete_subject = first not in FUNCTION_WORDS
    props["SPECIFIC"] = 20 if (has_num or proper) else 14 if concrete_subject else 10
    if not (has_num or proper):
        notes.append("no number or name: a count, date or place would sharpen it")

    # SURPRISE: reverses an assumption (strongest) or claims an extreme
    if any_re(REVERSAL, low):
        props["SURPRISE"] = 20
    elif any_re(EXTREME, low):
        props["SURPRISE"] = 14
    else:
        props["SURPRISE"] = 10; notes.append("no twist word: fine if the fact itself is surprising; otherwise say what belief it breaks")

    # OPEN LOOP: a second beat the payoff has to resolve
    two_beats = len([s for s in sentences if s.strip()]) >= 2 or "…" in h or "..." in h \
        or re.search(r",? (and|but|so|because) ", low)
    props["OPEN LOOP"] = 20 if two_beats else 10

    total = sum(props.values())
    flags = []
    db = any_re(DEALBREAKERS, low)
    if db:
        flags.append("DEALBREAKER: filler opener (" + db[0].strip("^\\b") + ")")
        total = min(total, 40)
    if any_re(TREND_LEAN, low):
        flags.append("LEANS ON TREND: makes no sense to someone who missed the news; name the actual subject")
    rating = "STRONG" if total >= 80 else "OK" if total >= 60 else "WEAK"
    weakest = min(props, key=props.get)
    return {"hook": h, "score": total, "rating": rating, "props": props,
            "weakest": weakest, "notes": notes, "flags": flags}


def stem(w):
    w = w.lower()
    return w[:-1] if w.endswith("s") and len(w) > 3 else w


def lint_caption(cap):
    cap = cap.strip()
    tags = re.findall(r"#(\w+)", cap)
    text = re.sub(r"#\w+", "", cap).strip()
    first_line = text.split("\n")[0]
    out = []
    out.append(("LENGTH", len(cap) <= CAPTION_MAX, f"{len(cap)}/{CAPTION_MAX} chars"))
    out.append(("VISIBLE LINE", len(first_line) <= VISIBLE_CHARS,
                f"{len(first_line)} chars before the cut" + ("" if len(first_line) <= VISIBLE_CHARS else " (gets truncated)")))
    out.append(("HASHTAGS", len(tags) <= HASHTAG_CAP and "didyouknow" in [t.lower() for t in tags],
                f"{len(tags)} tags" + ("" if "didyouknow" in [t.lower() for t in tags] else ", missing #didyouknow")))
    specific = [t for t in tags if t.lower() not in GENERIC_TAGS]
    text_stems = {stem(w) for w in re.findall(r"[A-Za-z]+", text)}
    text_join = re.sub(r"[^a-z]", "", text.lower())
    hit = [t for t in specific if stem(t) in text_stems or t.lower() in text_join]
    out.append(("SEARCH WORD", bool(hit) or not specific,
                ("topic word in text: " + ", ".join(hit)) if hit else
                ("none of " + ", ".join("#" + t for t in specific) + " appear as words; Instagram search reads caption text")))
    asks = any_re(CTA, text.lower())
    out.append(("ONE ASK", len(asks) <= 1, f"{len(asks)} call(s) to action"))
    return out


def vo_timing(vo_lines, target):
    words = sum(len(re.findall(r"[\w'’$@-]+", l)) for l in vo_lines)
    secs = words / WPM * 60
    ok = MIN_SECONDS <= secs <= MAX_SECONDS
    return words, secs, ok


def normalize(txt):
    """Accept both repo markdown and Google Docs' markdown export of the packs."""
    if "\\#" not in txt and not re.search(r"^#+ \*\*", txt, re.M):
        return txt                                    # already repo-style markdown
    out, in_vo = [], False
    for line in txt.splitlines():
        line = re.sub(r"\\([\\`*_{}\[\]()#+\-.!~|>$])", r"\1", line).rstrip()
        line = re.sub(r"^(#+ )\*\*(.*?)\*\*$", r"\1\2", line)   # "## **14 — X**" -> "## 14 — X"
        if line.startswith("#"):
            in_vo = line.lower().startswith("### voiceover script")
            out.append(line)
            if in_vo:
                out.append("")
            continue
        if in_vo:
            if line:
                out.append("> " + line)               # VO paragraphs -> blockquote lines
            continue
        out.append(line)
    txt = "\n".join(out)
    return re.sub(r"(### Voiceover script)\n\n>", r"\1\n>", txt)


def parse_pack(path):
    txt = normalize(open(path, encoding="utf-8").read())
    eps = re.split(r"\n## (\d{2}) — ", txt)
    for i in range(1, len(eps), 2):
        num, body = eps[i], eps[i + 1]
        title = body.split("\n", 1)[0].replace("★", "").strip()
        hook = re.search(r"\*\*Hook[^*]*:\*\*\s*(.+)", body)
        cap = re.search(r"\*\*Caption:\*\*\s*(.+)", body)
        length = re.search(r"\*\*Length:\*\*\s*~?(\d+)s", body)
        vo = re.search(r"### Voiceover script\n((?:>.*\n?)+)", body)
        vo_lines = [l.lstrip("> ").strip() for l in vo.group(1).splitlines()] if vo else []
        yield {"ep": num, "title": title, "hook": hook.group(1) if hook else None,
               "caption": cap.group(1) if cap else None,
               "target": int(length.group(1)) if length else None, "vo": vo_lines}


def report_pack(paths):
    rows, fixes, timing = [], [], []
    for p in paths:
        for e in parse_pack(p):
            hs = score_hook(e["hook"]) if e["hook"] else None
            lint = lint_caption(e["caption"]) if e["caption"] else []
            fails = [f"{k}: {m}" for k, ok, m in lint if not ok]
            w, s, ok = vo_timing(e["vo"], e["target"]) if e["vo"] else (0, 0, True)
            if e["vo"]:
                timing.append((s, e["target"]))
            rows.append((e["ep"], e["title"], hs["score"] if hs else "-", hs["rating"] if hs else "-",
                         hs["weakest"] if hs else "-", f"{s:.0f}s/{e['target']}s", len(fails)))
            items = []
            if hs and (hs["rating"] != "STRONG" or hs["flags"]):
                items.append(f"hook {hs['score']} {hs['rating']}: " + "; ".join(hs["flags"] + hs["notes"]))
            items += ["caption " + f for f in fails]
            if not ok:
                items.append(f"VO is {w} words ≈ {s:.0f}s, outside the {MIN_SECONDS}–{MAX_SECONDS}s range")
            if items:
                fixes.append((e["ep"], e["title"], items))
    print("| Ep | Title | Hook | Rating | Weakest | VO time | Caption fails |")
    print("|---|---|---|---|---|---|---|")
    for r in rows:
        print("| " + " | ".join(str(x) for x in r) + " |")
    scores = [r[2] for r in rows if isinstance(r[2], int)]
    over = [(s_ - t) for s_, t in timing if t]
    if over:
        print(f"VO runs {statistics.median(over):+.0f}s vs the labeled length on median (at {WPM} wpm)")
    if scores:
        print(f"\nMedian hook score {statistics.median(scores)} · "
              f"STRONG {sum(r[3]=='STRONG' for r in rows)} · OK {sum(r[3]=='OK' for r in rows)} · "
              f"WEAK {sum(r[3]=='WEAK' for r in rows)}")
    print("\n## Fix list")
    for ep, title, items in fixes:
        print(f"- **{ep} {title}**: " + " | ".join(items))


def main(argv):
    if not argv:
        print(__doc__); return
    if argv[0] in ("--hook", "--caption"):
        it = iter(argv)
        for flag in it:
            val = next(it)
            if flag == "--hook":
                r = score_hook(val)
                print(f"{r['score']}/100 {r['rating']} · weakest {r['weakest']} · {r['props']}")
                for x in r["flags"] + r["notes"]:
                    print("  -", x)
            else:
                for k, ok, m in lint_caption(val):
                    print(f"  {'PASS' if ok else 'FAIL'} {k}: {m}")
        return
    report_pack(argv)


if __name__ == "__main__":
    main(sys.argv[1:])
```