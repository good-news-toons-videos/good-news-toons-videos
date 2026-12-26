#!/bin/bash
# render episodes one after another (two at once can exhaust the container): tools/render_queue.sh ep042_x ep043_y ...
cd "$(dirname "$0")"
for m in "$@"; do ep=${m%%_*}; python3 $m.py all > ../out/r_$ep.log 2>&1; echo "$ep done $(date +%T)" >> ../out/queue.log; done
