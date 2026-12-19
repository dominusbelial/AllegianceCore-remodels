#!/usr/bin/env bash
# Run from the batch root. One optional stem per argument.
set -euo pipefail
mkdir -p work/renders
sculta="$HOME/.local/bin/sculta"
if [ "$#" = 0 ]; then set -- dn_ptminemp dn_ptminpak dn_ptminprx heavyexp proxexpl dn_ptlasbls acs03 acs04; fi
for m in "$@"; do
    src=work/$m.sculta
    case "$m" in dn_ptmin*) src=work/dn_ptminemp.sculta ;; esac
    "$sculta" eval --strict --scene --out work/"$m".glb --render work/renders/"$m".png --view iso --size 1400 "$src" >work/build_"$m".txt 2>&1 || { tail work/build_"$m".txt; exit 1; }
    "$sculta" lint "$src" >work/lint_"$m".txt 2>&1 || { head work/lint_"$m".txt; exit 1; }
    grep -E 'LINT|WARN|ERROR' work/lint_"$m".txt | grep -v PART_INTERSECTION | head -10 || true
    kind=probe
    case "$m" in dn_ptmin*) kind=pickup ;; esac
    /snap/blender/current/blender -b -noaudio --factory-startup -P ../../tools/remodel-check/check.py -- --native ref/"$m".glb --side ref/"$m".glbside.json --remodel work/"$m".glb --kind "$kind" --json work/check_"$m".json >work/check_"$m".txt 2>&1
    grep REMODEL-CHECK work/check_"$m".txt
done
