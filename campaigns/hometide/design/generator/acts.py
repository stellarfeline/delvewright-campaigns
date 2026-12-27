"""The small words a staged scene is written in: a sound, a clip, a timeline, a shot."""


def spot(anchor, *offset):
    return {"anchor": "anchor/" + anchor, **({"offset": list(offset)} if offset else {})}


def sound(name, at=None, volume=1.0, pitch=1.0, category="block"):
    e = {"type": "play-sound", "sound": "minecraft:" + name, "volume": volume, "pitch": pitch, "category": category}
    if at:
        e["at"] = dict(spot(*at) if isinstance(at, tuple) else spot(at), at="anchor")
    return e


def run(function):
    return {"type": "run", "function": function}


def clip(what, name):
    return {"type": "play-clip", "assembly": "assembly/" + what, "clip": name}


def built(what):
    return {"type": "spawn-assembly", "assembly": "assembly/" + what}


def puff(name, at, count, spread, speed=0.0):
    return {"type": "particle", "particle": "minecraft:" + name, "count": count, "speed": speed, "spread": list(spread),
            "at": spot(*at) if isinstance(at, tuple) else spot(at)}


def steps(*rows):
    """`(tick, [effects])`, in any order."""
    at = {}
    for tick, effects in rows:
        at.setdefault(int(tick), []).extend(effects)
    return {"type": "sequence", "steps": [{"at_ticks": k, "effects": at[k]} for k in sorted(at)]}


def starts(seconds):
    """The tick each shot of a cutscene starts on, and the tick it ends: a cut costs one tick."""
    out, t = [], 0
    for s in seconds:
        out.append(t)
        t += 20 * s + 1
    return out, t
