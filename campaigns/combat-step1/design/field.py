"""What stands on the field: the post that swings, the dummy that is struck, the steps, and the camp with its blocks to choose by. And the frame round it all."""
import json
import math

import combat_numbers as N
import look
from fight import PLAYER, STEP, S

from out import FILES, NAME, at_t, call, dump, f, flat, fn, say, sound, touch

CAMP = "{{pos:anchor/node-camp}}"
POST, DUMMY, STEPS = (-8, 24), (6, 20), (17, 18)   # from the middle of the camp: to the left as one looks onto the field, and ahead
E = {"post": "@e[type=minecraft:marker,tag=cs_post,limit=1]", "aim": "@e[type=minecraft:marker,tag=cs_aim,limit=1]", "dummy": "@e[type=minecraft:marker,tag=cs_dummy,limit=1]"}
NEAR = "@a[tag=cs_live,distance=..%s,limit=1,sort=nearest]" % f(getattr(N, "POST_SEES", 0))


def ease(u):
    return u * u * (3 - 2 * u)


# ---------------------------------------------------------------- the post

UPRIGHT = (0.0, -78.0)   # how the beam stands when it does nothing: turned so far to the right of the way the post faces, tipped so far (up is less)


def kinds():
    """The four swings as data: what they hit with, when the beam moves, and where it is at every tick."""
    for shape, wind, time in (("sweep", N.SWEEP_WIND, N.SWEEP_TIME), ("overhead", N.OVERHEAD_WIND, N.OVERHEAD_TIME)):
        for late in (0, N.LATE):
            moves = wind + late

            def where(t, shape=shape, wind=wind, moves=moves, time=time):
                drawn = (N.SWEEP_WIDE, 0.0) if shape == "sweep" else (0.0, -128.0)
                after = (-N.SWEEP_WIDE, 0.0) if shape == "sweep" else (0.0, 2.0)
                mix = lambda a, b, u: tuple(x + (y - x) * u for x, y in zip(a, b))
                if t <= 0:
                    return UPRIGHT
                if t <= moves:
                    p = mix(UPRIGHT, drawn, ease(min(1, t / (wind - 5))))
                    shake = 1.6 * (-1) ** t if t > wind - 5 else 0
                    return (p[0] + shake, p[1]) if shape == "sweep" else (p[0], p[1] + shake)
                if t <= moves + time:
                    u = (t - moves) / time
                    return mix(drawn, after, u if shape == "sweep" else u ** 1.5)
                return mix(after, UPRIGHT, ease(min(1, max(0, (t - moves - time - 6) / (N.BEAM_REST - 6)))))
            yield {"name": shape + ("_late" if late else ""), "hit": shape, "moves": moves, "time": time, "where": where, "end": moves + time + N.BEAM_REST}


def on_beam(yaw, pitch, r):
    y, p = math.radians(yaw), math.radians(pitch)
    return -math.sin(y) * math.cos(p) * r, -math.sin(p) * r, math.cos(y) * math.cos(p) * r


def post():
    fn("post_turn",
       "execute at %s facing entity %s feet run tp %s ~ ~ ~ ~ 0" % (E["post"], NEAR, E["aim"]),
       "execute store result score #off cs run data get entity %s Rotation[0] 10" % E["aim"], "execute store result score #yaw cs run data get entity %s Rotation[0] 10" % E["post"],
       "scoreboard players operation #off cs -= #yaw cs", "scoreboard players add #off cs 5400", "scoreboard players operation #off cs %= #3600 cs", "scoreboard players remove #off cs 1800",
       "execute if score #off cs matches %d..%d rotated as %s run return run rotate %s ~ 0" % (-N.POST_TURN * 10, N.POST_TURN * 10, E["aim"], E["post"]),
       "execute if score #off cs matches 1.. rotated as %s run return run rotate %s ~%d 0" % (E["post"], E["post"], N.POST_TURN), "execute rotated as %s run rotate %s ~-%d 0" % (E["post"], E["post"], N.POST_TURN))
    at = lambda t, *c: at_t("#pt cs", t, *c)
    beam = lambda p: "execute at %s rotated ~%s %s run tp @e[type=minecraft:block_display,tag=cs_beam] ~ ~%s ~ ~ ~" % (E["post"], f(p[0]), f(p[1]), f(N.BEAM_HIGH))
    rings = [0.5 + 0.5 * i for i in range(int((N.BEAM_LONG - 0.75) / 0.5) + 1)] + [N.BEAM_LONG - 0.25]
    here = "execute at %s run " % E["post"]
    for i, k in enumerate(kinds()):
        lines = [at((1, k["moves"] - N.POST_LOCK), "execute at %s if entity %s run %s" % (E["post"], NEAR, call("post_turn")))]
        lines += [at(t, beam(k["where"](t))) for t in range(1, k["end"] + 1) if k["where"](t) != k["where"](t - 1)]
        lines += [at(1, here + sound("block.wooden_door.open", 1.6, 0.5)), at(6, here + sound("block.chain.place", 1.4, 0.6)), at(k["moves"] + 1, here + sound("entity.player.attack.sweep", 2, 0.5), here + sound("entity.breeze.jump", 1.2, 0.5))]
        for t in range(k["moves"] + 1, k["moves"] + k["time"] + 1):
            a, b, points = k["where"](t - 1), k["where"](t), []
            for r in rings:
                n = max(1, math.ceil(math.radians(math.hypot(b[0] - a[0], b[1] - a[1])) * r / 0.7))
                points += [on_beam(a[0] + (b[0] - a[0]) * (j + 1) / n, a[1] + (b[1] - a[1]) * (j + 1) / n, r) for j in range(n)]
            name = "beam/%s_%d" % (k["name"], t)
            fn(name, [touch(p, N.BEAM_THICK / 2, call("struck/" + k["hit"])) for p in points if p[1] > -0.5])
            lines.append(at(t + N.BEAM_SEEN_LATE, "execute at %s positioned ~ ~%s ~ as @a[tag=cs_live,tag=!cs_swept,distance=..%s] run %s" % (E["post"], f(N.BEAM_HIGH), f(N.BEAM_LONG + 2), call(name))))
        if k["hit"] == "overhead":
            lines.append(at(k["moves"] + k["time"] + N.BEAM_SEEN_LATE, here + sound("block.anvil.land", 0.5, 0.6), here + "particle minecraft:block{block_state:\"minecraft:dirt\"} ^ ^0.1 ^3.5 0.4 0.1 0.9 0.1 50"))
        lines.append(at((k["end"], None), "scoreboard players set #pk cs -1", "scoreboard players set #pt cs 0"))
        fn("swing/" + k["name"], lines)
    names = [k["name"] for k in kinds()]
    fn("post", "scoreboard players add #pt cs 1", ["execute if score #pk cs matches %d run return run %s" % (i, call("swing/" + n)) for i, n in enumerate(names)],
       "execute if score #pt cs matches %d.. if score #still cs matches 0 at %s if entity %s run %s" % (N.POST_PAUSE, E["post"], NEAR, fn("swing_next", "execute store result score #pk cs run random value 0..%d" % (len(names) - 1),
           "scoreboard players set #pt cs 0", "tag @a remove cs_swept")))
    fn("clang", "execute at @s run " + sound("block.anvil.place", 0.5, 1.7), "execute at @s positioned ~ ~1.1 ~ facing entity @a[tag=cs_me,limit=1] feet run particle minecraft:crit ^ ^ ^0.5 0.1 0.1 0.1 0.4 12")


# ---------------------------------------------------------------- the dummy

LEAN = [0.7, 1, 0.75, 0.2, -0.3, -0.5, -0.4, -0.1, 0.18, 0.28, 0.15, -0.05, -0.12, -0.05, 0]


def dummy():
    lean = lambda share, aside: "execute at %s run tp @e[type=minecraft:block_display,tag=cs_straw] ~ ~ ~ ~%s %s" % (E["dummy"], f(aside * share * 14), f(-share * N.DUMMY_LEAN))
    fn("recoil", "execute at %s facing entity @a[tag=cs_me,limit=1] feet run rotate %s ~ 0" % (E["dummy"], E["dummy"]), "scoreboard players set #dt cs 0", "scoreboard players operation #dstop cs = #stop cs", "scoreboard players operation #dside cs = #from_right cs",
       "execute at @s run " + sound("entity.player.attack.strong", 1.2, 0.8), "execute at @s run " + sound("block.grass.break", 1.6, 0.6), "execute at @s run " + sound("block.wood.hit", 1.4, 0.7),
       "execute at @s run particle minecraft:block{block_state:\"minecraft:hay_block\"} ~ ~1.2 ~ 0.25 0.3 0.25 0.1 22", "execute at @s run particle minecraft:crit ~ ~1.3 ~ 0.2 0.3 0.2 0.5 10",
       "execute at @s rotated ~ 0 positioned ~ ~2.35 ~ run summon minecraft:text_display ~ ~ ~ {Tags:[\"cs_number\"],billboard:\"center\",teleport_duration:2,see_through:1b,background:0,brightness:{sky:15,block:15},"
       "text:{score:{name:\"#before\",objective:\"cs\"},color:\"yellow\",bold:true},transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[1.7f,1.7f,1.7f],right_rotation:[0f,0f,0f,1f]}}",
       "scoreboard players operation #shown cs = #before cs")
    t, lines = 1, []
    for i, share in enumerate(LEAN):
        lines += at_t("#dt cs", i + 1, *["execute if score #dside cs matches %d run %s" % (d, lean(share, a)) for d, a in ((1, -1), (0, 1))])
    fn("dummy", "execute if score #dt cs matches %d.. run return 0" % (len(LEAN) + 1),
       # the brief freeze: when it has gone over it stands there for the blow's stop
       "execute if score #dt cs matches 2 if score #dstop cs matches 1.. run return run scoreboard players remove #dstop cs 1", "scoreboard players add #dt cs 1", lines)
    fn("numbers", "scoreboard players add @e[type=minecraft:text_display,tag=cs_number] cs 1", "execute as @e[type=minecraft:text_display,tag=cs_number,scores={cs=..8}] at @s run tp @s ~ ~0.06 ~", "kill @e[type=minecraft:text_display,tag=cs_number,scores={cs=%d..}]" % N.NUMBER_SHOWN)


# ---------------------------------------------------------------- the camp

GROUPS = {   # score, its heading, and its choices: (on the block, in the line)
    "blow": ("你的出手  YOUR BLOW", [("A  先举起，再落下\nraise it, then it falls", "A先举 raise"), ("B  一点就落下\nfalls on the click", "B即落 at once"), ("C  短短一举就落下\na short draw, then it falls", "C短举 short")]),
    "weight": ("轻重  WEIGHT", [("重  heavy", "重 heavy"), ("轻  light", "轻 light")]),
    "key": ("翻滚的按键  KEY FOR THE ROLL", [("跳跃键\njump key", "跳跃 jump"), ("潜行键 + 方向\nsneak + a direction", "潜行 sneak"), ("同一方向连点两下\ntap a direction twice", "双击 tap twice"), ("潜行键 + 方向，或同一方向连点两下\nsneak + a direction, or tap a direction twice", "潜行或双击 sneak or tap")]),
    "style": ("翻滚的样子  KIND OF ROLL", [("被甩出去\nyou are thrown", "甩出 thrown"), ("自己猛冲一段\na burst of your own speed", "猛冲 burst"), ("按下就离地，再被甩出去（只配跳跃键）\nyour feet leave at once, then you are thrown (jump key only)", "离地 leap")]),
    "far": ("网络远时放宽  KINDER WHEN FAR AWAY", [("不放宽  off", "不放宽 strict"), ("放宽：晚一点的翻滚也算\na roll a little late still counts", "放宽 kinder")]),
}
ROWS = [("blow", 3.6, 5), ("weight", 3.6, 11), ("key", -3.6, 5), ("style", -3.6, 12.7), ("far", -3.6, 18.9)]
APART = 1.7


def camp():
    lines, presses = [], []
    for group, x, z0 in ROWS:
        heading, choices = GROUPS[group]
        lines.append("execute positioned %s run summon minecraft:text_display ~%s ~2.75 ~%s {Tags:[\"cs_camp\"],billboard:\"center\",background:-1442840576,text:{text:%s,color:\"gold\",bold:true},transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[0.75f,0.75f,0.75f],right_rotation:[0f,0f,0f,1f]}}" % (
            CAMP, f(x * 1.12), f(z0 + APART * (len(choices) - 1) / 2), json.dumps(heading, ensure_ascii=False)))
        for i, (label, _) in enumerate(choices):
            z = z0 + APART * i
            at = "execute positioned %s run summon minecraft:%s ~%s ~%s ~%s " % (CAMP, "%s", f(x), "%s", f(z))
            tag = "cs_%s_%d" % (group, i)
            lines += [at % ("block_display", "0") + "{Tags:[\"cs_camp\",\"cs_lamp_%s_%d\"],block_state:{Name:\"minecraft:smooth_stone\"},transformation:{translation:[-0.45f,0f,-0.45f],left_rotation:[0f,0f,0f,1f],scale:[0.9f,0.9f,0.9f],right_rotation:[0f,0f,0f,1f]}}" % (group, i),
                      at % ("interaction", "0") + "{Tags:[\"cs_camp\",\"cs_choice\",\"%s\"],width:1.0f,height:1.5f,response:1b}" % tag,
                      at % ("text_display", "1.1") + "{Tags:[\"cs_camp\"],billboard:\"center\",background:1610612736,text:%s,line_width:240,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[0.6f,0.6f,0.6f],right_rotation:[0f,0f,0f,1f]}}" % json.dumps(label, ensure_ascii=False)]
            # run as the player
            chosen = fn("choose/%s_%d" % (group, i), "scoreboard players set %s %d" % (S(group), i), call("settled"), "execute at @s run " + sound("block.note_block.hat", 1, 1.4, "@s"), "execute at @s run " + sound("ui.button.click", 0.5, 1.2, "@s"),
                        ["execute as @e[type=minecraft:block_display,tag=cs_lamp_%s_%d] run data modify entity @s block_state.Name set value \"minecraft:%s\"" % (group, j, "verdant_froglight" if j == i else "smooth_stone") for j in range(len(choices))])
            presses.append((tag, chosen))
    count = sum(1 + 3 * len(GROUPS[g][1]) for g, _, _ in ROWS)
    fn("camp", "execute store result score #n cs if entity @e[tag=cs_camp]", "execute if score #n cs matches %d run return 0" % count, "kill @e[tag=cs_camp]", lines,
       ["execute as @e[type=minecraft:block_display,tag=cs_lamp_%s_%d] run data modify entity @s block_state.Name set value \"minecraft:verdant_froglight\"" % (g, N.CHOSEN[g]) for g in GROUPS])
    fn("presses", ["execute as @e[type=minecraft:interaction,tag=%s] if data entity @s %s on %s run %s" % (tag, what, who, chosen) for tag, chosen in presses for what, who in (("interaction", "target"), ("attack", "attacker"))],
       ["execute as @e[type=minecraft:interaction,tag=cs_choice] run data remove entity @s %s" % what for what in ("interaction", "attack")])
    # the sword's click never reaches a body through the game, so a block struck with it is found along the look
    fn("point_at", "execute unless entity @e[type=minecraft:interaction,tag=cs_choice,distance=..6] run return 0", "tag @s add cs_me",
       ["execute if score #pressed cs matches 0 anchored eyes positioned ^ ^ ^%s as @e[type=minecraft:interaction,tag=cs_choice,distance=..2.2] positioned ~-0.5 ~-0.5 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run %s" % (f(0.4 * k), call("pointed")) for k in range(1, 11)], "tag @s remove cs_me")
    fn("pointed", "scoreboard players set #pressed cs 1", ["execute if entity @s[tag=%s] as @a[tag=cs_me,limit=1] run return run %s" % (tag, chosen) for tag, chosen in presses])
    # what a choice changes of the body at once: with the jump key as the roll's, the jump itself is taken away, and a whole block is a step
    if "settled" in FILES:
        return
    jump = "execute if score %s matches 0 run attribute @s minecraft:%s base set %s"
    fn("settled", "attribute @s minecraft:jump_strength base set 0.42", "attribute @s minecraft:step_height base set 0.6", "attribute @s minecraft:sneaking_speed base set 0.3",
       jump % (S("key"), "jump_strength", "0"), jump % (S("key"), "step_height", "1.05"), "execute if score %s matches 1 run attribute @s minecraft:sneaking_speed base set 1" % S("key"), "execute if score %s matches 3 run attribute @s minecraft:sneaking_speed base set 1" % S("key"),
       "attribute @s minecraft:movement_speed modifier remove %s:run" % NAME,
       "scoreboard players set %s 0" % S("say"), "scoreboard players set %s -1" % S("mode_shown"), "scoreboard players set %s 0" % S("lift"))
    "status" in FILES or fn("status", "scoreboard players set %s 30" % S("say"),
       ["execute if score %s matches %d run data modify storage %s:say %s set value %s" % (S(g), i, NAME, g, json.dumps(short, ensure_ascii=False)) for g in GROUPS for i, (_, short) in enumerate(GROUPS[g][1])],
       "title @s actionbar [%s]" % ",{\"text\":\"  |  \",\"color\":\"dark_gray\"},".join('{"storage":"%s:say","nbt":"%s","color":"white"}' % (NAME, g) for g in GROUPS))


def sword():
    return ('minecraft:iron_sword[minecraft:custom_data={cs_sword:1b},minecraft:item_model="%s:blade",minecraft:custom_model_data={floats:[0f],flags:[%s]},minecraft:attack_range={max_reach:0f},minecraft:attribute_modifiers=[],minecraft:unbreakable={},'
             'minecraft:enchantments={"%s:fight/click":1},minecraft:enchantment_glint_override=false,minecraft:tooltip_display={hide_tooltip:true},minecraft:custom_name={"text":"剑  Sword","italic":false},%s]') % (
                 NAME, "true" if N.KEY_CUE else "false", NAME, "minecraft:swing_animation={type:\"whack\",duration:24},minecraft:piercing_weapon={deals_knockback:false}")


def flask():
    amplifier = round(math.log2(N.SIP_HEALS / 4))
    return ('minecraft:potion[minecraft:custom_data={cs_flask:1b},minecraft:max_stack_size=%d,!minecraft:use_remainder,minecraft:consumable={consume_seconds:%sf,animation:"drink",has_consume_particles:false},minecraft:use_effects={speed_multiplier:0.35f},'
             'minecraft:potion_contents={custom_color:14175532,custom_effects:[{id:"minecraft:instant_health",amplifier:%db,duration:1}]},minecraft:tooltip_display={hide_tooltip:true},minecraft:custom_name={"text":"药瓶  Flask","italic":false}]') % (N.SIPS, f(N.SIP_TIME), amplifier)


def sip_swaps(bare=False):
    """While something keeps you from drinking, the flask in your hand is a flask to look at and no use. `bare`: only a flask is swapped, and no empty bottle is left of a sip."""
    of = "[minecraft:custom_data~{cs_flask:1b}]" if bare else ""
    swap = lambda to, model: "item modify entity @s hotbar.1 [{\"function\":\"minecraft:set_item\",\"item\":\"minecraft:%s\"},{\"function\":\"minecraft:set_components\",\"components\":{%s}}]" % (to, model)
    fn("sip_stopped", "execute if items entity @s hotbar.1 minecraft:potion%s run " % of + swap("glass_bottle", '"minecraft:item_model":"minecraft:potion"'))
    fn("sip_allowed", "execute if items entity @s hotbar.1 minecraft:glass_bottle%s run " % of + swap("potion", '"minecraft:item_model":"minecraft:potion"' + (',"!minecraft:use_remainder":{}' if bare else "")))


def outfit():
    """The sword and the flask, and the flask's filling."""
    fill = fn("sips_full", "item replace entity @s hotbar.1 with %s %d" % (flask(), N.SIPS), "scoreboard players set %s %d" % (S("sips"), N.SIPS), "scoreboard players set %s 0" % S("sips_t"))
    fn("outfit", "clear @s", "item replace entity @s hotbar.0 with " + sword(), fill, "scoreboard players set %s -1" % S("mode_shown"), "scoreboard players set %s -1" % S("frame_shown"))
    fn("sips", "execute store result score #n cs if items entity @s hotbar.1 *[minecraft:custom_data~{cs_flask:1b}]",
       "execute unless score #n cs = %s run scoreboard players set %s 0" % (S("sips"), S("sips_t")), "scoreboard players operation %s = #n cs" % S("sips"),
       "execute if score %s matches ..%d run scoreboard players add %s 1" % (S("sips"), N.SIPS - 1, S("sips_t")),
       "execute if score %s matches %d.. if score %s matches 0 run %s" % (S("sips_t"), N.SIPS_BACK, S("act"), fill),
       "execute if score #second cs matches 0 positioned %s if entity @s[distance=..9] run %s" % (CAMP, fn("at_camp", "execute if score %s matches ..%d if score %s matches 0 run %s" % (S("sips"), N.SIPS - 1, S("act"), fill), "effect give @s minecraft:instant_health 1 1 true")),
       "execute if score #second cs matches 1 run clear @s minecraft:iron_sword[!minecraft:custom_data~{cs_sword:1b}]")
    sip_swaps()


# ---------------------------------------------------------------- the frame

def frame():
    put = lambda place, what: "execute positioned %s positioned ~%s ~ ~%s run %s" % (CAMP, f(place[0]), f(place[1]), what)
    block = lambda tag, state, shift, scale: "summon minecraft:block_display ~ ~ ~ {Tags:[\"cs\",\"%s\"],block_state:%s,teleport_duration:1,view_range:3f,transformation:{translation:[%s],left_rotation:[0f,0f,0f,1f],scale:[%s],right_rotation:[0f,0f,0f,1f]}}" % (
        tag, state, ",".join(f(c) + "f" for c in shift), ",".join(f(c) + "f" for c in scale))
    log = lambda name, axis: "{Name:\"minecraft:%s\",Properties:{axis:\"%s\"}}" % (name, axis)
    T, L = N.BEAM_THICK, N.BEAM_LONG
    beam = [block("cs_beam", log("stripped_spruce_log", "z"), (-T / 2, -T / 2, 0), (T, T, L - 0.5)), block("cs_beam", "{Name:\"minecraft:red_wool\"}", (-T / 2 - 0.06, -T / 2 - 0.06, L - 0.55), (T + 0.12, T + 0.12, 0.55)),
            block("cs_beam", "{Name:\"minecraft:iron_block\"}", (-T / 2 - 0.03, -T / 2 - 0.03, 1.2), (T + 0.06, T + 0.06, 0.22)), block("cs_beam", "{Name:\"minecraft:iron_block\"}", (-T / 2 - 0.03, -T / 2 - 0.03, 2.8), (T + 0.06, T + 0.06, 0.22))]
    straw = [block("cs_straw", "{Name:\"minecraft:dark_oak_fence\"}", (-0.5, 0, -0.5), (1, 1, 1)), block("cs_straw", log("hay_block", "y"), (-0.4, 0.62, -0.3), (0.8, 0.95, 0.6)),
             block("cs_straw", log("stripped_oak_log", "x"), (-0.85, 1.2, -0.09), (1.7, 0.18, 0.18)), block("cs_straw", "{Name:\"minecraft:carved_pumpkin\",Properties:{facing:\"south\"}}", (-0.28, 1.57, -0.28), (0.56, 0.56, 0.56))]
    body = ("summon minecraft:husk ~ ~ ~ {Tags:[\"cs\",\"cs_target\",\"cs_dummy_body\"],NoAI:1b,Silent:1b,NoGravity:1b,PersistenceRequired:1b,IsBaby:0b,CanPickUpLoot:0b,Health:1000f,attributes:[{id:\"minecraft:max_health\",base:1000},{id:\"minecraft:armor\",base:0},{id:\"minecraft:knockback_resistance\",base:1}],"
            "active_effects:[{id:\"minecraft:invisibility\",amplifier:0b,duration:-1,show_particles:0b}]}")
    marker = lambda tag: "summon minecraft:marker ~ ~ ~ {Tags:[\"cs\",\"%s\"]}" % tag
    at_post = [marker("cs_post"), marker("cs_aim"), marker("cs_push"), "summon minecraft:interaction ~ ~ ~ {Tags:[\"cs\",\"cs_target\",\"cs_post_body\"],width:0.7f,height:2f}", *beam]
    at_dummy = [marker("cs_dummy"), body, *straw]
    word = lambda place, text: put(place, "summon minecraft:text_display ~ ~3.1 ~ {Tags:[\"cs\"],billboard:\"center\",text:%s}" % json.dumps(text, ensure_ascii=False))
    steps = [put((STEPS[0] + x, STEPS[1] + z), "setblock ~ ~%d ~ minecraft:%s" % (y, what)) for x in range(4) for z, column in enumerate((["stone_brick_stairs[facing=south]"], ["stone_bricks", "stone_brick_stairs[facing=south]"], ["stone_bricks"] * 2 + ["stone_brick_stairs[facing=south]"],
             ["stone_bricks"] * 3, ["stone_bricks"] * 3, ["stone_bricks"] * 3, ["stone_bricks"] * 2, ["stone_bricks"])) for y, what in enumerate(column)]
    fn("make", "kill @e[tag=cs,type=!minecraft:player]", [put(POST, x) for x in at_post], [put(DUMMY, x) for x in at_dummy], "execute as @e[tag=cs_dummy] run rotate @s 180 0", "execute as @e[tag=cs_straw] run rotate @s 180 0",     # it looks at whoever comes from the camp
       word(DUMMY, "砍它  strike it"), word((STEPS[0] + 1.5, STEPS[1] + 4), "在台阶和边上试翻滚  roll on steps and edges"),
       put(POST, "setblock ~ ~ ~ minecraft:dark_oak_fence"), put(POST, "setblock ~ ~1 ~ minecraft:dark_oak_fence"), put(POST, "setblock ~ ~2 ~ minecraft:lantern"), steps)
    made = len(at_post) + len(at_dummy) + 2
    from documents import FIELD
    half = FIELD // 2 + 1
    fn("lawn", "execute if score #lawn cs matches 1 run return 0",
       "execute positioned %s store success score #lawn cs run fill ~-%d ~-1 ~-7 ~%d ~-1 ~%d minecraft:grass_block strict" % (CAMP, half, half, FIELD + 8), "execute if score #lawn cs matches 1 run " + call("make"))
    fn("fresh", ["scoreboard objectives add cs dummy"] + ["scoreboard objectives add cs_%s dummy" % p for p in PLAYER],
       "gamerule minecraft:locator_bar false", "gamerule minecraft:natural_health_regeneration false",
       ["scoreboard players set #%s cs %d" % (k, v) for k, v in (("3600", 3600), ("546", 546), ("1000", 1000), ("10", 10), ("-1", -1), ("step", round(STEP * 1000000)), ("still", 0), ("pk", -1), ("pt", 0), ("dt", 99), ("dstop", 0), ("cut_off", 0), ("landed", 0))],
       "schedule function %s:fight/tick 1t" % NAME)
    fn("tick", "schedule function %s:fight/tick 1t" % NAME, "execute unless entity @a run return 0",
       "scoreboard players add #tick cs 1", "scoreboard players operation #second cs = #tick cs", "scoreboard players set #n cs 20", "scoreboard players operation #second cs %= #n cs",
       "execute if score #second cs matches 0 run " + fn("seconds", call("lawn"), "execute if score #lawn cs matches 1 run " + call("camp"),
           "execute store result score #n cs if entity @e[tag=cs,type=!minecraft:player]", "execute if score #lawn cs matches 1 unless score #n cs matches %d run %s" % (made, call("make")), "effect give @a[gamemode=adventure] minecraft:saturation 1 0 true"),
       # a body that has fallen is in `@a` and not in `@e`
       "tag @a remove cs_live", "tag @e[type=minecraft:player,gamemode=adventure] add cs_live",
       call("post"), call("dummy"), call("numbers"), "execute as @a[gamemode=adventure] at @s run " + call("turn"), call("presses"), look.arcs())


def write():
    post()
    dummy()
    camp()
    outfit()
    frame()
