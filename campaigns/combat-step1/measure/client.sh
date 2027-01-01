#!/usr/bin/env bash
# client.sh <port> [name]: the real 1.21.11 client, drawn in software on a screen nobody sees, joined to 127.0.0.1:<port>. Its container's id is left in <home>/ccid.
set -eu
cd "${HOME_DIR:-$HOME/dw/combat-step1}"
[ -f ccid ] && docker rm -f "$(cat ccid)" >/dev/null 2>&1 || true
mkdir -p shots cl/run/resourcepacks; cp out/resourcepack.zip cl/run/resourcepacks/pack.zip
cat > cl/run/options.txt <<'O'
version:4671
resourcePacks:["vanilla","file/pack.zip"]
onboardAccessibility:false
skipMultiplayerWarning:true
joinedFirstServer:true
tutorialStep:none
pauseOnLostFocus:false
renderDistance:5
simulationDistance:5
guiScale:2
maxFps:60
enableVsync:false
fov:0.0
graphicsMode:0
renderClouds:"false"
soundCategory_master:0.0
narrator:0
bobView:false
rawMouseInput:false
O
cat > cl/go.sh <<'G'
cd /k/cl/run
Xvfb :9 -screen 0 854x480x24 >/dev/null 2>&1 &
export DISPLAY=:9 LIBGL_ALWAYS_SOFTWARE=1 GALLIUM_DRIVER=llvmpipe HOME=/k/cl/run
sleep 1
exec java -Xmx3g -Djava.library.path=/tmp/n -cp "$(ls /k/cl/lib/*.jar | tr '\n' ':')/k/cl/client.jar" net.minecraft.client.main.Main --username $2 --version 1.21.11 --gameDir /k/cl/run --assetsDir /k/cl/assets --assetIndex 29 --uuid 00000000000000000000000000000001 --accessToken 0 --userType legacy --width 854 --height 480 --quickPlayMultiplayer 127.0.0.1:$1
G
docker run -d --network host --user "$(id -u):$(id -g)" -v "$PWD:/k" --entrypoint bash dw-knight-client /k/cl/go.sh "$1" "${2:-Cam}" > ccid
for i in $(seq 60); do sleep 2; docker logs "$(cat ccid)" 2>&1 | grep -q "Loaded.*advancements\|\[CHAT\]" && break; done; sleep 3
docker logs "$(cat ccid)" 2>&1 | grep -iE "model|texture|pack|WARN|ERROR" | head -12 | cut -c1-220
