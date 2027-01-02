"""Where the two sides meet: what the knight's blows ask of a player, and what a player's blow does to him.

One rule throws and staggers a player, and it is the knight's own (`hits.py`): the blow says how long, the armour's poise says whether, and the fighter's action is
dropped for as long as it lasts. The fighter adds only what is his: a roll that lets the blow pass, a shield that is paid for with stamina, and a heavy blow of his own
that a quick one does not stop."""
import combat_numbers as N
import fight
import hits
import knight
import knight_numbers as K
from fight import S
from out import NAME, call, f, flat, fn, say

FIGHTER, PLAIN = "if score @s cs_mode matches 0", "if score @s cs_mode matches 1"
HEAVY_COST = 30     # a heavy blow breaks the shield whatever is behind it, and this is what it takes as well


class Bridge:
    throw = ["scoreboard players operation #along cs = #along kd", "scoreboard players operation #up cs = #up kd", call("throw")]
    met = []     # the level puts sword, flask and shield in everybody's hands itself

    @staticmethod
    def before(name, tires):
        cost = K.GUARD_COST.get(name)
        return ["execute if score %s matches 1 run return run %s" % (S("safe"), call("dodged")), ["tag @s add kd_ghosted"] if name == "charge" else [], "scoreboard players set #tired kd 0",
                ["execute %s if score %s matches ..%d run scoreboard players set #tired kd 1" % (FIGHTER, S("stam"), cost)] if cost else [],
                ["execute %s run scoreboard players operation #tired kd = @s kd_tired" % PLAIN] if tires else []]

    @staticmethod
    def held(name):
        cost = K.GUARD_COST.get(name)
        paid = "stopped/%s" % (cost or "broken")
        if paid not in fight_files():
            fn(paid, "scoreboard players remove %s %d" % (S("stam"), cost or HEAVY_COST), "execute if score %s matches ..0 run scoreboard players set %s 0" % (S("stam"), S("stam")), "scoreboard players set %s 0" % S("idle"),
               "execute if score #through kd matches 1 run scoreboard players set #stagger kd %d" % K.STAGGER_OPENED if cost else [],
               ["execute if score #through kd matches 1 run " + x for x in say("盾被打开了  guard broken", "red")])
        return "execute %s run %s" % (FIGHTER, call(paid))

    @staticmethod
    def shaken(name, kind):
        v = K.SHAKES[name]
        if "shaken/%d" % v not in fight_files():
            fn("shaken/%d" % v, "execute if score %s matches 1 run return 0" % S("hard") if v < 99 else [],
               "scoreboard players remove %s %d" % (S("poise"), v), "scoreboard players set %s 0" % S("poise_t"), "execute if score %s matches 1.. run return 0" % S("poise"),
               "scoreboard players operation %s = %s" % (S("poise"), S("tough")), "scoreboard players add #staggers cs 1", "function %s:knight/stagger" % NAME)
        return call("shaken/%d" % v)


def fight_files():
    from out import FILES
    return FILES


def struck(a):
    """A fighter's blow on any of the knight's bodies: once a blow, however many of them it passes through. Run from a corner of the cube that touched, 0.65 off its middle."""
    h, big = a["hit"], a["chain"] == "big"
    at = "execute positioned ~0.65 ~0.65 ~0.65 run "
    return ["scoreboard players add #struck kd %d" % round(h["damage"] * 10), "scoreboard players add #tip kd %d" % h["tips"], "scoreboard players add #landed cs 1",
            [at + x for x in (["playsound minecraft:entity.player.attack.crit player @a ~ ~ ~ 1.4 0.6", "playsound minecraft:block.anvil.land player @a ~ ~ ~ 0.5 1.3", "playsound minecraft:item.mace.smash_ground player @a ~ ~ ~ 0.8 1.2",
                               "particle minecraft:enchanted_hit ~ ~ ~ 0.3 0.3 0.3 0.5 24 force", "particle minecraft:wax_on ~ ~ ~ 0.25 0.25 0.25 6 14 force"] if big else
                              ["playsound minecraft:entity.player.attack.strong player @a ~ ~ ~ 1.2 0.9", "particle minecraft:crit ~ ~ ~ 0.2 0.2 0.2 0.5 12 force"])]]


def join():
    """Before either side is written."""
    hits.WITH = Bridge
    hits.TAKEN = [t for t in hits.TAKEN if t[0] not in ("minecraft:shield", "minecraft:potion")]     # shield and flask are let down by the fight itself, for a blow as for a stagger
    fight.LAND = struck
    fight.PUSHED = hits.PUSHED


def after():
    """Once both are written: what the knight's rule of a stagger does to the fighter's action, and its end."""
    knight.fn("stagger", "execute %s run %s" % (FIGHTER, fn("reeled", "scoreboard players operation #cut cs = %s" % S("wind"), call("start/reel"),
              "execute if score #cut cs matches 1 run " + fn("cut_off", "scoreboard players add #cut_off cs 1", say("你的招被打断  struck out of your blow", "red")))), "execute %s run %s" % (PLAIN, call("sip_stopped")), call("shield_down"))
    knight.fn("steady", "execute %s if score %s matches 3 run %s" % (FIGHTER, S("kind"), call("free")), "execute %s run %s" % (PLAIN, call("sip_allowed")), call("shield_up"))
