set -uo pipefail
rm -rf .ladder; mkdir -p .ladder
git clone -q --branch delvec--v1.19.2 --depth 1 https://github.com/stellarfeline/delvewright.git .ladder/engine || exit 90
git -C .ladder/engine rev-parse HEAD
python3 -c 'import tomllib;print(tomllib.load(open("versions.toml","rb"))["engine"]["ref"])'
out=$(python3 .ladder/engine/.claude/skills/delvewright/skills/new-delve/scripts/fetch-delvec.py --pin versions.toml --engine .ladder/engine --into "$PWD/.ladder/bin") || exit 91
echo "$out"
bin=$(sed -n 's/^fetch-delvec: ok.* at //p' <<<"$out")
"$bin" --version
start=$(date +%s)
"$bin" build "$PWD/campaigns/foot-of-the-mountain" -o "$PWD/.ladder/engine/validation/delve-output" --prefabs "$PWD/prefabs" --cold > .ladder/build.log 2>&1
st=$?
tail -40 .ladder/build.log | cut -c1-300
echo "BUILD exit=$st wall=$(( $(date +%s)-start ))s host=$(hostname)"
[ $st -eq 0 ] || exit $st
cd .ladder/engine
export EULA=TRUE COMPOSE_PROJECT=dw-tb2-1192 PACKTEST_CONTAINER=dw-tb2-1192-packtest DELVEWRIGHT_RUN_TIMEOUT_MS=10800000
C="docker compose -p $COMPOSE_PROJECT -f validation/compose.yaml"
start=$(date +%s)
$C --profile packtest up --build --abort-on-container-exit --exit-code-from packtest > ../packtest.log 2>&1
st=$?
$C --profile packtest logs --no-color --no-log-prefix packtest 2>/dev/null | grep -v '\[++' > ../packtest-clean.log
$C --profile packtest down -v --remove-orphans >/dev/null 2>&1
grep -v '\[++' ../packtest.log | tail -40 | cut -c1-300
echo "PACKTEST exit=$st wall=$(( $(date +%s)-start ))s host=$(hostname)"
[ $st -eq 0 ] || exit $st
mkdir -p validation/run-out
start=$(date +%s)
$C --profile validate up --build --abort-on-container-exit --exit-code-from bot > ../bot.log 2>&1
st=$?
$C --profile validate logs --no-color --no-log-prefix server > ../server.log 2>&1
$C --profile validate down -v --remove-orphans >/dev/null 2>&1
tail -40 ../bot.log | cut -c1-300
echo "BOT exit=$st wall=$(( $(date +%s)-start ))s host=$(hostname)"
echo "server ERROR lines: $(grep -cE '\[[^]]*/ERROR\]' ../server.log)"
exit $st
