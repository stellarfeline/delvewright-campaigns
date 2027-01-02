// Somebody who fights the knight with a player's own inputs: node bot.mjs PORT RCON_PORT POLICY FIGHTS [key=value ...]
// What goes to the server is the keys' flags, the sword's click, the use button, and where he looks. What he knows of the knight is the state the knight is in, read from the
// server's console and given to him only `react` ms after the client could have drawn it; two blows that begin alike are one to him until they part.
// Policies: hug (close, round and round, hitting), swing (stands before him and hits), roll (reads him, no shield), guard (reads him behind the shield), idle (does nothing).
import { createRequire } from 'module'
import fs from 'fs'
import net from 'net'
const require = createRequire('/app/')
// the library reads the middle four bytes of a speed the wrong way round: put them right before it takes its reader
const lp = require('minecraft-protocol/src/datatypes/lpVec3'), lpRead = lp[0]
lp[0] = (b, o) => b[o] === 0 ? lpRead(b, o) : lpRead(Buffer.concat([b.subarray(o, o + 2), Buffer.from(b.subarray(o + 2, o + 6)).reverse(), b.subarray(o + 6)]), 0)
const mineflayer = require('mineflayer'), { Vec3 } = require('vec3')
const [PORT, RPORT, POLICY, FIGHTS, ...more] = process.argv.slice(2)
const O = Object.assign({ react: 250, delay: 0, mode: 0, set: '', max: 420, name: 'Bot' + PORT, solo: 1, v: 0 }, Object.fromEntries(more.map(x => x.split('='))))
const REACT = +O.react, D = +O.delay                                   // D: one way, ms
const { states, signs, shared } = JSON.parse(fs.readFileSync(new URL('./signs.json', import.meta.url)))
const NS = 'combat-step2', now = () => performance.now(), sleep = ms => new Promise(r => setTimeout(r, ms))

class Rcon {
  constructor (port) { this.q = new Map(); this.i = 0; this.b = Buffer.alloc(0); this.s = net.connect(port, '127.0.0.1'); this.s.setNoDelay(true); this.s.on('data', d => this.take(d)) }
  take (d) { this.b = Buffer.concat([this.b, d]); while (this.b.length >= 4 && this.b.length >= 4 + this.b.readInt32LE(0)) { const n = this.b.readInt32LE(0), id = this.b.readInt32LE(4), t = this.b.toString('utf8', 12, 4 + n - 2); this.b = this.b.subarray(4 + n); this.q.get(id)?.(t); this.q.delete(id) } }
  cmd (c, t = 2) { return this.last = (this.last ?? Promise.resolve()).then(() => this.one(c, t)) }     // one command at a time: the server has one place for its answers, whoever asks
  one (c, t) { const id = ++this.i, b = Buffer.from(c), h = Buffer.alloc(12); h.writeInt32LE(10 + b.length, 0); h.writeInt32LE(id, 4); h.writeInt32LE(t, 8); return new Promise(r => { this.q.set(id, r); this.s.write(Buffer.concat([h, b, Buffer.alloc(2)])) }) }
  async num (who, what) { return +((await this.cmd(`scoreboard players get ${who} ${what}`)).match(/has (-?\d+)/)?.[1] ?? NaN) }
}
const R = new Rcon(+RPORT); await R.cmd('x', 3)
const bot = mineflayer.createBot({ host: '127.0.0.1', port: +PORT, username: O.name, version: '1.21.11', viewDistance: 'short' })
bot.on('error', e => console.log('error', e.message)); bot.on('kicked', r => { console.log('kicked', JSON.stringify(r)); process.exit(1) })
const write = bot._client.write.bind(bot._client); let sent = ''
bot._client.write = (n, p) => { if (n !== 'player_input') write(n, p) }                          // the whole state of the keys goes out at once, as a client sends it
const K = { forward: false, back: false, left: false, right: false, jump: false, sneak: false, sprint: false }, key = (k, v) => { K[k] = v; bot.setControlState(k, v) }
const keys = () => { const i = { forward: K.forward, backward: K.back, left: K.left, right: K.right, jump: K.jump, shift: K.sneak, sprint: K.sprint }, s = JSON.stringify(i); if (s !== sent) { sent = s; write('player_input', { inputs: i }) } }
bot._client.on('entity_velocity', p => { if (p.entityId === bot.entity?.id) setImmediate(() => bot.entity.velocity.set(p.velocity.x, p.velocity.y, p.velocity.z)) })
bot._client.on('damage_event', p => { if (p.entityId === bot.entity?.id) say('WOUND type', p.sourceTypeId, 'y', bot.entity.position.y.toFixed(1), 'vy', bot.entity.velocity.y.toFixed(2)) })
bot.on('respawn', () => setTimeout(() => write('player_loaded', {}), 100))                          // without it the server does not hear him for three seconds
let tick = 0; bot.on('physicsTick', () => { keys(); tick++ })
const say = (...a) => { if (!/^(HE|HURT|WOUND)/.test(a[0])) lastAct = a[0] + ' ' + (truth?.s ?? '') + (truth?.k ?? ''); if (+O.v) console.log('CHK', (now() / 1000).toFixed(2), ...a) }
const ticks = async n => { const t = tick + n; while (tick < t) await sleep(5) }
const click = () => { write('block_dig', { status: 7, location: { x: 0, y: 0, z: 0 }, face: 0, sequence: 0 }); bot.swingArm('right') }
await new Promise(r => bot.once('spawn', r)); await sleep(4000)
const me = O.name, sc = w => R.num(me, 'cs_' + w)

// ---- what he does with his hands
let busy = 0, stam = 100, using = false, rolledAt = 0
const stop = () => { for (const k of Object.keys(K)) key(k, false) }
const let_go = {}, walk = (ks, tap) => { for (const k of ['forward', 'back', 'left', 'right', 'sprint']) { const on = ks.includes(k); if (on && !K[k] && !tap && now() - (let_go[k] ?? 0) < 450) continue; if (!on && K[k]) let_go[k] = now(); key(k, on) } }     // pressed again at once it would be a double tap, and a roll
let usedAt = 0
const shield = on => { if (on && using && now() - usedAt > 200) { usedAt = now(); bot.activateItem(true) } if (on !== using) { using = on; on ? bot.activateItem(true) : bot.deactivateItem() } }
async function roll (dir, how = 'sneak') {
  say('roll', dir, 'truth', truth?.s, truth?.k, 'stam', stam)
  busy = now() + 250; rolledAt = now(); const held = ['forward', 'back', 'left', 'right'].filter(k => K[k])
  if (how === 'sneak') { walk([dir], true); key('sneak', true); keys(); await sleep(120); key('sneak', false) } else { walk([]); await ticks(2); key(dir, true); await ticks(2); key(dir, false); await ticks(2); key(dir, true); await ticks(2) }
  walk(held)
}
async function big (lunge) { say('big', lunge, 'truth', truth?.s, truth?.k, 'stam', stam, 'd', flat(where()).toFixed(1)); busy = now() + 1250; walk(lunge ? ['forward'] : []); key('sprint', true); keys(); await sleep(70); click(); await sleep(90); key('sprint', false) }

// ---- what he sees: [the moment the server was there, state, its tick], given out REACT + D later
const seen = []; var truth = null, ended = null, hp = 0, near = null, rider
var last0 = '', lastAct = ''; const count = {}; let asks = 0, asked = 0
async function watch () {
  for (;;) {
    const t = now(), [s, k, h, st] = await Promise.all([R.num('#state', 'kd'), R.num('#t', 'kd'), R.num('#hp', 'kd'), R.num(me, 'cs_stam')]); hp = h; stam = st; asks++; asked += now() - t
    const name = states[s]; if (!truth || truth.s !== name || truth.k !== k) { if (truth && (truth.s !== name || k < truth.k) && signs[name]) count[name] = (count[name] ?? 0) + 1; truth = { at: (t + now()) / 2, s: name, k }; if (truth.s !== last0) { last0 = truth.s; say('HE', name, 'd', where() ? flat(where()).toFixed(1) : '') } seen.push(truth) }
    await sleep(12)
  }
}
const known = () => { const t = now() - REACT - D; while (seen.length > 1 && seen[1].at <= t) seen.shift(); const x = seen[0]; return x && x.at <= t ? { s: x.s, k: x.k + (now() + D - x.at) / 50 } : null }   // k: his tick when what is pressed now arrives
const where = () => bot.entities[rider]?.position ?? near
const flat = p => Math.hypot(p.x - bot.entity.position.x, p.z - bot.entity.position.z)
const face = () => { const p = where(); if (p) bot.lookAt(new Vec3(p.x, bot.entity.position.y + 1.5, p.z), true) }
async function findRider () { const m = (await R.cmd('data get entity @e[tag=kd_rider,limit=1] UUID')).match(/\[I; (-?\d+), (-?\d+), (-?\d+), (-?\d+)\]/); const h = m.slice(1).map(x => (+x >>> 0).toString(16).padStart(8, '0')).join(''); const u = [h.slice(0, 8), h.slice(8, 12), h.slice(12, 16), h.slice(16, 20), h.slice(20)].join('-'); for (let i = 0; i < 100; i++) { const e = Object.values(bot.entities).find(e => e.uuid === u); if (e) { rider = e.id; return true } await sleep(100) } return false }

let nearBy = false, side = 'left', handled = new Set(), lastPos = null, lastAt = 0, closing = 0, sipUntil = 0
async function mind (policy) {
  face(); const p = where(); if (!p) return; const d = flat(p), t = now()
  if (t - lastAt > 90) { closing = lastPos === null ? 0 : (lastPos - d) / (t - lastAt) * 50; lastPos = d; lastAt = t }
  if (t < busy) return
  if (policy === 'idle') return
  if (policy === 'hug' || policy === 'swing') {
    nearBy = d < (nearBy ? 3 : 2.2); walk(!nearBy ? ['forward', ...(d > 8 ? ['sprint'] : [])] : policy === 'hug' ? [side] : []); if (d < 3.6) click(); busy = t + 60; return
  }
  // he who reads
  const x = known(), g = x && signs[x.s], guard = policy === 'guard', lag = (REACT + 2 * D) / 50
  const calm = !(g && !['wheel', 'ride_off', 'thrown', 'reel', 'foot_reel'].includes(x.s)) && d > 7
  if (sipUntil > t) { walk(['back']); return }
  const thirsty = bot.health <= 12 && flasks > 0, spareTime = x && ((x.s === 'wheel' && x.k < 16) || (x.s === 'ride_off' && x.k < 30) || (x.s === 'thrown') || (x.s === 'reel' || x.s === 'foot_reel') || (g?.heavy && x.k > g.over && g.end - x.k > 20))
  if (thirsty && (calm || spareTime)) { shield(false); sipUntil = t + 1700 + 2 * D; flasks--; bot.setQuickBarSlot(1); await sleep(60); bot.activateItem(); setTimeout(() => { bot.deactivateItem(); bot.setQuickBarSlot(0) }, 1550 + 2 * D); return }
  if (!x) return
  const begun = (t + D) / 50 - x.k                                      // the tick, on his own clock, at which this began
  if (Math.abs(begun - lastBegun) > 4) { chain = g?.light && lastLight && begun - lastBegun < 30 ? chain + 1 : 0; lastLight = !!g?.light; lastBegun = begun }
  // two blows that begin alike: the quicker ending is what he makes ready for, until he has seen that it is the slower one
  const s = shared[x.s] && x.k - lag < shared[x.s] ? { sweep: 'wind', cleave: 'wind', chain: 'footwind', heavy: 'footwind' }[x.s] : x.s
  if (x.s === 'charge_run') {                                           // he watches it come: the lance reaches 5 before the middle of the horse, and the roll is good for six ticks of it
    if (d < 5.6 + 17 * (2 * D + 50) / 1000 && closing > 0.3 && t - chargeRolled > 2500) { chargeRolled = t; await dodge(other()) } else { shield(false); walk([]) } return
  }
  if (x.s === 'charge_wind') {                                          // from near he cannot wait to see the run begin: the wind-up is always as long, and that he can count
    shield(false); walk([]); if (28 + (d - 4.2) / 0.85 - x.k <= 2.5 && t - chargeRolled > 2500) { chargeRolled = t; await dodge(other()) } return
  }
  const danger = []                                                     // [his tick it can hurt at, what it is, whether the shield answers it]
  if (s === 'wind') danger.push([signs.sweep.hits[0], s, true]); else if (s === 'footwind') danger.push([signs.chain.hits[0], s, true])
  else if (g) for (const h of g.hits) danger.push([h, x.s + h, !(g.heavy || (x.s === 'chain' && h > signs.chain.hits[1]))])
  if (x.s === 'rear') danger[0][0] += Math.max(0, d > 3.4 ? (d - 2.4) / 0.5 : 0)
  // what he cannot have seen yet and can expect: a blow as soon as the knight is near enough, and after a quick blow another
  if ((x.s === 'ride' || x.s === 'walk') && d < 4.7) { if (!nearAt) nearAt = t; danger.push([8 - 0, 'first', true, (t - nearAt + 2 * D) / 50]) } else nearAt = 0
  if (g?.light && x.k - lag < g.over + 1 && d < 5.2) danger.push([g.over + 1 + 8, x.s + 'next', true])
  for (const [h, what, held, at] of danger) {
    const left = h - (at ?? x.k), id = what + '@' + Math.round((at === undefined ? begun : nearAt / 50) / 4)
    if (left < -1 || handled.has(id) || d > 7.5) continue
    if (guard && held && stam > 34) { if (left < 9) { shield(true); walk([]); return } continue }
    if (left <= 2.6) { handled.add(id); if (stam <= 0) return; await dodge(x.s === 'leap' || (stam < 58 && x.s !== 'rear') || (D && what === 'first') ? 'back' : 'forward'); return }
    if (left < 7) { walk(at !== undefined ? ['back'] : []); return }
  }
  // a blow begun must be over, and the roll or the raised shield there again, before his next one can fall
  const light = guard ? 9 : 7, heavy = guard ? 22 : 19
  const seenOver = g && x.k - lag > g.over + 1
  const end = g ? g.end + (g.light && chain ? 12 : 0) : 0, rest = end - x.k, open = ['reel', 'foot_reel'].includes(x.s) || (x.s === 'thrown' && x.k > 14), after = g && (g.light || x.s === 'sweep' ? seenOver : x.k > g.over + 1)
  if ((open || after) && rest > light) {
    shield(false)
    const spare = open ? 0 : 22
    if (d > 2.9) { if (d < 4.6 && rest > heavy && stam > spare + 12) { await big(true); return } walk(['forward', ...(d > 4.2 ? ['sprint'] : [])]); return }
    if (rest > heavy && stam > spare + 12) { await big(d > 2.5); return }
    if (stam > spare && rest > light) { walk([]); say('light', truth?.s, truth?.k, 'stam', stam, 'd', d.toFixed(1)); click(); busy = t + 420 }
    return
  }
  if (x.s === 'wheel' && x.k > 8 && x.k < 38 && stam > 60 && !(D && policy === 'hug')) {     // the wide turn after a charge: he runs after the horse, for one blow
    shield(false); if (d < 4.4 && x.k < 26) { await big(true); return } if (d > 4.4 && d < 4.4 + (26 - x.k) * 0.14) { walk(['forward', 'sprint']); return }
  }
  if (guard) shield(d < 6.5 && stam > 34)
  const want = thirsty ? 11 : stam < 60 ? 8 : guard ? 3.4 : 5.2
  walk(d > want + 1.2 ? ['forward', ...(d > 12 && !using ? ['sprint'] : [])] : d < want - 0.6 ? ['back'] : [])
}
const other = () => { side = side === 'left' ? 'right' : 'left'; return side }
const dodge = async dir => { shield(false); await roll(dir) }
let chargeRolled = 0, nearAt = 0, lastBegun = 0, lastLight = false, chain = 0

// ---- the fights
let flasks = 5
const HITS = (await R.cmd('scoreboard players list')).match(/#(hit|held)_\w+/g) ?? []
async function counters () { const o = {}; for (const k of (await R.cmd('scoreboard players list')).match(/#(hit|held)_\w+/g) ?? []) o[k.slice(1)] = await R.num(k, 'kd'); o.breaks = await R.num('#breaks', 'kd') || 0; for (const k of ['staggers', 'cut_off', 'landed']) o[k] = await R.num('#' + k, 'cs') || 0; for (const k of ['dodged', 'rolls']) o[k] = await sc(k) || 0; return o }
export { bot, R, me, sc, roll, big, click, walk, shield, key, keys, K, ticks, sleep, face, findRider, stop }
if (POLICY !== 'none') {
  watch(); if (+O.mode) await R.cmd(`execute as ${me} run function ${NS}:fight/choose/mode_${O.mode}`); if (O.set) await R.cmd(`execute as ${me} run function ${NS}:knight/wear/${O.set}`)
  let won = 0
  for (let n = 1; n <= +FIGHTS; n++) {
    while (bot.health <= 0) { await sleep(200) }
    stop(); shield(false); flasks = 5; await sleep(800)
    if (+O.solo) { await R.cmd(`function ${NS}:knight/fresh`) } await R.cmd(`effect give ${me} minecraft:instant_health 1 4 true`); await sleep(300)
    await R.cmd(`execute at @e[type=minecraft:marker,tag=kd_root,limit=1] positioned ~ ~ ~-16 run tp ${me} ~ ~ ~ 0 0`); await sleep(700)
    if (!await findRider()) { console.log('no rider'); process.exit(1) }
    const a = await counters(), t0 = now(); for (const k in count) delete count[k]; let phase = 0, dead = false, low = 20, lost = 0, last = 20
    const fell = () => { dead = true }; bot.once('death', fell)
    while (!dead && truth?.s !== 'dead' && now() - t0 < O.max * 1000) { try { await mind(POLICY) } catch (e) { console.log(e.stack); process.exit(1) } const h = bot.health; if (h < last) { lost += last - h; say('HURT', (last - h).toFixed(1), 'by', truth?.s, truth?.k, 'shield', using, 'stam', stam, 'd', flat(where()).toFixed(1), 'last', lastAct) } last = h; low = Math.min(low, h); if (!phase && hp <= 1200 && truth?.s === 'thrown') phase = (now() - t0) / 1000; await sleep(20) }
    bot.off('death', fell); stop(); shield(false)
    const b = await counters(), diff = {}; for (const k in b) if (b[k] - (a[k] ?? 0)) diff[k] = b[k] - (a[k] ?? 0)
    const end = dead ? 'fell' : truth?.s === 'dead' ? 'WON' : 'time'; won += end === 'WON'
    console.log(JSON.stringify({ policy: POLICY, react: REACT, rtt: 2 * D, mode: +O.mode, set: O.set || 'iron', end, s: Math.round((now() - t0) / 1000), unhorsed: Math.round(phase), knight: hp / 10, health: bot.health, lost: Math.round(lost), flasks, ...diff, ask: Math.round(asked / asks), tried: { ...count } }))
    await sleep(1500); if (dead) { await sleep(2500) }
  }
  console.log(JSON.stringify({ policy: POLICY, rtt: 2 * D, set: O.set || 'iron', mode: +O.mode, won, of: +FIGHTS })); process.exit(0)
}
