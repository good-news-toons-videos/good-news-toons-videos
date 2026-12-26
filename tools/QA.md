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
| 2026-12-26 ep040-ep045 | a sticker vanished in one frame when the shot switched to the next one | `tag(A) if lt < x else tag(B)` | **fixed in epcommon.tag**: pass `until=x` on A (it shrinks away over 0.15 s) and `after=x` on B |
| 2026-12-26 ep039-ep045 | after a partial re-render, the cut into the NEXT scene still showed ~8 frames of the old version | scene clip N opens with a crossfade from scene N-1 | **fixed in rerender.sh**: always re-renders the following scene too (and the last one when scene 0 changes) |
| 2026-12-26 ep045 | transport crate door/walls hid the wolf; "SO. MUCH. LEG." sticker over his ears | tall animal scaled too big for the shot | tall subjects: keep the head below y~620 at the shot's zoom; door slides fully out of frame |
| 2026-12-26 ep043 | thermometer top behind the second sticker; letter poked out below its envelope | prop height set for one sticker | props top out below y~600 when two stickers stack; clip the letter to the envelope |
| 2026-12-26 ep044 | mosquito's suitcase over the mascot; bars and window under stickers | paths and heights chosen without the mascot's corner | keep x<330, y>1200 free while the mascot is on; bars <= 520 px tall |
| 2026-12-26 ep039 | "Me time" sign covered the hippo; house door hidden | all three centred on x=640 | sign left, subject right |
| 2026-12-26 ep040 | brush sat half off the right edge after the sweep, then cut out | brush position stopped at the edge of the frame | extra travel over the last 15% so it leaves the frame before it stops being drawn |
| 2026-12-26 ep041 | swan's head went behind its own sticker while it sat down | start pose too high | keep moving heads below y~480 at the shot's zoom |
| 2026-12-26 ep041 | frEGG dissolve showed plain circles instead of the character | the gas was faked with ellipses | cross-dissolve two full drawings (before / after) and add drifting puffs on top |
| 2026-12-26 ep039 | grey halo around glows | `craft.glow` layer was transparent BLACK, so the blur darkened its edge | **fixed in craft.glow**: transparent layer in the glow's own colour |
| 2026-12-26 ep039-ep041 | held shots froze after the camera's last key | `cam_move` stopped at the last key | **fixed in craft.cam_move**: slow drift continues after the last key |
| 2026-12-26 ep041 | three long words in one caption chunk made the text tiny | chunks were cut by word count only | **fixed in toon.caption_chunks**: max ~21 characters per chunk |
| 2026-12-26 ep042/ep045 | foreground grass ended in one flat line under the captions | every blade rooted at the same y | `epcommon.grass_blades` (staggered roots, far blades first) |
| 2026-12-26 ep039 | long month names ran past the calendar header | fixed font size | **fixed in epcommon.calendar**: header text shrinks to fit |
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
