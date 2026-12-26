#!/bin/bash
# re-render only some scenes of an episode, two at a time, then join + mix: tools/rerender.sh ep041_x 2 3 5
# Scene clip N opens with a crossfade FROM scene N-1 (and the last clip loops back to scene 0), so the scene after
# each changed one is always re-rendered too. Skipping it leaves 8 frames of the old version at the cut (Dec 26 2026).
cd "$(dirname "$0")"; m=$1; shift
n=$(python3 -c "import re;s=open('$m.py').read();print(len(re.search(r'SCENES = \[(.*?)\]',s,re.S).group(1).split(',')))")
all=$(for s in "$@"; do echo $s; [ $((s+1)) -lt $n ] && echo $((s+1)); [ $s = 0 ] && echo $((n-1)); done | sort -nu)
a=(); b=(); i=0; for s in $all; do if ((i++ % 2)); then b+=($s); else a+=($s); fi; done; echo "$m scenes: ${a[@]} | ${b[@]}"
python3 $m.py scene "${a[@]}" & [ ${#b[@]} -gt 0 ] && python3 $m.py scene "${b[@]}"; wait; python3 $m.py join
