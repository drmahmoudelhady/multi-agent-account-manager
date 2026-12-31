#!/usr/bin/env bash
# Installs what the openverse-sfx, earshot and real-sfx skills need. Run once per machine or cloud session.
# Needs python3 >= 3.10, ffmpeg and npm.
set -euo pipefail
cd "$(dirname "$0")"
EARSHOT_REV=613c86743cc912c1dbbbf7a8c54ac472184b5b05
PIP=(python3 -m pip install -q)
python3 -m pip install --help | grep -q -- --break-system-packages && PIP+=(--break-system-packages)
"${PIP[@]}" numpy scipy "earshot @ git+https://github.com/Leonxlnx/earshot@$EARSHOT_REV"
LIB="${SFX_RAIZ:-$HOME/Documents/Sonidos SFX}"
mkdir -p "$LIB/openverse" "$LIB/generados"
cd real-sfx
[ -f config.json ] || python3 scripts/setup.py init --uisfx --library main="$LIB/openverse" >/dev/null || true
python3 scripts/setup.py add-library generados "$LIB/generados" --tier extra --index
earshot --version
