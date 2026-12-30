# Ep 84 Squirrel Hunter: Genkai draft (Dec 29, 2026)
Run from /home/claude/eps with the files in hf84/. Order: plate84.py (text-free video) -> Higgsfield genkai_video -> voice84.py -> mix84.py -> compose84.py.

- Text-free video uploaded as media 2a91388a-0cc7-44dc-8468-4527f0017c6b; Fuzz reference picture 995e2e56-600b-45f6-8da9-90aeb51e825b.
- 480p draft: job d24ab459-91e6-4f91-b2be-fd305e5c69c1 (style classic_cartoon, 19.75 credits). 1080p is 46.75. Genkai is drawn fresh each time, so shot lengths change: re-find the cuts and update the source frame numbers in compose84.py.
- Voices (seed_audio_1_5, about 1.5 credits each): Jasper 95a9fe38-aaf0-4643-8ba5-3b8536087fab, Miles 051082a5-56ce-49a6-9962-c4de4cd918a1, Juno c106bcbf-9071-4c27-9f41-494434667d47. Directions go in voice_style: words in the prompt are charged by length.
- Music (elevenlabs_music_v2_5, 120 BPM, repeats cleanly every 16.0s) e7bea78b-c3a0-4cf5-a6e6-59a5b14ff7c7. Effects (mirelo): run cf580011-604f-4349-b999-30c24f53b271, munch 4a2db9d6-8eca-44cb-bbe7-2c6b94bd7d92, dive d5a424c5-eebc-4cfd-9405-8321b9df0a03.
- A picture reference for the Fuzz keeps him on model and doesn't change the price.

## Final, 1080p (Dec 29): pocketfuzzy_ep84_squirrel_hunter_loop_genkai.mp4
Order: plate84b.py -> genkai_video job 10922bd5-8d1d-4736-bff2-feb32ec2aad0 (video media 94ed68b5-86cb-4c36-b487-9b9c91412831, 46.75 credits) -> compose84f.py mix -> compose84f.py 0 2 / 1 2.

What made the second take work (reuse these for the next redraw):
- **Rotate the order so the opening action is one long shot at the end** (setup shots, then crouch -> spring -> chase). Genkai cut a 3s opening shot to 1.25s when it came first; as the tail of the last shot it kept 4.9s. The finished loop starts inside that shot, so the seam is continuous.
- Fix framing in the source video, not only in the prompt: subjects smaller with the whole tail in frame, everything in the middle, the lower third plain ground for captions.
- Hard cuts, no text, no watermark, no corner Fuzz, no grain. Add them back afterward.
- Finish at 24 fps, Genkai's own rate; converting to 30 makes panning shots judder.
- Keep the source at 17.0s or under: every started second is charged (2.5 credits a second at 1080p, 1 at 480p, plus one second and 1.75).
- Total for this video, draft included: 79.21 credits.
