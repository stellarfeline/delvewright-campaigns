"""Every line of the scene, English and Chinese, in one place.

The words are the outline's (`campaigns/town-mirror/outline-5.md` and its Chinese
twin, "She comes" / "她来了"). To change a line, change it here and run
`make.py`; nothing else names it. `CLICKS` is the cat's talk beside you: one row
is one click, and the list may be shorter or longer. A line is a list of
subtitles, shown one after another where it is too long for one; where the other
language needs fewer, it says the same words again and they simply stay.
"""

CLICKS = [  # (the line, does she lean over and sniff first)
    ([("Prrrrrr…", "呼噜噜……")], False),
    ([("Don't.", "别吵。")], False),
    ([("…This is the cat's.", "……这是猫的。")], True),
]
SNIFFS = [("(She sniffs you.)", "（她闻了闻你。）")]
FELL = [("It fell.", "掉了。")]
SPEECH = [
    [("It is a very generous dinner tonight.", "今天的晚宴很丰盛。")],
    [("But it is missing a main course.", "但是少了一道猫最爱的主菜。"),
     ("The cat's favourite.", "但是少了一道猫最爱的主菜。")],
    [("It seems the cat will have", "看来，还要猫亲自动手，"),
     ("to lift a hand herself,", "看来，还要猫亲自动手，"),
     ("if the cat is to have", "才能吃到猫想吃的主菜了。"),
     ("the main course she wants.", "才能吃到猫想吃的主菜了。")],
]
MAREN = [("You promised you'd never lift a hand.", "您答应过，不动手的。")]
ANSWER = [
    [("The cat wasn't hungry when she promised.", "答应你的时候猫不饿，")],
    [("A hungry cat is blind, idiot. Cod is all she sees.", "饿了的猫只管盲目吃鱼。")],
]
SERVED = [("Cat first. You can wait.", "先紧着猫。你们不急。")]
PURR = [("Prrrrrr…", "呼噜噜……")]

ZH = {}  # English line -> its Chinese


def t(en, zh):
    assert ZH.get(en, zh) == zh, en
    ZH[en] = zh
    return en
