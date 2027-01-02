"""The camp, what is in your hands, and the frame round both sides: the knight's tick runs the fighter's."""
import json
import os

import combat_numbers as N
import field
import fight
import hits
import knight
import look
from fight import PLAYER, S
from out import NAME, ROOT, call, dump, f, fn, sound

MODES = [("重剑士\nthe weighty fighter", "重剑士  the weighty fighter"), ("原版的剑\nthe game's own sword", "原版的剑  the game's own sword")]
SIGN = [("gold", "重剑士的招式  THE WEIGHTY FIGHTER"),
        ("white", "攻击：轻击，再点一下接第二下\nattack: light blow, again for the second"),
        ("white", "疾跑键 + 攻击：重击；同时按前进会冲出去\nsprint key + attack: heavy blow; with forward, you lunge"),
        ("white", "潜行键 + 方向，或同一方向连点两下：翻滚；只点潜行键：后撤\nsneak + a direction, or tap it twice: roll; tap sneak alone: step back"),
        ("white", "使用：举盾；挡下一击要花体力，空了就被打开\nuse: shield; each blow it stops costs stamina, and empty it opens"),
        ("white", "第二格药瓶：按住喝，挨打会断\nslot 2, flask: hold to drink, a blow cuts it off"),
        ("yellow", "经验条是体力。他的黄条打满，他就失衡\nthe green bar is stamina. Fill his yellow bar and he is off balance")]


def camp():
    field.GROUPS = {"mode": ("你的打法  YOUR SWORD", MODES)}
    field.ROWS = [("mode", 3.6, 6)]
    N.CHOSEN["mode"] = 0
    mode = S("mode")
    # what the switch changes of the body and the hands at once; also run for a player the level has not met yet
    fn("settled", "scoreboard players set %s -1" % S("mode_shown"), "scoreboard players set %s 0" % S("lift"), "attribute @s minecraft:movement_speed modifier remove %s:run" % NAME, "attribute @s minecraft:jump_strength base set 0.42",
       # the fighter's sneak is a roll's key, and sneaking does not slow him; the game's own player sneaks as ever
       "execute if score %s matches 0 run attribute @s minecraft:sneaking_speed base set 1" % mode, "execute if score %s matches 1 run attribute @s minecraft:sneaking_speed base set 0.3" % mode, call("free"), call("outfit"))
    fn("status", "scoreboard players set %s 30" % S("say"), "execute positioned %s unless entity @s[distance=..14] run return 0" % field.CAMP, ["execute if score %s matches %d run title @s actionbar %s" % (mode, i, json.dumps(short, ensure_ascii=False)) for i, (_, short) in enumerate(MODES)])
    field.camp()
    # the armour stands answer the fighter's sword too, whose click no body feels
    fn("pointed", ["execute if entity @s[tag=kd_set_%s] as @a[tag=cs_me,limit=1] run return run function %s:knight/wear/%s" % (key, NAME, key) for key, _, _ in knight.SETS])
    for key, _, _ in knight.SETS:
        knight.fn("wear/" + key, "scoreboard players set %s %d" % (S("tough"), N.POISE[key]), "scoreboard players set %s %d" % (S("poise"), N.POISE[key]), "scoreboard players set %s %d" % (S("set"), [k for k, _, _ in knight.SETS].index(key)))
    lines = json.dumps([{"text": "", "color": "white"}] + [{"text": text + ("\n" if i + 1 < len(SIGN) else ""), "color": colour} for i, (colour, text) in enumerate(SIGN)], ensure_ascii=False)
    fn("sign", "execute if entity @e[type=minecraft:text_display,tag=cs_sign] run return 0",
       "execute positioned %s run summon minecraft:text_display ~-3.2 ~1 ~5 {Tags:[\"cs_sign\"],billboard:\"vertical\",background:-1442840576,line_width:400,text:%s,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[0.62f,0.62f,0.62f],right_rotation:[0f,0f,0f,1f]}}" % (field.CAMP, lines))


def outfit():
    """Sword, flask and shield; for the game's own sword its own, and a bow."""
    guard = json.dumps(hits.SHIELD)
    shield = 'minecraft:shield[minecraft:item_model="%s:shield",minecraft:unbreakable={},minecraft:blocks_attacks=%s,minecraft:use_effects={speed_multiplier:%sf,can_sprint:false},minecraft:tooltip_display={hide_tooltip:true},minecraft:custom_name={"text":"盾  Shield","italic":false}]' % (NAME, guard, f(N.SHIELD_SPEED))
    fn("outfit", ["clear @s minecraft:" + x for x in ("iron_sword", "bow", "arrow", "potion", "glass_bottle", "shield")], "item replace entity @s weapon.offhand with " + shield,
       "execute if score %s matches 0 run item replace entity @s hotbar.0 with %s" % (S("mode"), field.sword()),
       "execute if score %s matches 1 run item replace entity @s hotbar.0 with minecraft:iron_sword[minecraft:unbreakable={},minecraft:custom_data={cs_plain:1b}]" % S("mode"),
       "execute if score %s matches 1 run item replace entity @s hotbar.2 with minecraft:bow[minecraft:unbreakable={},minecraft:enchantments={\"minecraft:infinity\":1}]" % S("mode"),
       "execute if score %s matches 1 run item replace entity @s hotbar.8 with minecraft:arrow" % S("mode"),
       call("sips_full"), "scoreboard players set %s -1" % S("mode_shown"), "scoreboard players set %s -1" % S("frame_shown"))
    fn("sips_full", "clear @s *[minecraft:custom_data~{cs_flask:1b}]", "item replace entity @s hotbar.1 with %s %d" % (field.flask(), N.SIPS), "scoreboard players set %s 0" % S("refill"))
    fn("sips", "execute if score %s matches 1.. if score %s matches 0 run %s" % (S("refill"), S("act"), call("sips_full")))
    field.sip_swaps(bare=True)
    lowered = lambda on: "execute if items entity @s weapon.offhand minecraft:shield run item modify entity @s weapon.offhand {\"function\":\"minecraft:set_components\",\"components\":{%s}}" % ("\"!minecraft:blocks_attacks\":{}" if on else "\"minecraft:blocks_attacks\":" + guard)
    fn("shield_down", lowered(True))
    fn("shield_up", lowered(False))
    dump(("advancement", "fight", "guards.json"), {"criteria": {"guards": {"trigger": "minecraft:using_item", "conditions": {"item": {"items": "minecraft:shield"}}}}, "rewards": {"function": NAME + ":fight/guards"}})
    fn("guards", "advancement revoke @s only %s:fight/guards" % NAME, "scoreboard players set %s 2" % S("guard"))


def frame():
    more = PLAYER + ["poise", "poise_t", "tough", "set", "refill"]
    knight.fn("fresh", ["scoreboard objectives add cs dummy"] + ["scoreboard objectives add cs_%s dummy" % p for p in more],
              "gamerule minecraft:locator_bar false", "gamerule minecraft:natural_health_regeneration false",
              ["scoreboard players set #%s cs %d" % kv for kv in (("3600", 3600), ("546", 546), ("1000", 1000), ("10", 10), ("-1", -1), ("step", round(fight.STEP * 1000000)))],
              ["scoreboard players add #%s %s 0" % (k, o) for k, o in (("struck", "kd"), ("tip", "kd"), ("open", "kd"), ("landed", "cs"), ("cut_off", "cs"), ("staggers", "cs"))],
              # he is whole, and so is everybody's flask
              "scoreboard players set @a cs_refill 1")
    fn("fallen", "scoreboard players set %s 1" % S("refill"))
    # the game's own sword: none of the fighter's machinery, only what both need
    fn("plain", "execute unless items entity @s hotbar.0 *[minecraft:custom_data~{cs_plain:1b}] run " + call("outfit"), "scoreboard players remove @s[scores={cs_worn=1..}] cs_worn 1", "execute if score %s matches 1 run item replace entity @s saddle with minecraft:air" % S("worn"),
       "execute if score %s matches 1.. run %s" % (S("act"), call("free")), "execute if score %s matches 1.. run %s" % (S("bar"), fn("no_bar", "xp set @s 0 points", "xp set @s 0 levels", "scoreboard players set %s 0" % S("bar"))), call("sips"),
       "scoreboard players remove %s 1" % S("say"), "execute if score %s matches ..0 run %s" % (S("say"), call("status")))
    each = fn("each", ["scoreboard players add @s cs_%s 0" % p for p in ("poise", "poise_t", "tough", "set", "refill")],
              "execute if score #second cs matches 0 if score @s cs_set matches 1.. unless items entity @s armor.chest * run " + fn("dressed", ["execute if score @s cs_set matches %d run function %s:knight/wear/%s" % (i, NAME, key) for i, (key, _, _) in enumerate(knight.SETS)]),
              "scoreboard players add @s cs_poise_t 1", "execute if score @s cs_poise_t matches %d.. run scoreboard players operation @s cs_poise = @s cs_tough" % N.POISE_WAIT,
              call("turn"))
    # the knight's tick calls this before he does anything, so a roll begun in a tick is a roll for the blow of that tick
    knight.fn("players", "scoreboard players add #tick cs 1", "scoreboard players operation #second cs = #tick cs", "scoreboard players set #n cs 20", "scoreboard players operation #second cs %= #n cs",
              "execute if score #second cs matches 0 run " + fn("seconds", call("camp"), call("sign"), "tag @e[type=minecraft:interaction,tag=kd_set] add cs_choice", "effect give @a[gamemode=adventure] minecraft:saturation 1 0 true",
                  "clear @a[gamemode=adventure] minecraft:iron_sword[!minecraft:custom_data~{cs_sword:1b},!minecraft:custom_data~{cs_plain:1b}]"),
              "tag @a remove cs_live", "tag @e[type=minecraft:player,gamemode=adventure] add cs_live", "tag @e[tag=kd_flesh,type=!minecraft:player,tag=!cs_target] add cs_target",
              "execute as @a[gamemode=adventure] at @s run " + each, "function %s:knight/camp_clicks" % NAME, call("presses"), look.arcs())



def pack():
    """The shield's own picture is the game's; it is named here so that letting it down and up again does not dip the hand that holds it."""
    held = lambda base: {"type": "minecraft:special", "base": "minecraft:item/" + base, "model": {"type": "minecraft:shield"}}
    with open(os.path.join(ROOT, "pack", "assets", NAME, "items", "shield.json"), "w") as h:
        json.dump({"hand_animation_on_swap": False, "model": {"type": "minecraft:condition", "property": "minecraft:using_item", "on_false": held("shield"), "on_true": held("shield_blocking")}}, h, indent=1)
        h.write("\n")


def write():
    camp()
    outfit()
    frame()
