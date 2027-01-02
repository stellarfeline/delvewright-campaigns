#!/usr/bin/env bash
# A delvec that lays the fight over every build it makes; the field's own (`../../combat-step1/design/delvec-with-the-fight.sh`, $COMBAT_DELVEC is the real one), told to lay over this level.
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
COMBAT_DESIGN="$here" exec bash "$here/../../combat-step1/design/delvec-with-the-fight.sh" "$@"
