# QA log: animation breaks found, their cause and the fix (owner rule, Dec 16 2026)

Read this before building. Every final MP4 goes through `python3 tools/qa_frames.py <mp4> out/<ep> <ep module>`:
open and view every `out/<ep>/qa/overview_*.jpg` and `events_*.jpg`, read `report.txt` (A/V lengths, blackdetect,
freezedetect, biggest non-event jumps), fix in code (shared helper first), re-render, run it again until clean.

## How to read the report
- "biggest frame jumps away from known events": numbers of 4-6 at a time a few seconds into a line are usually
  `craft.beats` cross-dissolves (sub-shot cuts); check them in the overview, anything else is a pop.
- freezedetect (n=0.002, d=0.6) flags holds where only small things move. Under ~0.9 s at a line end is the pause between
  lines (camera push + motes keep it alive); 1 s or more inside a line = add motion (motes, bob, a travelling prop).

## Breaks found (newest first)

| date / ep | break | cause | fix |
|---|---|---|---|
| 2026-12-19 ep034/ep036 | hearts invisible (porch scene, family scene, US map, warehouse + truck signs) | `toon.draw_heart(d, x, y, s)` takes a **pixel radius**, not a scale; 0.25-1.0 drew ~1 px | pass a radius in px (20-60); noted in cast_food |
| 2026-12-19 ep036 | hook frame 0 had no subject (truck still off screen) | truck entered from x=1250 | start moves already inside the frame on frame 0 (playbook: subject in motion on frame 0) |
| 2026-12-19 ep036 | gift pile / food-bank grid items popped in at full size | drawn as soon as their index was reached | scale each new item with `pop(prog(...))` |
| 2026-12-19 ep036 | counter showed "$0 BILLION" on its first frame | counter started at 0 | start counters at a sensible first value (or keep the sticker until the count is under way) |
| 2026-12-19 ep037 | stylus hand snapped to the next wedge every 0.25 s | position indexed by `int(lt*4)` | press, then ease the hand to the next wedge (interpolate between keyed positions, never index) |
| 2026-12-19 ep037 | "!?" text cut by the right edge | drawn at x=820 with a 200 px font, then camera zoom | keep text and props centred left of x~760 before zoom |
| 2026-12-19 ep034 | props floating next to a hand (glass, flask) | prop placed by eye | place at `cast_snake.hand_pos(...)` and draw fingers over it |
| 2026-12-19 ep034 | map + stickers cut at the right edge; a figure drawn behind the map | map 900 px wide at zoom 1.16; figure under the map | map width <= 780 at zoom <= 1.1; figures beside, not under, big cards |
| 2026-12-19 ep033 | clock minute hand strobing | 4 turns of the minute hand in 2.2 s (> 1.5 turns/s) | spread over 3.3 s (PIPELINE rule: < ~1.5 turns/s) |
| 2026-12-19 ep033 | coronagraph "reveal" showed almost nothing | neighbour stars 7 px | 13-16 px, twinkling |
| 2026-12-19 ep032 | loop seam: last frame still ~10% of the follow/promo card, popped to frame 0 | `epkit` loop blend reached 100% only at t=total, one frame after the last frame | **fixed in epkit**: blend reaches frame 0 on the last frame |
| 2026-12-19 ep032 | drifting motes jumped from one side of their area to the other | `craft.motes` wrapped positions with `%` | **fixed in craft.motes**: specks shrink to nothing at the wrap edges |
| 2026-12-19 ep032 | calendar cards and labels clipped by the right edge | cards centred at x=780-820 | card centres <= x 700 (or left side); labels on the left |
| 2026-12-19 ep032 | measuring line longer than the subject | line length typed by hand | compute measurements from the drawing's own geometry |
| 2026-12-19 ep032 | sticker covering a calendar card | both near y~600 | stickers at y 330/490, cards >= y 700 |
| 2026-12-19 all | mascot ghosting in cross-dissolves / restarting at cuts | (prevented) | mascot is composited once per frame by `tools/mascot.py` after crossfades + loop blend, on the episode clock |

## Standing checks
- Mascot in intro, at least one mid-story beat and the ending; hop in/out (never appears/vanishes); pose swaps dissolve
  over 4 frames through a blink; never over captions (y~1420-1520), the bottom 20% or the right edge.
- Promo card stickers are centred at x=555 (clear of the mascot's corner).
- Anything rotating < 1.5 turns/s (turbine rotors 0.18-0.3 turns/s).
