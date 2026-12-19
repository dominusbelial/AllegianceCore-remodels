#!/usr/bin/env bash
# Produce comparison views once per byte-distinct GLB, then lay out all sheets.
set -euo pipefail
for m in acs03 acs04 dn_ptminemp heavyexp dn_ptlasbls; do
    /snap/blender/current/blender -b -noaudio --factory-startup -P work/render.py -- "$m"
done
for m in proxexpl dn_ptminpak dn_ptminprx; do
    ref=dn_ptminemp
    if [[ $m == proxexpl ]]; then ref=heavyexp; fi
    cmp "work/$m.glb" "work/$ref.glb"
    for view in iso iso_rear top right; do
        cp "work/renders/${ref}_$view.png" "work/renders/${m}_$view.png"
    done
done
python3 work/sheets.py
