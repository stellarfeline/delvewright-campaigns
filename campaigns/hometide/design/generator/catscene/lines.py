"""Every line of the scene, English and Chinese, in one place. The words are the design's
(`campaigns/town-mirror/outline-5.md` and its Chinese twin, "She comes") and are not to be changed by a letter.

A line runs along the bottom of the picture, whole. The one pair that stands apart is a line too long for a screen."""

ZH = {}  # English line -> its Chinese


def t(en, zh):
    assert ZH.get(en, zh) == zh, en
    ZH[en] = zh
    return en


AGAIN = [t("The table again. The ropes again.", "又是长桌，又是绳子。"), t("\"There. Now you're presentable.\"", "“好了。这样才像样。”")]
PURR = t("Prrrrrr…", "呼噜噜……")
DONT = t("Don't.", "别吵。")
SNIFFS = t("(She sniffs you.)", "（她闻了闻你。）")
MINE = t("…This is the cat's.", "……这是猫的。")
FELL = t("It fell.", "掉了。")
GENEROUS = t("It is a very generous dinner tonight.", "今天的晚宴很丰盛。")
MISSING = t("But it is missing a main course. The cat's favourite.", "但是少了一道猫最爱的主菜。")
HERSELF = [t("It seems the cat will have to lift a hand herself,", "看来，还要猫亲自动手，"),
           t("if the cat is to have the main course she wants.", "才能吃到猫想吃的主菜了。")]
PROMISED = t("\"You promised you'd never lift a hand.\"", "“您答应过，不动手的。”")
HUNGRY = [t("The cat wasn't hungry when she promised.", "答应你的时候猫不饿，"),
          t("A hungry cat is blind, idiot. Cod is all she sees.", "饿了的猫只管盲目吃鱼。")]
FIRST = t("Cat first. You can wait.", "先紧着猫。你们不急。")
TITLE = t("The Cat's Breakfast", "猫的早饭")
