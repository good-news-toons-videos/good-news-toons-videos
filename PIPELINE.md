# Good News Toons: weekly production pipeline

Channel: **Good News Toons**, short 2D flat-cartoon explainers of recent, real, positive, **non-political** news.
Accounts (all via vidIQ): TikTok `@goodnewstoonsdaily`, Instagram `@good_news_toons`, YouTube `@goodnewstoons-q2w`.
Posting schedule: one episode per day at **5:00 PM America/Chicago** (owner request, Nov 20 2026), made in weekly batches of 7 that the owner approves once.

## Monetization (owner request, Nov 21 2026)
YouTube Shorts and TikTok are the money platforms; every episode must qualify on both and work as an Instagram Reel.
- Length **65–75 s, never under 61 s** (TikTok Creator Rewards only pays on videos over 1 minute). Fill with real, sourced detail, never padding.
- Original/licensed visuals, voice and music only; no copyrighted characters, logos or songs; nothing shocking or graphic.
- Hook in the first 1–3 s; burned-in captions; key text kept clear of the bottom (~last 400 px) and right edge (app UI); outro scene mirrors the hook so the video loops.
- Searchable YouTube title + description (sources, keywords, a few hashtags incl. #Shorts); TikTok/Reels caption with hook line + hashtags.
- Before each weekly batch, re-check the current TikTok Creator Rewards and YouTube Partner Program thresholds (they change) and tell the owner what the channel doesn't meet yet.

## Story rules
- Published in the last ~10 days, verified against at least 2 independent reputable sources (fetch them, don't trust roundups alone).
- Positive and non-political: wildlife, conservation, science, health/medicine, space, clean-energy data, community kindness, rescues, records, culture. Skip legislation, elections, politicians, wars, culture-war topics, and anything a government action is the main subject of.
- Not already in `EPISODES.md`. Mix categories across the week; prefer stories with something visual to animate (animals, vehicles, places, numbers).
- Every number, date and place in the script must appear in a source. When sources disagree, use the vaguer wording ("late October").

## Script
- 9–10 lines, **~870–1000 characters total (stay at or under 1000; Nov 28 2026 voiceovers cost 14 credits each)**, ~60–66 s of speech (+5.5 s of inserted pauses = 65–72 s; promo episodes add a 2.6 s end card, keep the total ≤75 s). Line 1 is a punchy hook (under 12 words). Last line is always: "Follow for a little good news every day."
- Jessica reads ~15.4 characters/second. After download, insert a 0.55 s pause between lines (and 0.6 s at the end) with ffmpeg, which lands the episode at 65–71 s. Shift STARTS accordingly; captions use the per-line durations.
- **Measured Dec 5 2026 (ep018-ep024):** Jessica actually ran ~13-14 chars/s and ~145 wpm after trimming, so 820-880 characters landed at 64.7-71.1 s with pauses (+2.6 s for promo cards). Aim ~850-900 characters; a 950+ character script would run past 75 s. If an episode lands just under 65 s, re-run `VO_PAUSE=0.63 python3 tools/vo.py epNNN` (longer gaps between lines) instead of buying a new voiceover. Every voiceover still cost 14 credits.
- **Measured Dec 12 2026 (ep025-ep031):** Jessica ran faster this week (153 wpm average, ~14.5 chars/s): two ~800-character scripts came back at ~52 s of speech and had to be re-voiced (+28 credits). Write 850-910 characters for every episode (promo ones included), then check `timing.json` before building: total must be >= 65 s without the card. Phonetic spellings in the VO lines only (captions keep the real spelling): "say whale" for sei, "Beppi Colombo", "Mee-oh", "M-P-O", "Poo Wua", "Seet-lahl-TEH-petl".
- Reusable characters/props per subject live in `tools/cast_*.py` (manta + lagoon, space/Gaia, cars + petrol pump, kiwi + NZ hills, health icons, cave + ivory figurines, outback + bilby/numbat/dingo; Dec 12 2026 added: `cast_whale` (sei whale, ocean sets, ships, Red List bar), `cast_mercury` (BepiColombo MPO/Mio, Mercury, Sun, flyby path, dish), `cast_deer` (white-tailed deer with UV glow, forest day/dusk/uv, UV lamp in hand), `cast_clinic` (clinic, female doctor `draw_doctor`, patient `draw_seated`/`draw_woman`, ultrasound, ice-ball tissue disc, doors, Brazil map), `cast_snake` (garter snake, specimen jars, cloud forest, name tag), `cast_elephant` (Asian elephant + calf, rangers, drone, crevice, Thailand map), `cast_solar` (panel characters, state shapes, podium + crown, odometer, share bar)). Render episodes one at a time (two `all` renders at once can run the 7 GB container out of memory; `scene N` + `join` recovers).
- **Measured Dec 19 2026 (ep032-ep038):** 1,101 words / 463.8 s of trimmed speech = 142 wpm (range 128-160); 866-926-character scripts ran 62-72 s of speech. Two reads (919 and 912 chars) ran long (77.6 s / 76.5 s with pauses): `VO_TEMPO=1.04 VO_PAUSE=0.45 python3 tools/vo.py epNNN` (pitch-preserving 4% speed-up, shorter gaps) brought them to 74.1 s / 73.1 s without buying a new read. Aim 860-900 characters; check timing.json before building. Every voiceover cost 14 credits.
- **Measured Dec 26 2026 (ep039-ep045):** 153 wpm (range 135-166); 869-916-character scripts landed at 65.6-73.3 s with pauses, no re-reads. 14 credits each (98 for the week).
- **Dec 26 2026 helpers:** `tools/rigkit.py` (`merged()` = one clean outline around a group of shapes, `folk()` = the series' people with two eyes, real hand targets and outfits, `cues()` = when a word is spoken inside its line, so cuts and stickers land on it), `epcommon.tag(..., until=, after=)` (stickers shrink away instead of vanishing), `grass_blades()`, `burst_confetti()`; casts `cast_hippo`, `cast_mosaic`, `cast_freggs`, `cast_bison`, `cast_debt`, `cast_bhutan`, `cast_wolf`; `tools/render_queue.sh` (render episodes one after another), `tools/rerender.sh` (only some scenes, then join), `tools/qa_montage.py` (packs the QA sheets into fewer images). Episode scripts live in `tools/scripts/epNNN.txt`.
- Shared helpers from Dec 19 2026: `tools/epcommon.py` (`st()` safe sticker, `mascot_track()`, `calendar()`, `sparkles()`, `draw_us()`), new casts `cast_shrew`, `cast_dog`, `cast_roman`, `cast_water`, `cast_food`, `cast_tablet`, `cast_wind`.
- Humor: a light, kind joke/pun/visual gag in roughly 2–3 of 7 episodes; never about real people or undercutting a serious story; never changes facts.
- Voiceover: `vidiq_voiceover_generate` with `voiceId` `cgSgspJ2msm6clMCkdW9` (Jessica, playful/bright/warm), passing `scriptLines` (one line per scene). It returns per-line `startSeconds`/`durationSeconds` and a joined `audioUrl` (~28 credits each).
- Download with `curl -sS -o vo.mp3 <audioUrl>` (assets.vidiq.com is allowlisted).

## Animation
- **Style (owner decision, Nov 21 2026):** every episode uses the flat-cartoon look of `tools/toon.py` + `tools/toon2.py` + `tools/epkit.py`. Do **not** use the hand-drawn Animation Studio engine for whole episodes; `films/ep005-electric-plane` was a one-off. Animation skills (animation-studio, code-animation-craft, sticklore, tweenkit) may inform technique, but the series keeps one look: same characters, palette and caption style.
- **Sound (owner approval, Nov 24 2026; replaces the old voice-only rule):** voiceover first and fully clear, plus a light original music bed and sparse soft sound effects, all synthesized in code by `tools/audio.py` (no samples, no copyrighted songs, no trending sounds).
  - Music: warm marimba-style plucks on a I-V-vi-IV loop (~104 BPM), soft sine pad, round bass, a very quiet shaker; ~20 LU under the voice (measured) and ducked ~5 dB more under speech; fades in 0.5 s and out at the end so the loop stays smooth.
  - SFX: `pop` (sticker reveals), `whoosh` (scene changes, auto), `boing` (humor gag only), `sparkle` (big reveal), `tick`, `chime` (promo end card). At most one every ~2.6 s (`audio.thin`), each ~15 dB under the voice. No booms, stingers, alarms, screams or harsh noises. An effect that illustrates a word lands just after the word.
  - The final mix is two-pass loudnorm to -14 LUFS, true peak -1.5 dB. `run2` writes the measured levels (voice/music/SFX LUFS, music vs voice, final LUFS/TP) to `out/epNNN/levels.json`; record `audio: music+sfx` in EPISODES.md.
- `tools/toon.py` is the toolkit (1080x1920, 30 fps, drawn at 2x): sky/road/bridge scenery, cars, side-view animals (`coyote`, `lion`, `bobcat`, `deer`, `fox`; add new species to `SPECIES` or new draw functions as needed), `sticker()` pop-in labels, `caption_chunks()`/`draw_caption()` burnt-in captions, confetti, sunbursts.
- From ep004 on, episodes use `tools/epkit.py`: define `LINES/STARTS/DURS/TOTAL` and one `sN(t, lt)` function per line, then `run(...)`. Commands: `python3 tools/epNNN_x.py stills <t...>`, `... all` (renders every scene on 2 cores, concats and muxes into `videos/`), `... join` (re-concat/mux after re-rendering single scenes with `... scene N`). `tools/contact.py out/epNNN` makes a contact sheet of the stills. `set_safe_captions()` (called by epkit) puts captions at y≈1470 and keeps them off the right edge.
- **Motion rules (owner feedback Nov 21 2026: "a bit janky")** — epkit adds a 0.3 s crossfade into every scene, a slow 3.5% camera push-in per scene, and draws captions last (they hold through the pauses between lines). In scene code:
  - No hard cuts inside a scene: use `xcut(t, lt, cut, shot_a, shot_b)` to crossfade between two shots.
  - Nothing may teleport: looping props (animals, bubbles, hearts, particles) must enter/leave off-screen or shrink/fade at the ends of their loop; one-shot moves use `ease_in_out(prog(...))`, not `% 1`.
  - Big cards/documents/photos ease in (`ease_out`, slide up 80–120 px, `paste_scaled(..., alpha=)`) instead of a full-size overshoot `pop`; reserve `pop` for stickers.
  - No full-screen flashes; no fast spinning hands/blades (keep anything rotating under ~1.5 turns/s so it doesn't strobe at 30 fps); no stepped animation (interpolate, don't index into a few pre-drawn frames).
  - Check with `python3 tools/jank.py` frame-difference scan: spikes should only be at scene crossfades and sticker pops.
- `tools/ep001_wildlife_crossing.py` is the original reference episode (ep004-ep010 use `epkit.run`).
- **From ep011 on (current workflow), use `epkit.run2`** (see `tools/ep011_bear_cub_burned_paws.py` as the template):
  1. Voiceover: `vidiq_voiceover_generate` with `scriptLines`; save its `result` as `out/epNNN/vo_result.json`; `python3 tools/vo.py epNNN` downloads each line, trims edge silence, inserts 0.55 s pauses (0.6 s at the end) and writes `out/epNNN/vo.wav` + `timing.json`.
  2. Scenes: one `sN(t, lt)` per line. Draw the world on the 2x canvas, then call `craft.camera()/cam_move()` for the shot (zoom 1.0-1.15 wide, 1.35-1.6 medium, 1.8-2.2 close) and `craft.hud(lambda im: sticker(...))` for stickers (drawn at 1x after the camera, so text never zooms). Use `craft.beats(t, lt, [(0, shotA), (3.2, shotB), ...])` for 2-3 visual beats per line: it crossfades 0.28 s between shots (no hard cuts). Helpers in `tools/craft.py`: `move()` (anticipation + overshoot), `pose_at()`, `face_at()` (expression swaps through a blink), `blink()`, `squash()`, `shake()`, `fg_blur()` (cached blurred foreground), `glow()`, `motes()`, seeded `rnd()`. Characters/props/sets in `tools/toon2.py` (bear, sloth + rope, paper wasp, walrus, woodhen, bacteria, cells, lab, park, arctic beach, market hall, train, store end card...). Every shot is a pure function of its clock.
  3. Captions: `run2` uses 3-word chunks with one highlighted key word (numbers first) at y≈1470; scene changes land 2 frames before their line (`LEAD`); the last 0.35 s blends back to frame 0 for a seamless loop.
  4. Checks: `python3 tools/epNNN.py sheet [times]` renders a labelled contact sheet of key frames (storyboard self-check: one read per still, shot sizes vary, hero pops, text inside the safe area). After the draft render: `python3 tools/checks.py grid <mp4> out/epNNN <t...>` (flipbook grids of action shots: anticipation/overshoot, something always moving) and `python3 tools/checks.py jank <mp4> out/epNNN` (jumps should only be at crossfades).
  5. Render + mix: `python3 tools/epNNN.py all` (2 workers; renders scenes, concats, mixes music+SFX with `audio.mix`, muxes into `videos/`). Re-render single scenes with `... scene N` then `... join`. Verify with ffprobe that audio and video lengths match and are 65-75 s.
- **Store promo (2 episodes a week, owner request Nov 24 2026; domain updated Nov 25):** pass `promo_card=promo_card_scene(hero_fn)` to `run2` to append the 2.6 s HappyTails Emporium end card (store name + happytailsemporium.store in the store palette, no discount in the video). Only on upbeat stories, never two days in a row unless the owner says otherwise. Captions get one promo line above the hashtags ending "link in bio" (never a URL); the YouTube description gets the clickable https://happytailsemporium.store line above the "Good News Toons:" sign-off; TikTok `brandOrganic: true` on those 2 posts only. Never invent discounts.
- Check before rendering: contact sheet + fixes; nothing important below y≈1550 or right of x≈850.
- **Continuity check (Dec 12 2026):** a named real person keeps one look in every shot (ep028's Dr. Sanvido is a woman: `draw_doctor(long_hair=True)` everywhere); hook sticker must be visible on frame 0 (`at=-0.3`); after the draft render, read `checks.py jank`'s "frames with ~no motion" count and add motes/pulses to any shot that holds still for 3+ s.

## Mascot (owner rule, Dec 14 2026; strengthened Dec 16 2026)
- EVERY episode includes the owner's recurring mascot (small orange sprout creature), drawn ONLY by `tools/pip.py`, a
  verbatim copy of the `pip-mascot` skill's pip.py (at the start of every run compare it with the skill and restore it
  verbatim if it differs; never redraw it or change its colours/shape).
- It is a silent, unnamed sidekick: never say or write its name in narration, on-screen text, captions, titles,
  descriptions or hashtags.
- `tools/mascot.py` composites it on every frame (after crossfades and the loop blend, before captions). Episodes pass
  `mascot=MASCOT` to `run2`, usually `epcommon.mascot_track(starts, total, mids=[...])`: wave on frame 0 + point at the
  hook, hop out; hop in for 1-2 mid-story beats (react/point/cheer); hop in on the follow line, cheer, then wave in the
  frame-0 spot so the loop is seamless. Entrances/exits are hops from the left edge; pose swaps dissolve through a blink.
- Home spot x=135, y=1392 (feet), scale 0.72: above the captions, out of the bottom 20% and the right edge.
- Before the final render check the contact sheet: mascot in the intro, a mid-story beat and the ending, matching
  `refs/characters/mascot.png`. Record `mascot: yes` in EPISODES.md.

## Reference images (owner rule, Dec 16 2026)
- `refs/characters/*.png` model sheets come from `python3 tools/refsheets.py` (re-run for changed/new cast modules).
- `refs/episodes/<ep>.md`: each real subject, the details the drawing must get right, and the reference pages.
- Open the sheets for everything in an episode before building it. No photo, trace or logo ever goes into a video.

## Quality review (owner rule, Dec 16 2026)
- Read `tools/QA.md` first. After the final mux: `python3 tools/qa_frames.py <mp4> out/<ep> <ep module>`; view every
  overview/events grid; read report.txt (A/V length, blackdetect, freezedetect, jumps); fix, re-render, repeat until clean.
  Record `review: pass (fixed: ...)` per episode and add new kinds of break to tools/QA.md.

## Upload and post
1. Commit the MP4 to `videos/` and push to `main`.
2. `vidiq_video_upload` with `url` = `https://github.com/good-news-toons-videos/good-news-toons-videos/raw/main/videos/<file>.mp4` → `uploadId`.
3. `vidiq_social_post_draft_create`, one draft per episode, media = that upload, `publishAt` = its day at 17:00 America/Chicago (ISO with offset, e.g. `2026-11-22T17:00:00-06:00`), destinations:
   - TIKTOK `_000Bz163-0TCukr5lR24t3h7Onesu5dxJ3J`: `privacyLevel: PUBLIC_TO_EVERYONE`, `allowComment: true`, `musicUsageConfirmed: true` (owner accepted TikTok's Music Usage Confirmation on 2026-11-19), `isAiGenerated: true`.
   - INSTAGRAM `29773976395540909`.
   - YOUTUBE `UCxV4_7zzir5qoXp3GQBqm0w`: `privacyStatus: public`, title ≤ 100 chars ending in `#shorts`, a fitting `categoryId` (15 Pets & Animals, 28 Science & Technology, 26 Howto & Style, 22 People & Blogs), 5–8 tags, and a description with the story, every source as a full link, and the line "Animated with AI."
   - Shared caption (TikTok/Instagram): 2–3 short lines + "Sources: <outlet names>" + 4–5 hashtags including #goodnews (Instagram caps at 5). Run it through the instagram-agent humanizer/detector and `caption.py` (fix every FAIL) before drafting. YouTube description ends with the "Good News Toons:" sign-off and hashtags incl. #Shorts.
4. **Do not publish without the owner's approval** of the drafts. After approval, call `vidiq_social_post_publish` for each draft (with a `publishAt` this schedules it). If YouTube asks for verification, show the owner the link and wait.
5. Append each episode to `EPISODES.md` and push.
