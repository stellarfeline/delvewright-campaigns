// Each of his attacks, one at a time, against one answer: node drill.mjs PORT RCON none 0 [delay=ms] what=roll|shield|stand|back attacks=cut,... ways=left,right,back,forward at=-4,-2,0 tries=1 dist=3
// `at`: the tick, before the first tick at which he can touch, in which the key reaches the server. The knight is set down `dist` away, looking at the player, and told to begin.
import { createRequire } from 'module'
import fs from 'fs'
import { bot, R, me, sc, roll, shield, K, key, keys, walk, sleep, findRider, stop } from './bot.mjs'
const O = Object.assign({ what: 'roll', attacks: '', ways: 'left,right,back,forward', at: '2', tries: 1, dist: '', delay: 0 }, Object.fromEntries(process.argv.slice(6).map(x => x.split('='))))
const { states, signs } = JSON.parse(fs.readFileSync(new URL('./signs.json', import.meta.url))), D = +O.delay, NS = 'combat-step2', now = () => performance.now()
const SPOT = '237.5 64 170.5', ROOT = '@e[type=minecraft:marker,tag=kd_root,limit=1]', FOOT = ['foot_cut', 'foot_backcut', 'whirl', 'bash', 'chain', 'heavy', 'leap']
const AWAY = { kick: [2.6, 180], butt: [2.4, 110], shoulder: [2, 95], charge_wind: [20, 0], cut: [3, 35], backcut: [3, 0], sweep: [3.2, 35], cleave: [3.2, 35], back: [3, 35], rear: [3.5, 0], leap: [7, 0] }
const require = createRequire('/app/'), { Vec3 } = require('vec3'), face = () => bot.lookAt(new Vec3(...SPOT.split(' ').map(Number)).offset(0, 1.5, 0), true)     // he is set down here, and his rider's body is not there yet
const num = (w, o = 'kd') => R.num(w, o)
await R.cmd('gamerule minecraft:immediate_respawn true'); await findRider()
const hits = async () => { let n = 0; for (const k of (await R.cmd('scoreboard players list')).match(/#hit_\w+/g) ?? []) n += await num(k); return n }
const helds = async () => { let n = 0; for (const k of (await R.cmd('scoreboard players list')).match(/#held_\w+/g) ?? []) n += await num(k); return n }
async function one (attack, way, at) {
  stop(); shield(false); const foot = FOOT.includes(attack)
  for (const c of [`function ${NS}:knight/fresh`, 'scoreboard players set #thrown kd ' + +foot, 'scoreboard players set #hp kd ' + (foot ? 1200 : 2500), `effect give ${me} minecraft:instant_health 1 4 true`, `scoreboard players set ${me} cs_stam 100`, `scoreboard players set ${me} kd_stag 0`, `scoreboard players set ${me} cs_poise 99`]) await R.cmd(c)
  await sleep(150); let [d, a] = AWAY[attack] ?? [2.6, 0]; if (O.dist) d = +O.dist
  await R.cmd(`execute positioned ${SPOT} run tp ${ROOT} ~ ~ ~ 0 0`); await R.cmd(`scoreboard players set #state kd ${states.indexOf('dead')}`); await R.cmd('scoreboard players set #t kd 100')
  await R.cmd(`execute at ${ROOT} rotated ${a} 0 positioned ^ ^ ^${d} facing entity ${ROOT} feet run tp ${me} ~ ~ ~ ~ 0`); await sleep(450 + 2 * D); face()
  for (let i = 1; i <= 2; i++) await R.cmd(`tp @e[type=minecraft:marker,tag=kd_seen${i}] ${ROOT}`)
  const b = [await hits(), await helds(), await sc('dodged') || 0]
  await R.cmd('tag @a remove kd_hit'); await R.cmd('tag @a remove kd_trodden'); await R.cmd('tag @a remove kd_ghosted'); await R.cmd('scoreboard players set #t kd 0'); await R.cmd('scoreboard players set #from kd 0'); await R.cmd('scoreboard players set #wait kd 0'); await R.cmd('scoreboard players set #more kd 0'); await R.cmd('scoreboard players set #far kd 0'); await R.cmd('scoreboard players set #low kd 0')
  if (O.what === 'shield') { shield(true); await sleep(500 + 2 * D) }
  if (attack === 'shoulder') await R.cmd(`scoreboard players set #low kd ${+(a > 0)}`)
  await R.cmd('scoreboard players set #t kd 0'); await R.cmd(`function ${NS}:knight/go/${attack}`.replace('go/', 'go/')); if (attack === 'shoulder') await R.cmd(`scoreboard players set #low kd ${+(a > 0)}`); await R.cmd('scoreboard players set #wait kd 0')
  let t0 = now()
  const press = async () => { if (O.what === 'roll') { face(); await roll(way) } else if (O.what === 'back') { walk(['back']) } }
  if (attack === 'charge_wind') { for (;;) { const s = await num('#state'); if (states[s] === 'charge_run') break; await sleep(8) } t0 = now(); face() }
  const first = attack === 'charge_wind' ? Math.round((d - 5) / 0.85) : signs[attack].hits[0] + (attack === 'rear' ? Math.max(0, Math.round((d - 2.4) / 0.5)) : 0)
  if (O.what === 'back') await press(); else { const wait = (first - at) * 50 - D - (now() - t0); if (wait > 0) await sleep(wait); if (O.what === 'roll') await press() }
  await sleep((first + 8) * 50 - (now() - t0) + 2 * D + 200)
  const c = [await hits(), await helds(), await sc('dodged') || 0]; stop(); shield(false)
  return c.map((x, i) => x - b[i])
}
await R.cmd(`tp ${me} 237.5 64 160`); await sleep(1500)
for (const attack of O.attacks.split(',')) for (const at of O.at.split(',').map(Number)) { const row = []; for (const way of O.what === 'roll' ? O.ways.split(',') : ['-']) { const s = [0, 0, 0, 0]; for (let i = 0; i < +O.tries; i++) { const [h, s2, dd] = await one(attack, way, at); if (h) s[0]++; else if (s2) s[1]++; else if (dd) s[2]++; else s[3]++ } row.push(`${way}: hit ${s[0]} held ${s[1]} dodged ${s[2]} missed ${s[3]}`) } console.log('CHK', attack, 'at', at, row.join(' | ')) }
process.exit(0)
