#!/usr/bin/env bash
# Run from any directory. Leave the release files untouched.
set -euo pipefail
cd "$(dirname "$0")/.."
out=$(mktemp -d /tmp/pickups-e2.XXXXXXXX)
trap 'rm -rf -- "$out"' EXIT
sculta="$HOME/.local/bin/sculta"
for model in acs29 acs36 acs38 solarinv acs48 dn_ptaft{crs,hpr,hvy,ion,lgt,rev} acs14
do
    source_file=work/$model.sculta
    kind=pickup
    case "$model" in
        dn_ptaft*) source_file=work/dn_ptaftcrs.sculta ;;
        acs14) kind=prize ;;
    esac
    "$sculta" eval --strict --scene --out "$out/$model.glb" "$source_file" >"$out/eval"
    cmp "$out/$model.glb" "work/$model.glb"
    "$sculta" lint "$source_file" >"$out/lint" 2>&1
    if grep -E '^(- \[|WARN:|ERR:)' "$out/lint" | grep -vF '[WARN|PART_INTERSECTION]'
    then
        exit 1
    fi
    /snap/blender/current/blender -b -noaudio --factory-startup \
        -P ../../tools/remodel-check/check.py -- \
        --native "ref/$model.glb" --side "ref/$model.glbside.json" \
        --remodel "$out/$model.glb" --kind "$kind" --json "$out/$model.json" >"$out/log" 2>&1
    grep '^REMODEL-CHECK .* checks,' "$out/log"
    python3 - "$out/$model.json" "work/check_$model.json" <<'PY'
import json, sys
actual, saved = [json.load(open(path)) for path in sys.argv[1:]]
if actual['fail'] or actual['warn'] or actual['results'] != saved['results']:
    sys.exit(f"Review checker results for {saved['remodel']}")
PY
done
