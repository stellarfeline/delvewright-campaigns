"""What a blow does to a player, by the game's own means: it is dealt by a body that holds a weapon, so armour, toughness, protection, the shield
and its breaking are the game's. The throw is an enchantment's impulse, worn for one tick. Being staggered is a change of the player's attributes."""
import json
import math
import os

import knight_numbers as N
from documents import ROOT

LIGHT, HEAVY, UNDER = "light", "heavy", "under"   # stopped whole by a shield; breaks it, and part goes through; goes under it
KIND = {LIGHT: "minecraft:mob_attack", HEAVY: "minecraft:mob_attack_no_aggro", UNDER: "minecraft:explosion"}   # what the shield tells them apart by
FIST = "@e[type=minecraft:armor_stand,tag=kd_fist,limit=1,sort=arbitrary]"
PUSHED = "@e[type=minecraft:marker,tag=kd_push,limit=1,sort=arbitrary]"
STEP = 0.02   # blocks a tick for each level of a throwing enchantment
WAYS = {"left": (1, 0, 0), "right": (-1, 0, 0), "up": (0, 1, 0), "down": (0, -1, 0), "ahead": (0, 0, 1), "back": (0, 0, -1)}
# it never wears out: a game's own shield is worn through by some forty of his light blows, which is one or two fights
SHIELD = {"block_delay_seconds": N.SHIELD_RAISE, "block_sound": "minecraft:item.shield.block", "disabled_sound": "minecraft:item.shield.break",
          "item_damage": {"threshold": 0, "base": 0, "factor": 0},
          "damage_reductions": [{"type": KIND[LIGHT], "base": 0, "factor": 1}, {"type": KIND[HEAVY], "base": 0, "factor": N.SHIELD_STOPS_HEAVY},
                                {"type": "#minecraft:is_projectile", "base": 0, "factor": 1}]}
# what in the hand can be used, what it is while its holder is staggered (the same to look at, and no use), and its look
TAKEN = [("minecraft:potion", "minecraft:glass_bottle", "minecraft:potion"), ("minecraft:bow", "minecraft:stick", "minecraft:bow"), ("minecraft:shield", "minecraft:bone", "minecraft:shield")]
SLOTS = ["hotbar.%d" % i for i in range(9)] + ["weapon.offhand"]
SLOWED = [("speed", "minecraft:movement_speed", N.STAGGER_SPEED - 1), ("swing", "minecraft:attack_speed", N.STAGGER_SWING - 1), ("harm", "minecraft:attack_damage", -1)]
WITH = None   # what else a player is who fights him: a level with a fighter of its own puts the answers here (see `bridge.py` in combat-step2)


def dump(path, value):
    path = os.path.join(ROOT, "beyond", *path)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as h:
        json.dump(value, h, indent=1)
        h.write("\n")


def write(fn, call, own, f):
    """The functions every blow shares."""
    for way, d in WAYS.items():
        dump(("enchantment", "knight", way + ".json"), {
            "description": {"text": "Thrown"}, "supported_items": "minecraft:stick", "weight": 1, "max_level": 255, "anvil_cost": 1, "slots": ["any"],
            "min_cost": {"base": 1, "per_level_above_first": 0}, "max_cost": {"base": 1, "per_level_above_first": 0},
            "effects": {"minecraft:tick": [{"effect": {"type": "minecraft:apply_impulse", "direction": d, "coordinate_scale": [1, 1, 1],
                                                       "magnitude": {"type": "minecraft:linear", "base": STEP, "per_level_above_first": STEP}}}]}})
    # a player uses something: the game says so through an advancement, which is taken back at once so that it can say it again
    dump(("advancement", "knight", "drinks.json"), {"criteria": {"drinks": {"trigger": "minecraft:using_item", "conditions": {"item": {"items": "minecraft:potion"}}}},
                                                    "rewards": {"function": "{{own:knight/drinks}}"}})
    fn("drinks", "advancement revoke @s only {{own:knight/drinks}}", "scoreboard players set @s kd_drink %d" % N.DRINK_SEEN)

    # the throw: #along and #up in thousandths, along the way the function is called facing; it is worn as an enchantment for one tick
    axes = (("x", "^1 ^ ^"), ("y", "^ ^1 ^"), ("z", "^ ^ ^1"))
    at = lambda name: ["execute store result score #%s%d kd run data get entity %s Pos[%d] 1000" % (name, i, PUSHED, i) for i in range(3)]
    less = lambda name: ["scoreboard players operation #%s%d kd -= #o%d kd" % (name, i, i) for i in range(3)]
    fn("throw",
       "execute store result score #give kd run attribute @s minecraft:knockback_resistance get 1000",
       "scoreboard players operation #give kd *= #-1 kd", "scoreboard players add #give kd 1000",
       ["scoreboard players operation #%s kd *= #give kd" % k for k in ("along", "up")], ["scoreboard players operation #%s kd /= #1000 kd" % k for k in ("along", "up")])
    fn("throw", WITH.throw if WITH else [
       "execute at @s run tp %s ~ ~ ~" % PUSHED, at("o"),
       "execute positioned as @s rotated ~ 0 run tp %s ^ ^ ^1" % PUSHED, at("w"), less("w"),
       [x for i in (0, 2) for x in ("scoreboard players operation #w%d kd *= #along kd" % i, "scoreboard players operation #w%d kd /= #1000 kd" % i)],
       # the ground holds a standing body back in the very tick the impulse is given: what is lost to it is added beforehand
       [x for i in (0, 2) for x in ("execute if entity @s[nbt={OnGround:1b}] run scoreboard players operation #w%d kd *= #1000 kd" % i, "execute if entity @s[nbt={OnGround:1b}] run scoreboard players operation #w%d kd /= #drag kd" % i)],
       "scoreboard players operation #w1 kd = #up kd",
       [x for name, where in axes for x in (
           "execute at @s run tp %s %s" % (PUSHED, where), *at("a"), *less("a"), *("scoreboard players operation #a%d kd *= #w%d kd" % (i, i) for i in range(3)),
           "scoreboard players operation #a0 kd += #a1 kd", "scoreboard players operation #a0 kd += #a2 kd", "scoreboard players operation #a0 kd /= #unit kd",
           "scoreboard players operation #+%s kd = #a0 kd" % name, "scoreboard players operation #-%s kd = #a0 kd" % name, "scoreboard players operation #-%s kd *= #-1 kd" % name,
           *("execute if score #%s%s kd matches ..0 run scoreboard players set #%s%s kd 0" % (s, name, s, name) for s in "+-"))],
       "item replace entity @s saddle with minecraft:stick[minecraft:equippable={slot:\"saddle\",equip_sound:\"minecraft:intentionally_empty\"},minecraft:enchantments={\"minecraft:vanishing_curse\":1}]",
       "item modify entity @s saddle {\"function\":\"minecraft:set_enchantments\",\"enchantments\":{%s}}" % ",".join(
           "\"{{own:knight/%s}}\":{\"type\":\"minecraft:score\",\"target\":{\"type\":\"minecraft:fixed\",\"name\":\"#%s\"},\"score\":\"kd\"}" % (way, who)
           for way, who in (("left", "+x"), ("right", "-x"), ("up", "+y"), ("down", "-y"), ("ahead", "+z"), ("back", "-z"))),
       "scoreboard players set @s kd_thrown 2"])

    # staggered: #stagger ticks
    fn("stagger",
       "scoreboard players operation @s kd_stag = #stagger kd",
       ["attribute @s %s modifier remove {{ns}}:stagger_%s" % (a, n) for n, a, _ in SLOWED],
       ["attribute @s %s modifier add {{ns}}:stagger_%s %s add_multiplied_total" % (a, n, f(v)) for n, a, v in SLOWED],
       ["execute if items entity @s %s %s run item modify entity @s %s [{\"function\":\"minecraft:set_item\",\"item\":\"%s\"},{\"function\":\"minecraft:set_components\",\"components\":{\"minecraft:item_model\":\"%s\"}}]" % (
           s, real, s, useless, look) for s in SLOTS for real, useless, look in TAKEN],
       "execute at @s run playsound minecraft:entity.player.attack.knockback player @a ~ ~1 ~ 0.9 0.7",
       "execute if score #stagger kd matches 13.. at @s run playsound minecraft:item.armor.equip_netherite player @a ~ ~1 ~ 1.2 0.6",
       "execute if score #stagger kd matches ..12 rotated as @s run rotate @s ~ ~%d" % N.STAGGER_NOD["light"],
       "execute if score #stagger kd matches 13.. rotated as @s run rotate @s ~ ~%d" % N.STAGGER_NOD["heavy"])
    fn("steady", "scoreboard players set @s kd_stag %d" % -N.STAGGER_FREE,
       ["attribute @s %s modifier remove {{ns}}:stagger_%s" % (a, n) for n, a, _ in SLOWED],
       ["execute if items entity @s %s %s run item modify entity @s %s [{\"function\":\"minecraft:set_item\",\"item\":\"%s\"},{\"function\":\"minecraft:set_components\",\"components\":{\"minecraft:item_model\":\"%s\"}}]" % (
           s, useless, s, real, look) for s in SLOTS for real, useless, look in TAKEN])
    fn("players",   # each tick, whether there is a fight or not, so that nobody is left with any of it
       "scoreboard players add @a kd_thrown 0", "scoreboard players add @a kd_stag 0", "scoreboard players add @a kd_drink 0", "scoreboard players add @a kd_tired 0",
       "scoreboard players remove @a[scores={kd_thrown=1..}] kd_thrown 1", "execute as @a[scores={kd_thrown=1}] run item replace entity @s saddle with minecraft:air",
       "scoreboard players add @a[scores={kd_stag=..-1}] kd_stag 1",
       "scoreboard players remove @a[scores={kd_stag=1..}] kd_stag 1", "execute as @a[scores={kd_stag=0},tag=kd_stagger] run " + call("steady"),
       "tag @a remove kd_stagger", "tag @a[scores={kd_stag=1..}] add kd_stagger",
       "scoreboard players remove @a[scores={kd_drink=1..}] kd_drink 1", "scoreboard players remove @a[scores={kd_tired=1..}] kd_tired 1",
       "execute as @a[tag=!kd_met,gamemode=adventure] if items entity @s container.* minecraft:iron_sword run " + fn(
           "met", "tag @s add kd_met", "function {{own:knight/wear/%s}}" % N.WORN,
           WITH.met if WITH else
           ["execute if items entity @s %s minecraft:shield run item modify entity @s %s {\"function\":\"minecraft:set_components\",\"components\":{\"minecraft:blocks_attacks\":%s}}" % (s, s, json.dumps(SHIELD)) for s in SLOTS],
           [] if WITH else "execute unless items entity @s weapon.offhand * if items entity @s hotbar.2 minecraft:shield run item replace entity @s weapon.offhand from entity @s hotbar.2",
           [] if WITH else "execute if items entity @s weapon.offhand minecraft:shield if items entity @s hotbar.2 minecraft:shield run item replace entity @s hotbar.2 with minecraft:air"),
       "execute as @a run attribute @s minecraft:movement_speed base set %s" % f(N.PLAYER_SPEED),
       "execute as @a run attribute @s minecraft:entity_interaction_range base set %s" % f(N.PLAYER_REACH))


def blow(fn, call, f, name, damage, kind, source, touched="kd_hit", push=None, quick=False):
    """What a player the blow touches gets, once a blow. `source` is the place it comes from: the game measures the shield and its own small push from there."""
    along, up, way = N.PUSH[push or name]
    facing = "execute %s " % source + ("facing entity @s feet " if way == "out" else "rotated ~%s 0 " % f(way) if way else "")
    hand = {LIGHT: "minecraft:stick", HEAVY: "minecraft:stick[minecraft:weapon={disable_blocking_for_seconds:%s}]" % f(N.SHIELD_BROKEN)}
    thrown = lambda share: ["scoreboard players set #along kd %d" % round(along * 1000 * share), "scoreboard players set #up kd %d" % round(up * 1000 * share),
                            facing + "run " + call("throw")]
    stag = N.STAGGER[push or name]
    tires = kind == LIGHT and not quick
    free = "execute unless score @s kd_stag matches ..-1 unless score @s kd_stag matches 1.. run "
    return fn("blow/" + name,
              "tag @s add " + touched,
              WITH.before(name, tires) if WITH else [],
              "scoreboard players set @s kd_block 0", [] if WITH else "scoreboard players operation #tired kd = @s kd_tired",
              "%s run tp %s ~ ~-20 ~" % ("execute " + source, FIST),
              "item replace entity %s weapon.mainhand with %s" % (FIST, hand[HEAVY if kind == HEAVY else LIGHT]),
              "execute if score %s matches 1.. run item replace entity %s weapon.mainhand with %s" % ("#tired kd" if WITH else "@s kd_tired", FIST, hand[HEAVY]) if tires or WITH and kind == LIGHT else [],
              "execute store success score #through kd run damage @s %s %s by %s" % (f(damage), KIND[kind], FIST),
              "execute if score @s kd_block matches 1.. run return run " + fn(
                  "blow/%s_held" % name, "scoreboard players add #held_%s kd 1" % name,
                  [] if quick else "scoreboard players set @s kd_tired %d" % (N.SHIELD_TIRES if kind == LIGHT else 0),
                  ["execute if score #tired kd matches 1.. run scoreboard players set #through kd 1", "execute if score #tired kd matches 1.. run scoreboard players set @s kd_tired 0"] if tires or WITH and kind == LIGHT else [],
                  "execute at @s rotated ~ 0 run particle minecraft:crit ^ ^1.2 ^0.6 0.2 0.3 0.2 0.3 %d" % (12 if kind == HEAVY else 6),
                  "scoreboard players set #stagger kd %d" % N.STAGGER_HELD, WITH.held(name) if WITH else [], "execute if score #through kd matches 1 unless score @s kd_stag matches ..-1 unless score @s kd_stag matches 1.. run " + call("stagger"),
                  thrown(N.PUSH_HELD)),
              "execute if score #through kd matches 0 run return 0",
              "scoreboard players add #hit_%s kd 1" % name,
              "execute at @s run playsound minecraft:entity.player.attack.%s hostile @a ~ ~1 ~ 1 0.8" % ("crit" if stag >= 13 else "strong"),
              "execute at @s run particle minecraft:crit ~ ~0.8 ~ 0.3 0.3 0.3 0.4 %d" % damage,
              "execute if entity @s[nbt={Health:0f}] run return 0",
              "scoreboard players set #stagger kd %d" % stag, free + (WITH.shaken(name, kind) if WITH else call("stagger")),
              thrown(1))
