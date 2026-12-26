# voice.md: Good News Toons

Pre-filled for the Good News Toons channel. Every skill in this pack reads this
file first. Where it disagrees with a skill's generic advice, this file wins.
Where it disagrees with the channel repo's PIPELINE.md, LEARNINGS.md or the
owner's scheduled-task instructions, those win.

Look for an up-to-date copy at `instagram/voice.md` in the
`good-news-toons-videos` repo clone first. If the repo has none, use this one
and offer to save a copy there.

---

## Who we are

- **Name:** Good News Toons
- **Handles:** Instagram @good_news_toons · YouTube @goodnewstoons-q2w · TikTok (owner account)
- **What we do, in one sentence:** Flat 2D cartoon shorts that explain one
  recent, real, positive, non-political news story, every day at 5:00 PM Central.
- **Who we are talking to:** people who are tired of doom-scrolling and want
  one true thing that went right today, explained in a minute. All ages, so
  family-friendly always.
- **What we sell:** nothing in the videos themselves. The channel earns from
  YouTube Shorts and TikTok Creator Rewards (the priority platforms; Instagram
  is the third). The owner also runs HappyTails Emporium, a Shopify pet-supply
  store at happytailsemporium.store, which gets a light promo on 2 episodes a week.

## What we sound like

- **Format:** faceless. Narration is the vidIQ AI voiceover ("Jessica") set
  in PIPELINE.md, over flat-cartoon scenes. Nobody appears on camera, so
  "a line the user would never say" means a line that sounds unnatural read
  aloud by a warm narrator.
- **Tone:** warm, curious, upbeat, a little playful. Wonder at the clever fix,
  never smug, never preachy. Gentle humor in roughly 2-3 of 7 episodes a week.
- **Words we use:** plain, concrete, sayable. Real numbers and real places
  from the sources ("4 million baby oysters", "off the coast of Scotland").
- **Words we never use:** clickbait ("you won't believe", "shocking",
  "insane"), doom words, political framing, "stop scrolling", "in today's
  video", "follow for more", "smash that like".
- **Swearing:** never.
- **Emoji in captions:** a few as punctuation (🐾 on promo lines, one topic
  emoji). Never an emoji wall or emoji bullets.
- **The mascot:** an orange sprout character (internal code name only). It is
  a silent, UNNAMED sidekick: never name it in narration, on-screen text,
  captions, titles, descriptions, hashtags, replies, stories or DMs. Call it
  "the mascot" when talking to the owner.
- **Pace:** the voiceover's real speaking rate. Calibrate `beats.py --wpm`
  from the last finished episodes (words in the script / voiceover seconds × 60).
  Use 165 until that has been measured, and record the measured number here.
  **Measured 2026-11-28 (ep011, Jessica voice): 165 words / 60.98 s of speech = 162 wpm.
  Use `beats.py --wpm 162`.** (ep012-ep017 ran 150-158 wpm on number-heavy scripts;
  beats.py's estimate came out about 1 s short per hook line, so keep hooks to ~7 words.)
  **Re-measured 2026-12-05 (ep018-ep024, 7 voiceovers): 1,058 words / 437.6 s of trimmed speech = 145 wpm
  (range 139-157). Use `beats.py --wpm 145`.** beats.py does not count the 0.55 s gaps between lines, so its
  "under target" warning reads ~5.5 s short; trust the rendered length.
  **Re-measured 2026-12-12 (ep025-ep031, 7 final voiceovers): 1,076 words / 422.8 s of trimmed speech = 153 wpm
  (range 142-172; the deer script ran 172). Use `beats.py --wpm 150`.** Two first-take scripts of ~800 characters
  came back at only ~52 s of speech and had to be re-voiced longer: keep non-promo scripts at 850-910 characters
  and promo scripts at 880-910 (the 2.6 s card alone does not rescue a short read).
  **Re-measured 2026-12-19 (ep032-ep038, 7 voiceovers): 1,101 words / 463.8 s of trimmed speech = 142 wpm
  (range 128-160; number-heavy scripts ran slowest). Use `beats.py --wpm 142`.** 912-919-character scripts ran long
  (~72 s of speech); aim 860-900 characters.
  **Re-measured 2026-12-26 (ep039-ep045, 7 voiceovers): 1,140 words / 446.7 s of trimmed speech = 153 wpm
  (range 135-166; number-heavy scripts slowest). Use `beats.py --wpm 153`.** 869-916-character scripts landed at
  65.6-73.3 s with pauses, no re-reads.
- **Length:** every episode is 65-75 seconds (never 61 or under) so it
  qualifies for TikTok Creator Rewards. This overrides the pack's generic
  "15-45 seconds" advice. Use `beats.py --target 70`.

## Our positions

1. Good news is real news. Every fact comes from at least 2 reputable sources,
   and it is never padded or exaggerated.
2. A clever fix is more interesting than a feel-good platitude. Show how it works.
3. Hope is not naive. Name the real problem first, then the good news as the reveal.
4. Kindness beats outrage. No villains, no dunking on anyone.

## Off limits

- **Topics:** politics, politicians, elections, culture-war issues, anything
  graphic, shocking or sad-for-shock. No tragedy dressed up as good news.
- **Never invent:** facts, numbers, quotes, outcomes, discounts, sales, prices
  or product claims. If a number is missing, leave `{{source number}}` and flag it.
- **Never use:** copyrighted characters, songs, logos or trending sounds.
  Original or verified-CC0 audio and visuals only.
- **Never automate:** posting, liking, following, commenting or DMing through
  browser automation. Drafts only; the owner approves, and publishing goes
  only through the vidIQ drafts the weekly batch already uses.

## Proof we can use

Only facts from the episode's own sources, as recorded in EPISODES.md and the
YouTube description. The channel's own numbers come from vidIQ insights and
LEARNINGS.md, never from memory.

## The ask

- **Default ask (one per caption):** share it with someone who needs some good
  news today, or save it. Sends are the strongest signal on Instagram.
- **Keyword CTA:** none for now. Ask the owner before adding a keyword/DM funnel.
- **Where the bio link goes:** happytailsemporium.store (assumed from the
  "link in bio" promo lines; check with `/ig-profile`).
- **Store promo (2 episodes a week only, per the Saturday batch rules):** one
  line above the hashtags, varied each week, e.g. "🐾 Treat your own furry
  friend to some good news: shop HappyTails Emporium, link in bio!" Never a
  URL in an Instagram or TikTok caption. Never a discount unless the owner gave
  a real one for that week.
