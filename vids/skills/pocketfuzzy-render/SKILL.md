---
name: "pocketfuzzy-render"
description: "Make a finished Pocketfuzzy video (standard or loop cut, per the pack's Format line) from an episode in a pack doc: preflight first, then animate, voice, score and render in the repo's pipeline."
---

# Pocketfuzzy render

Turns one scripted episode into a finished 1080×1920 MP4. Preflight always runs first. Start right away.

## Growth playbook (Dec 12): overrides older rules below

- **Frame one** is the payoff image, already moving, with the 2-4 word hook card. Never open on the Fuzz peeking from a pocket. pf.py adds a small corner Fuzz bottom-left during the hook (`CORNER_FUZZ = 'shock'` or `'happy'` in the episode script); keep it. The Fuzz reacts in the last scene.
- **Length by format:** loops 12-18s, story episodes 25-35s. tts_lines.py prints the VO total and warns outside those ranges.
- **Voice:** the one in the pack. Loops alternate Bella (`af_bella en-us`) and Fenrir (`am_fenrir en-us`) from Jan 2; standards use Fenrir.
- **Follow chip:** new loops keep `FOLLOW_AT` from ep_template.py (a small "follow for a weird fact every day" for about 2s at y 392 during the answer line). Check in the preview that it doesn't cover the key detail. Always start from the current ep_template.py.
- **Trial Reel hook B (paused until Instagram has 200 followers; skip for now):** from the pack's `**Trial hook B:**`, copy epNN_lines.json to epNNb_lines.json with only line 0 changed and epNN.py to epNNb.py with NAME='epNNb' and HOOK set to the B overlay; voice it and render it as pocketfuzzy_epNN_slug_trialB.mp4 (Instagram Trial Reels, shown to non-followers first). Commit both scripts. Hand over both files and say which is B.

**Where things live**
- Repo `Higgins662/Testing1`, folder `vids/`: `render/` holds the pipeline (pf.py, pf_audio.py, pf_music.py, tts_lines.py, render.sh, setup.sh, ep_template.py and every past episode script). `tools/` holds preflight.py, outliers.py and doc_append.py. If the repo isn't in the workspace, attach it (add_repo, push access) and clone it.
- Pack docs, Google Docs in Drive > Vids: Vol 1 `1HzbLPTaOeejR0k-ONxX-A7aXOp04THam7c__-Ut4SV8`, Vol 2 `19YzBiI2QKU7u8OH4YY1N59oFuxfshdqptdVvwB991q0`, Vol 3 `1wCnpMhK70CSkXnAkmreZz-4uyQddc-XiOSG7eBUHadw` (new episodes from Ep 38 on).
- Queue sheet `1iurNV5lR9im3oFBPgyTrIpA94BxdnJtbhWeReQ-NWMc` (tabs `Queue` and `Runs`).
Load the google-workspace skill before any Docs or Sheets write.

## 1. Preflight (always)

Export the episode's pack doc with Drive `download_file_content` (exportMimeType `text/markdown`; the result is saved to a file), then run `python3 vids/tools/preflight.py <that file>` (it normalizes Google's export). Read the episode's row and fix before animating:
- Hook WEAK, a dealbreaker, or LEANS ON TREND: rewrite it (preflight skill rules), re-score, and write the fix into the pack doc with `replaceAllText`.
- Caption or YouTube title failures, including a missing **YouTube title:** line (≤100 chars, aim for ≤70, no hashtags): fix the same way.
- VO outside 20–30s: cut the slowest line or add one concrete detail. Aim for 20–24s.
- Re-read the episode's **Never draw**, **Source** and **Accuracy guardrails**. Time-sensitive facts (prices, "this week", records, ages) get a web search today.
Stop and report instead of rendering if the hook still scores under 60 or a fact can't be confirmed.

## 2. Set up

`bash vids/render/setup.sh` (safe to re-run: it skips models and fonts already downloaded and copies the scripts into `/home/claude/eps`, where the scripts expect to run). Work in `/home/claude/eps`.

## 3. Write the episode

Follow the pack's **Format** line. Loops are the default since Audit 4 (about 3 in 4). Standard: the last line is the payoff, then the pocketfuzzy end tag. A loop cut (no end tag, no fades, the last line leads into the first, the last frame matches the first) is only for episodes where it fits: the hook is a standalone surprising claim that the episode explains, and the last line leads back into it naturally (Vol 1 Retention playbook). If the pack has no Format line, decide with that test, write the line into the pack, and keep loops to about 1 in 3 videos.

1. **Lines.** Write `epNN_lines.json` from the pack's voiceover: a list of `{"say": ..., "cap": ...}`, one per sentence. `say` is what the voice reads (spell out tricky words for TTS), `cap` is the on-screen caption. For a standard episode the last line is the payoff. For a loop, make the last line a lead-in that completes with the first line, worded differently from the previous loop's lead-in ("So next time something's beeping outside at 3 AM, remember:" → "That car alarm at 3 AM might not be a car."). Keep to 6–9 lines.
2. **Voice.** `python3 tts_lines.py epNN <voice> <lang>` using the pack's voice: Michael `am_michael en-us`, Puck `am_puck en-us`, George `bm_george en-gb`, Lewis `bm_lewis en-gb`, Heart `af_heart en-us`, Emma `bf_emma en-gb`. It prints each line's length and the total; with gaps the video runs about total + 2s. Over 26s: trim lines and re-voice.
3. **Animate.** `cp ep_template.py epNN.py`, set `NAME = 'epNN'`, `FORMAT` ('standard' or 'loop') and `STYLE` (the music style the queue assigned: folk, jazz, lofi, bossa, synth, ambient). Then replace the placeholder art and scenes:
   - Draw every character and object with `Pen` (poly, ell, line, dot, capsule, rrect) inside `make_sprite`, 3 seeds each for the hand-drawn boil. Backgrounds with `downsample(bg_canvas(...), W, H)`.
   - **Hook card (required):** set `HOOK` to the pack's **Hook overlay** (2–6 words; write one into the pack first if it's missing). pf draws it big in the upper third from frame 0 to 3.0s, and again over the loop seam. Don't draw other overlays before 3s, and make frame 0 show the subject mid-action, never an empty scene.
   - One scene per beat of the pack's shot list, using its visual prompts and on-screen text. After 3s, one big overlay per beat (≤3 words, upper third).
   - The Fuzz (`fuzz_sprites()`), armless and unchanged, appears at least once.
   - Loop: the last scene settles on exactly the first frame's background and pose (`pose(p)` with p = 0 at both ends). Standard: the last scene is the payoff shot, and the end tag shows after the last line.
   - Never draw anything on the episode's **Never draw** line, logos, real people, franchise characters, or the viral image.
   Study `ep16L.py`/`ep16.py` and `ep20L.py`/`ep20.py` for the level of detail that works: scenes have motion (ease, seg, lerp, boil, camera, shake, sparkle, glow), not static cards.
4. **Look before rendering.** `python3 epNN.py preview 0.0,<one time per scene>,LAST`, then view the JPGs in `epNN/` with Read. Check: `p_0.0` shows the hook card over the subject (the scroll-stopper), art is recognizable, overlays don't collide with captions, nothing off-canvas, and, for loops, `p_0.0` vs the LAST frame match apart from captions. Fix and re-preview until it looks right. This is the step that decides quality; take two or three passes.
5. **Sound.** Edit `audio_plan()` so the SFX follow the shot list (pf_audio has rustle, whoosh, pop, chime, sparkles, tick, thud, wind, honk, whistle, crowd, scribble, stamp, brass, engine, slurp, splash, boing, flutter). Sounds that run past the end wrap to the start.

## 4. Render and check

```
cd /home/claude/eps && ./render.sh epNN pocketfuzzy_epNN_slug        # loop cuts: name it pocketfuzzy_epNN_slug_loop
ffmpeg -y -loglevel error -i pocketfuzzy_epNN_slug.mp4 -map 0:v -map 0:a -c:v copy -af volume=-6dB -c:a aac -b:a 192k pocketfuzzy_epNN_slug.final.mp4 && mv pocketfuzzy_epNN_slug.final.mp4 pocketfuzzy_epNN_slug.mp4
```
A render takes several minutes; run it in the foreground with a long timeout. Then check with ffprobe (1080×1920, 20–30s, has audio) and pull 6 evenly spaced frames into one contact sheet to look at. If a render fails, read `epNN/w1.log`, `w2.log`, `audio.log`, fix, and retry once.

## 5. Save and hand over

- Commit `vids/render/epNN.py` and `epNN_lines.json` to `main` (never the MP4 or WAV files) with a short message.
- Send the MP4 to the user with SendUserFile, one line of context (episode, length, voice, music).
- Queue sheet: set the row's Status to `rendered`, fill Voice, Music, and Video (`<file name> (daily run <date>)`).
- Give the user the episode's caption, YouTube title and pinned comment from the pack, ready to paste. The caption is used on Instagram, TikTok and as the YouTube description; the pinned comment goes on all three. Never post anything yourself.