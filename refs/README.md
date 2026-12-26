# Reference images and model sheets (owner rule, Dec 16 2026)

- `characters/` - model sheets rendered **from the drawing code itself** on #FFF7EC by `python3 tools/refsheets.py`
  (re-run it for any cast module whose drawing code changes, and add new characters/props to `SHEETS()` in the same run).
- `episodes/<ep>.md` - per-episode real-world subjects, the details the drawing must get right, and the reference pages used.
  Reference photos are for drawing accuracy only: no photo, trace or logo ever goes into a video. Image files are committed
  here only when public domain / CC0 / CC-BY (credited in the .md); otherwise links + notes only.

Shared palette: cream #FFF7EC, orange #FF8A3D, green #3DBE6E, ink #2B1D14, pink #FF5C7A, yellow (C["yellow"]) #FFD23F-ish,
caption white #FFFFFF with ink outline.

| sheet | drawn by | palette / notes |
|---|---|---|
| mascot.png | `tools/pip.py` `pip_svg()` via `tools/mascot.py` (sheet: `mascot.model_sheet`) | body #FF8A3D, belly #FFE3C4, sprout #3DBE6E, cheeks #FF5C7A, ink #2B1D14, outline 5. Expressions: happy, excited, surprised, thinking, wink, sad, talk; poses: rest, wave, point, cheer, shrug; flipped views. Never named on screen. |
| shrew.png | `cast_shrew.draw_shrew`, `draw_nickel`, `draw_skull`, `draw_ct`, `draw_trap` | back #7A5C48, back_d #604636, belly #D6C4B0, nose #F09696, feet #ECAAA0, nickel #CED2D8 |
| dog.png | `cast_dog.draw_dog` (breeds giant/small/mixed), `draw_survey`, `draw_doghouse_home` | giant #96A0B0, small #B06038, mixed #ECD6B0 + patch #966440; 4 legs, 1 tail each |
| roman.png | `cast_roman.draw_roman`, `draw_hubble`, `draw_nebula`, `draw_coronagraph` | silver #E2E6F0, cells #3A56AA, gold #F0BA46 |
| water.png | `cast_water.draw_droplet`, `draw_tap`, `draw_toilet`, `draw_soap`, `draw_globe`, `draw_india`, `draw_pie` | water #5AB4FF, porcelain #FAFCFF, soap #FFBED2 |
| food.png | `cast_food.draw_warehouse`, `draw_truck`, `draw_crate`, `draw_can`, `draw_bowl`, `draw_plate`, `draw_palm` | crate #D6A064, truck stripe #3DBE6E, cab #FFC446 |
| tablet.png | `cast_tablet.draw_tablet`, `draw_shard`, `draw_stylus_hand`, `draw_museum_shelf`, `draw_puzzle_box`, `draw_laptop`, `draw_progress` | clay #CEA070, clay_d #AA7C54, clay_l #E2BA8C |
| wind.png | `cast_wind.draw_turbine` (3 blades, < 1.5 turns/s), `draw_plant`, `draw_germany` | tower #F4F6FA, transition piece #FFCE3C |
| folk.png | `rigkit.folk` (people: plain, lab coat, robe, gho; hair short/long/bun/curly/beard/bald; hat) | default skin #F0BE96, shirt #FF7850, trousers #3C466E |
| hippo.png | `cast_hippo.draw_hippo` (adult, `baby=True`, `bow=`), `draw_crate` | back #70667A, belly #CEAAB0, muzzle #968292, ear #ECA0AA |
| bison.png | `cast_bison.draw_bison`, `draw_wildbee` (ascheri / sparsus), `draw_pinbee`, `draw_flower`, `draw_manitoba` | rear #A67046, mane #5C3C2A, dark #462E22; bees #423C4E / #2C2A34 |
| wolf.png | `cast_wolf.draw_wolf` (`three=True` = Ruda, `three=False` = Cecilia), `draw_brazil`, `draw_camera_trap` | coat #E2803E, socks #342A2E, mane #30262A, white #FCF6EC |
| freggs.png | `cast_freggs.draw_fregg`, `draw_bigstar`, `draw_babystar`, `draw_swan`, `draw_nest` | cloud #624070, rim #FF544A / #FF9678 |
| mosaic.png | `cast_mosaic.paste_floor`, `macro`, `draw_brush`, `draw_column`, `draw_couch` | ground #3A3E4E, off-white #F4EEDE, red #BE4C3A, yellow #E8B854, grey #787E8E |
| debt.png | `cast_debt.draw_dollar`, `draw_bill`, `draw_church`, `draw_mailbox`, `letter`, `draw_goal` | gold #FFCE48, paper #FFFCF4, red #E8505C, brick #CE6852 |
| bhutan.png | `cast_bhutan.draw_dzong`, `draw_house_b`, `draw_mosquito`, `draw_bhutan`; `folk` presets GHO, KIRA, HW | wall #FCF8F0, band #B23E36, gold #FAC850, mosquito #706084 |
| toon2.png | `toon2` bear, sloth, wasp, walrus, woodhen, bacterium, market hall | see toon2.py constants |
| cars.png / cave.png / clinic.png / deer.png / elephant.png / health.png / kiwi.png / manta.png / mercury.png / outback.png / snake.png / solar.png / space.png / whale.png | the matching `tools/cast_*.py` | see each module's colour constants |
| toon.png | `toon.py` classics: draw_animal (coyote, fox), draw_rhino, draw_turtle, draw_monkey, draw_person, draw_oyster | |
