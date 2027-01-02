// What must not go wrong: node ways_out.mjs PORT RCON none 0 [delay=ms] test=moves|stuck|lock|chain|armour
import { bot, R, me, sc, roll, big, click, walk, shield, key, sleep, findRider, face, stop } from './bot.mjs'
const O = Object.fromEntries(process.argv.slice(6).map(x => x.split('='))), D = +(O.delay ?? 0), NS = 'combat-step2', ROOT = '@e[type=minecraft:marker,tag=kd_root,limit=1]', now = () => performance.now(), say = (...a) => console.log('CHK', ...a)
const num = (w, o = 'kd') => R.num(w, o), fresh = async () => { await R.cmd(`function ${NS}:knight/fresh`) }
const heal = () => R.cmd(`effect give ${me} minecraft:instant_health 1 4 true`), full = async () => { await R.cmd(`scoreboard players set ${me} cs_stam 100`) }
const attr = async a => +((await R.cmd(`attribute ${me} minecraft:${a} get`)).match(/is ([\d.]+)/)?.[1] ?? NaN)
const guards = async () => /blocks_attacks/.test(await R.cmd(`data get entity ${me} equipment.offhand`)) 
const away = async () => { await R.cmd(`tp ${me} 237.5 64 130 0 0`); await sleep(400 + 2 * D) }
const go = async (a, d = 2.6, foot = 0) => { await fresh(); await R.cmd(`execute positioned 237.5 64 170 run tp ${ROOT} ~ ~ ~ 180 0`); await R.cmd('scoreboard players set #state kd 28'); await R.cmd(`scoreboard players set #thrown kd ${foot}`); await R.cmd('scoreboard players set #t kd 100'); await R.cmd(`tp ${me} 237.5 64 ${170 - d} 0 0`); await sleep(400 + 2 * D); face(); await R.cmd('scoreboard players set #t kd 0'); await R.cmd('scoreboard players set #wait kd 0'); await R.cmd('scoreboard players set #far kd 0'); await R.cmd(`function ${NS}:knight/go/${a}`) }
// whole again: nothing under way, the keys answered, the speed and the shield his own
async function well (what) {
  const act = await sc('act'), worn = await sc('worn'), stag = await num(me, 'kd_stag'), speed = await attr('movement_speed'), jump = await attr('jump_strength'), g = await guards(), c = await sc('clicks'); await full(); click(); await sleep(250 + 2 * D); const swung = await sc('act'); await sleep(1500); await full(); const r = await sc('rolls'); await roll('left'); await sleep(400 + 2 * D); const rolled = await sc('rolls') - r; await sleep(900)
  say(what, 'act', act, 'worn', worn, 'stagger', stag, 'speed', speed, 'jump', jump, 'shield', g, '| a click gives act', swung, 'a roll', rolled, '| after', await sc('act'))
}
await R.cmd('gamerule minecraft:immediate_respawn true'); await findRider()
const test = O.test
if (test === 'moves') {
  const count = async (name, n, f, ok) => { let good = 0; for (let i = 0; i < n; i++) { await away(); await full(); if (await f()) good++; stop(); await sleep(900) } say(name, good + '/' + n) }
  const seenActs = async ms => { const s = new Set(), t = now(); while (now() - t < ms) { s.add(await sc('chain') + ':' + await sc('kind')); await sleep(15) } return s }
  await count('light', 10, async () => { click(); return (await seenActs(300 + 2 * D)).has('1:1') })
  await count('second light', 10, async () => { click(); await sleep(450); click(); return (await seenActs(600 + 2 * D)).has('2:1') })
  await count('heavy', 10, async () => { big(false); return (await seenActs(500 + 2 * D)).has('3:1') })
  await count('lunge', 10, async () => { const z = bot.entity.position.z; big(true); const s = await seenActs(1100 + 2 * D); return s.has('3:1') && Math.abs(bot.entity.position.z - z) > 1.2 })
  for (const how of ['sneak', 'tap']) for (const way of ['left', 'right', 'forward', 'back']) await count('roll ' + how + ' ' + way, 5, async () => { const r = await sc('rolls'); roll(way, how); await sleep(700 + 2 * D); return await sc('rolls') === r + 1 })
  await count('step back', 10, async () => { const z = bot.entity.position.clone(), s = await sc('stam'); key('sneak', true); await sleep(80); key('sneak', false); await sleep(600 + 2 * D); return bot.entity.position.distanceTo(z) > 0.8 })
}
if (test === 'stuck') {
  const under = { heavy: async () => { big(false); await sleep(300 + D) }, light: async () => { click(); await sleep(150 + D) }, roll: async () => { roll('left'); await sleep(200 + D) }, flask: async () => { bot.setQuickBarSlot(1); await sleep(80); bot.activateItem(); await sleep(500) }, stagger: async () => { await go('cleave'); await sleep(1700 + D) }, shield: async () => { shield(true); await sleep(500 + D) } }
  for (const [name, f] of Object.entries(under)) {
    await fresh(); await heal(); await away(); await full(); await f(); const at = await sc('act'); await R.cmd(`kill ${me}`); await sleep(1800); stop(); shield(false); bot.deactivateItem(); bot.setQuickBarSlot(0); await sleep(500); await well(`death in ${name} (act ${at})`)
    await away(); await heal(); await full(); await f(); await fresh(); await sleep(1500); stop(); shield(false); bot.deactivateItem(); bot.setQuickBarSlot(0); await sleep(300); await well(`rest in ${name}`)
  }
}
if (test === 'leave') { // leaves with something under way; a second run with test=back looks at what came of it
  await fresh(); await heal(); await away(); await full()
  if (O.in === 'heavy') { big(false); await sleep(350 + D) } else if (O.in === 'roll') { roll('left'); await sleep(200 + D) } else if (O.in === 'stagger') { await go('cleave'); await sleep(1750 + D) } else if (O.in === 'flask') { bot.setQuickBarSlot(1); await sleep(80); bot.activateItem(); await sleep(400) }
  say('left in', O.in, 'act', await sc('act'), 'stagger', await num(me, 'kd_stag'), 'state', await num('#state')); bot.quit(); await sleep(300)
}
if (test === 'back') { await sleep(1000); await away(); await well('came back after ' + O.in) }
if (test === 'lock') { // he stands there and is struck without end: how much of the time is he beside himself, and for how long at most
  await R.cmd(`function ${NS}:knight/wear/${O.set ?? 'iron'}`.replace('function', `execute as ${me} run function`)); await R.cmd(`effect give ${me} minecraft:resistance infinite 3 true`); await fresh(); let on = 0, all = 0, longest = 0, since = null, n = 0, gap = 1e9, off = null; const t0 = now()
  while (now() - t0 < 60000) { const p = await num(me, 'kd_stag'); all++; if (all % 20 === 0) await heal(); if (p > 0) { on++; if (since === null) { since = now(); n++; if (off !== null) gap = Math.min(gap, now() - off) } longest = Math.max(longest, now() - since) } else if (since !== null) { since = null; off = now() } const q = bot.entity.position; if (all % 30 === 0) await R.cmd(`execute at ${ROOT} unless entity @a[name=${me},distance=..3.5] run tp ${me} ^ ^ ^2.6 facing entity ${ROOT}`); await sleep(20) }
  say('struck for 60 s in', O.set ?? 'iron', 'staggers', n, 'share', (on / all).toFixed(2), 'longest ms', Math.round(longest), 'shortest free ms', Math.round(gap)); await R.cmd(`effect clear ${me} minecraft:resistance`)
}
if (test === 'chain') { // blows without end, no price, no wound: how often can his balance be broken
  await R.cmd(`effect give ${me} minecraft:resistance infinite 4 true`); await fresh(); const t0 = now(), at = [], l0 = await num('#landed', 'cs') || 0; let last = await num('#breaks') || 0
  while (now() - t0 < 90000) { await R.cmd('scoreboard players set #hp kd 2400'); await full(); await R.cmd(`scoreboard players set ${me} cs_poise 99`); face(); await R.cmd(`execute at ${ROOT} unless entity @a[name=${me},distance=..3] run tp ${me} ^ ^ ^2.2 facing entity ${ROOT}`); await sleep(60 + 2 * D); face(); await big(false); await sleep(700); const b = await num('#breaks') || 0; if (b > last) { last = b; at.push(Math.round((now() - t0) / 100) / 10) } }
  say('heavies for 90 s: landed', await num('#landed', 'cs') - l0, 'balance broken at s', at.join(' ')); await R.cmd(`effect clear ${me} minecraft:resistance`)
}
if (test === 'respawn') for (let i = 0; i < 3; i++) { await R.cmd(`kill ${me}`); const t = now(), out = []; while (now() - t < 9000) { await sleep(700); const c = await sc('clicks'); click(); await sleep(150 + 2 * D); out.push(((now() - t) / 1000).toFixed(1) + ':' + await sc('act') + '/' + (await sc('clicks') - c) + '/' + (bot.heldItem?.name ?? '-')) } say('respawn', out.join(' ')) }
if (test === 'armour') for (const set of ['bare', 'iron', 'diamond', 'netherite']) {
  await R.cmd(`execute as ${me} run function ${NS}:knight/wear/${set}`); await sleep(300); const out = []
  for (const a of ['cut', 'sweep', 'cleave']) { await heal(); await sleep(5000); await heal(); await sleep(300); const s0 = await num('#staggers', 'cs'), h0 = bot.health; await go(a, 2.8); await sleep(a === 'cleave' ? 1900 : a === 'sweep' ? 1100 : 560); out.push(a, (h0 - bot.health).toFixed(1), (await num('#staggers', 'cs') - s0) ? 'staggers' : 'stands') }
  say(set, out.join(' '))
}
if (test === 'flask') for (const [set, hit] of [['iron', ''], ['bare', 'cut'], ['iron', 'cut'], ['iron', 'sweep']]) {
  await R.cmd(`execute as ${me} run function ${NS}:knight/wear/${set}`); await heal(); await go('cut', hit ? 2.8 : 30); await R.cmd('scoreboard players set #state kd 28'); await R.cmd('scoreboard players set #t kd 100'); await sleep(4200); await heal(); await sleep(200); await R.cmd(`damage ${me} 6`); await sleep(1200 + 2 * D); await R.cmd(`execute as ${me} run function ${NS}:fight/sips_full`); bot.setQuickBarSlot(1); await sleep(300)
  const h = bot.health, n = bot.inventory.slots[37]?.count; bot.activateItem(); await sleep(400); if (hit) { await R.cmd('tag @a remove kd_hit'); await R.cmd('scoreboard players set #t kd 0'); await R.cmd(`function ${NS}:knight/go/${hit}`) } await sleep(hit === 'sweep' ? 1250 : 1150)
  say('flask in', set, hit || 'in peace', 'health', h.toFixed(1), 'to', bot.health.toFixed(1), 'sips', n, 'to', bot.inventory.slots[37]?.count, bot.inventory.slots[37]?.name); await R.cmd('scoreboard players set #state kd 28'); await R.cmd('scoreboard players set #t kd 100'); await sleep(600); bot.deactivateItem(); bot.setQuickBarSlot(0); await sleep(300)
}
process.exit(0)
