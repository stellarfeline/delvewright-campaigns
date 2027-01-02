#!/usr/bin/env bash
# A delvec that lays the fight over every build it makes, for a tool that builds the campaign itself:
#   playtest-server.sh up <this campaign> --stage-anyway <reason> --delvec <this file> ...
# The real one is $COMBAT_DELVEC, or else the delvec on PATH; every argument goes to it as it stands.
set -euo pipefail
here="${COMBAT_DESIGN:-$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)}"
"${COMBAT_DELVEC:-delvec}" "$@"
[ "${1:-}" = build ] || exit 0
out=
while [ $# -gt 0 ]; do
  case "$1" in
    -o|--out) out="${2:-}";;
    --out=*) out="${1#--out=}";;
  esac
  shift
done
[ -n "$out" ] || { echo "the fight was not laid over the build: no -o in its arguments" >&2; exit 1; }
exec python3 -B "$here/lay_over.py" "$out"
