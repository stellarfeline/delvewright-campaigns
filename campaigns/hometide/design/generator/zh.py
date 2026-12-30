"""Every line of the campaign in Chinese, in the order it is played: the table `delvec l10n-apply` reads,
written by `python3 make.py --zh <file>`.

Written from what each line is for and who says it, and not from the English sentence. A line of the cat's, or of her scene,
stands beside its English in `cat.py` and `catscene/lines.py`, and is taken from there."""
from catscene.lines import ZH as HERS

ZH = {}


def says(lines):
    for en, zh in lines.items():
        assert ZH.get(en, zh) == zh, en
        ZH[en] = zh


# --- 上岸 ------------------------------------------------------------------------------
says({
    "Hometide": "归潮节",
    "A Guest": "客人",
    "You came for the festival.": "来过节的。",
    "Hometide Cordial": "归潮甜酒",
    "Leave the barrels, crates and cupboards alone. If you need something, your journal says where it is.":
        "镇上人家的桶、箱子和柜子不用挨个翻，要用什么，任务里会说。",
    "Land on the quay and be put to work.": "在码头上岸，马上有活儿干。",
    "Talk to Maren": "找玛伦说话",
    "She is on the quay, holding the guest list.": "码头上拿着宾客名单的那位。",
    "Maren": "玛伦",
    "Perfect timing, we're short of hands! Let me count you... good, all here. I'm Maren, I run the harbour. There's a lamp to go "
    "up over the long table. Straight up the main street, all the way to the square. After that, do as much as you like, or as little.":
        "来得正好，正缺人手！我数数……好，一个不少。我是玛伦，管码头的。广场长桌上头还有一盏灯没挂，顺着大街一直往上走，到头就是。"
        "挂完随你们，想多干就多干，想歇着就歇着。",
    "Happy to help.": "没问题。",
    "You'll hang the lamp first.": "先去挂灯。",
    "Who else needs a hand?": "还有谁缺人手？",
    "I've got it written down. Sigurd, in the bakery just below the square: the cooking. Further down the street, Tove: five lamps to hang. "
    "Half way down is the smithy, with Torvald inside and old weapons to sharpen, and Hanne just outside with her barrels. Brann's at the "
    "cathedral, looking for something. And the lighthouse wants its oil. The can's here on the quay, by the wall.":
        "都记着呢。广场下来几步是面包房，西格德在里头忙着做菜。再往下，托韦有五盏路灯要挂。大街半道上是铁匠铺，托瓦尔德在屋里，有旧兵器要磨；"
        "汉娜在门口，守着几桶酒。布兰在大教堂那边，找东西呢。还有灯塔，缺油，油桶就在这码头的墙根底下。",
})

says({  # 客人须知
    "Notes for Our Guests": "客人须知",
    "Welcome to Kelderby, and a happy Hometide!\n\nMaren meets every boat on the quay: see her first. The lamp on the square comes "
    "first. After that, help whoever you like, in any order, or nobody at all.":
        "欢迎来窖湾过归潮节！\n\n上了岸，先去找码头上的玛伦。头一件活儿是挂广场上那盏灯，挂完爱帮谁帮谁，不帮也行。",
    "Winches, ropes, wedges, grindstones, mats: look at the thing and press [[key|use]].\n\nIf you were given something to bring, hold it in your "
    "hand first.\n\nWhat you have taken on is written in this book.":
        "绞盘、绳子、楔子、磨石、餐垫，对准了按[[key|use]]。\n\n要送、要接、要摆的东西，先拿在手上，再对准地方按。\n\n接了哪些活儿，这本册子里都记着。",
    "Bread when you are hungry. Hometide Cordial when you have taken a tumble.\n\nWhen you have done enough, talk to Maren at the long "
    "table, and supper begins.":
        "饿了吃面包，磕着碰着了喝口归潮甜酒。\n\n忙够了，去长桌找玛伦，跟她说一声就开席。",
})

# --- 第一盏灯：玛伦 ----------------------------------------------------------------------
says({
    "Hang the lamp over the long table.": "把长桌上头的灯挂起来。",
    "Use the winch": "摇绞盘",
    "At the top of the main street, on the square, beside the long table.": "大街走到顶就是广场，绞盘在长桌旁边。",
    "The winch of the lamp over the long table.": "长桌上头那盏灯的绞盘。",
    "The lamp is up.": "灯挂好了。",
    "Maren: Lovely! Now give that cord a tug. We always test it.": "玛伦：漂亮！来，把那根灯绳拉一下，挂完都得试试。",
    "Use the lamp cord": "拉灯绳",
    "It hangs over the middle of the long table.": "垂在长桌正中间。",
    "The cord of the lamp over the long table.": "长桌上头那盏灯的灯绳。",
    "Maren: There! One tug and down it comes. That's a lamp hung properly.": "玛伦：瞧，一拉就掉！这才叫挂好了。",
    "Maren: And up it goes again. That's all I need! But half the town could use a hand: a lamplighter called Tove, Hanne with her "
    "barrels, Torvald the smith, Brann the bell-ringer, Sigurd the cook. Help whoever you like. Supper is when you say so.":
        "玛伦：好，我再把它升上去。我这儿没活儿了！别处可都缺人：管灯的托韦，搬酒的汉娜，铁匠托瓦尔德，敲钟的布兰，厨子西格德，"
        "爱帮谁帮谁。几时开席，你们说了算。",
})

says({  # 玛伦在长桌边
    "The winch is right there, by the table. Round it goes, until the lamp's all the way up.": "绞盘就在桌子边上。摇吧，摇到顶为止。",
    "Go on, give that cord a tug. We always test it.": "来，把那根灯绳拉一下，挂完都得试试。",
    "Where do I find everybody?": "他们都在哪儿？",
    "Sigurd is in the bakery, just below the square. Tove is further down the street, under her lamps. Half way down is the smithy: Torvald "
    "inside, Hanne outside with her barrels. Brann is at the cathedral. And the lighthouse has its oil can standing on the quay, by the wall.":
        "西格德在面包房，广场下去几步就是。再往下走是托韦，守着她的灯。大街半道上是铁匠铺，托瓦尔德在里头，汉娜在门口，守着酒桶。"
        "布兰在大教堂。灯塔的油桶搁在码头墙根底下。",
    "All here? Then hear me first. Once we sit down, the day is over, and whatever isn't done by then stays undone.":
        "人齐了？那我先说一声：一坐下，今天就算过完了，没干完的活儿，也就不干了。",
    "Let's eat.": "开席吧。",
    "Not yet.": "再等等。",
})

# --- 挂灯：托韦，喘着气，一句赶一句 ----------------------------------------------------------
says({
    "Tove": "托韦",
    "Hang the street lamps with Tove.": "帮托韦挂路灯。",
    "Are you the helpers? Oh, good! Five lamps, all the way down to the water! There's a winch at every one. You wind, up it goes, and on to the next. I've only got the two legs!":
        "是来帮忙的吧？呼……太好了！五盏路灯，一直挂到水边！每盏底下都有绞盘，摇一摇就上去了，摇完赶紧下一盏。我就两条腿，跑不过来呀！",
    "Leave them to us.": "交给我们吧。",
    "Use the lamp winches": "摇路灯的绞盘",
    "Use the next lamp winch": "摇下一盏的绞盘",
    "Five of them, one at every lamp, down the main street to the quay.": "一盏灯一个，一共五个，顺着大街一直到码头。",
    "The winch of a street lamp.": "路灯的绞盘。",
    "This lamp is up.": "这盏挂好了。",
    "All five! Now nobody can miss the way up, not even from the sea!": "五盏全亮啦！这下打海上来的，也走不岔了！",
    "Tove: All five! Now nobody can miss the way up, not even from the sea!": "托韦：呼……五盏全亮啦！这下打海上来的，也走不岔了！",
})

# --- 搬酒：汉娜，嗓门大，爱笑 ----------------------------------------------------------------
says({
    "Hanne": "汉娜",
    "Roll the barrels up the hill with Hanne.": "帮汉娜把酒桶弄上坡。",
    "Ha! Arms, at last! These barrels are going up the hill. I heave, you wedge. No! You heave, you wedge, and I'll do the laughing!":
        "哈哈，可算来了有力气的！这几桶酒得弄到坡上去。楔子一抽，桶就能推。我推，你们塞。不行不行，你们推，你们塞，我在边上笑！",
    "We'll get them up there.": "包在我们身上。",
    "Use the winch by Hanne": "摇汉娜旁边的绞盘",
    "It hauls the first barrel up the steps on its rope.": "摇起来，绳子就把头一桶酒拽上台阶。",
    "The winch of Hanne's barrels.": "给汉娜拽酒桶的绞盘。",
    "These barrels have gone up.": "这几桶已经上去了。",
    "Hanne: It won't stay! Up you go, get the wedge in!": "汉娜：哎哟，它要往回滚！快上去，把楔子塞上！",
    "Use the wedge up at the top": "到台阶顶上塞楔子",
    "At the top of the steps, under the barrel.": "台阶顶上，酒桶底下。",
    "A wedge. There is nothing for it to hold yet.": "一块楔子，这会儿还用不上。",
    "Hanne: Ha! See that? The other two go up after it, like geese.": "汉娜：哈哈，看见没？后头那两桶，跟鹅似的排着队就上去了！",
    "Use the winch of the next barrels": "摇下一批酒桶的绞盘",
    "Further up the main street, at the foot of the next steps.": "顺大街再往上走，下一段台阶底下。",
    "The winch of three more barrels.": "绞盘，底下还有三桶酒等着上去。",
    "Hanne: Wedge! Wedge! ...Too late. Mind your toes!": "汉娜：楔子！楔子！……晚啦。当心脚！",
    "Hanne: Hahaha! Again, again! There's a pole. Put your shoulder to it this time!": "汉娜：哈哈哈哈！再来再来！那儿有根杠子，这回拿它顶！",
    "Use the pole to heave it up": "用杠子把酒桶顶上去",
    "At the foot of the steps, under the barrel.": "台阶底下，塞在桶下面。",
    "A pole for heaving barrels.": "顶酒桶用的杠子。",
    "And there they stay! Unless somebody pulls a wedge out. Don't you dare! Hahaha!": "稳当着呢！谁也不许手欠去抽楔子啊，哈哈哈！",
    "Hanne: And there they stay! Unless somebody pulls a wedge out. Don't you dare! Hahaha!": "汉娜：行，稳当了！谁也不许手欠去抽楔子啊，哈哈哈！",
})

# --- 磨兵器：托瓦尔德，轻声细语 --------------------------------------------------------------
says({
    "Torvald": "托瓦尔德",
    "Sharpen the old weapons with Torvald.": "帮托瓦尔德磨旧兵器。",
    "Come in. Four old weapons, for the rack in the square. Lay one on the stone, and then just listen. A good edge sings when it's ready. Take it off then. Don't be greedy.":
        "进来吧。这儿有四件旧兵器，磨好了我摆到广场的架子上去。搁到磨石上，别急，听着。磨到火候，刃自己会唱。一唱就拿下来，别贪。",
    "We'll grind them.": "我们来磨。",
    "Whose are they?": "谁的？",
    "Some earlier guests left them. Lovely people.": "以前的客人留下的。人都挺好。",
    "Use the grindstone": "用磨石磨兵器",
    "Lay one of the old blades on. Take it off while it sings. There are four.": "拿一件旧兵器搁到石头上，听它一唱就取下来。一共四件。",
    "Torvald's grindstone.": "托瓦尔德的磨石。",
    "Wait for it to sing...": "等它唱起来……",
    "Now!": "唱了！快拿！",
    "Too soon. Lay it on again.": "拿早了，重磨。",
    "Too late. Lay it on again.": "磨过头了，重磨。",
    "That's an edge. 3 to go.": "磨好一件，还差三件。",
    "That's an edge. 2 to go.": "又好一件，还差两件。",
    "That's an edge. 1 to go.": "又好一件，还差一件。",
    "That's an edge. All four are done.": "四件都磨好了。",
    "They're on the rack in the square, edges out. Mind your sleeves.": "都上架了，在广场上，刃朝外。当心袖子。",
    "Torvald: Look at that. You could shave a cloud. I'll set them out on the rack in the square.":
        "托瓦尔德：看看这刃，蚊子落上去都得成两半。回头摆出去，多精神。",
})

# --- 修钟：布兰，指的路没一条是对的 ------------------------------------------------------------
says({
    "Brann": "布兰",
    "Find the bell a rope, with Brann.": "帮布兰找钟绳。",
    "Did you hear the bell? No! Nobody did! It's lost its rope. I'll have left it at the ship's chandler. Down the hill, on the left. No, the right. You can't miss it!":
        "听见钟响没有？没有吧！钟绳没了，谁敲得响？准是忘在船具铺了。下坡，左手边。不对，右手边。一眼就能看见！",
    "We'll go and look.": "我们去看看。",
    "Use the rope locker": "看看船具铺的绳柜",
    "At the ship's chandler, half way down the main street. Brann says you can't miss it.": "船具铺在大街半道上。布兰说，一眼就能看见。",
    "The chandler's rope locker.": "船具铺的绳柜。",
    "Nothing in it but the note.": "里头只有那张条子。",
    "No rope. A note: \"Lent to the weaver, who left it in the rain barrel. Brann.\"": "没有绳子，有张条子：“借给织布的了，她给忘在雨水桶里了。布兰。”",
    "Use the rain barrel": "看看雨水桶",
    "On the main street, near the top of the hill.": "在大街上，快到坡顶的地方。",
    "A rain barrel.": "接雨水的桶。",
    "Nothing in it but rain.": "里头只有雨水。",
    "No rope. A very wet note: \"Got it back. Wearing it. Brann.\"": "没有绳子，有张湿透了的条子：“拿回来了，身上系着呢。布兰。”",
    "Mend the bell with Brann.": "帮布兰修钟。",
    "Talk to Brann again": "回去找布兰",
    "He is still by the cathedral.": "他还在大教堂门口。",
    "Any luck? Did you look on the right? ...Why is everybody staring at my trousers?": "找着没？右手边看了没有？……你们老盯着我裤子干什么？",
    "Brann. Your belt.": "布兰，你的裤腰带。",
    "...Ah. THAT rope. Turn round. All of you, turn round! ...There. Not a word to Maren.": "……哦，这根啊。转过去，都转过去！……给。可别跟玛伦说。",
    "The Bell Rope": "钟绳",
    "Use the rope to mend the bell": "把钟绳接上",
    "Hold the bell rope, and tie it to the chain at the foot of the bell tower.": "拿着钟绳，接到大教堂钟楼底下的链子上。",
    "A short end of chain. The rope that goes on it is missing.": "半截链子，底下该接的绳子不见了。",
    "Hold the bell rope in your hand to tie it on.": "把钟绳拿在手上，才能接。",
    "The bell is mended.": "钟修好了。",
    "Brann: Stand back. No, forward. There. Now... LISTEN.": "布兰：往后站。不对，往前。好，都别动……听！",
    "All down the street, people stop, look up at the tower and smile.": "满街的人都停了手，抬头望着钟楼，笑了。",
    "One ring for dinner, one when it's over. Never the other way round!": "响一下开席，再响一下散席。可千万别弄反了！",
    "Brann: One ring for dinner, one when it's over. Never the other way round!": "布兰：响一下开席，再响一下散席。可千万别弄反了！",
})

# --- 做菜：西格德，见谁喂谁 ----------------------------------------------------------------
says({
    "Sigurd": "西格德",
    "Cook the side dishes with Sigurd.": "帮西格德做配菜。",
    "Here, taste this! Chicken, stewed turnips, pumpkin cakes: cook them here with me, and carry them up to the long table. What, one bite? Have some more!":
        "来来来，先尝一口！烤鸡、炖萝卜、南瓜饼，在我这儿做好了，端到上头长桌去。怎么就吃一口？多吃点！",
    "We'll cook.": "我们来做。",
    "Is there any fish?": "有鱼吗？",
    "Fish? ...Have some more!": "鱼？……来来来，多吃点！",
    "It smells very good.": "闻着真香。",
    "This dish is done.": "这道做好了。",
    "Use the roasting pot": "把鸡烤上",
    "On the counter, in the bakery.": "鸡在面包房柜台上的陶罐里。",
    "Sigurd: Golden! That one is for the table. ...Oh, go on. Have a leg!": "西格德：金黄金黄的！这只可是要上桌的。……行吧行吧，先撕条腿！",
    "Use the stew pot": "把萝卜炖上",
    "In the bakery, by the window.": "炖锅在面包房里，靠窗。",
    "Sigurd: Turnips! They'll put some flesh on you.": "西格德：萝卜好，萝卜养人！",
    "Use the pumpkin": "做南瓜饼",
    "In the bakery too.": "南瓜也在面包房里。",
    "Sigurd: And cakes! Is that all you're having? You're skin and bone!": "西格德：还有饼！就吃这么点？看你们瘦的，多吃点！",
    "Use the mat on the long table": "把菜摆上长桌",
    "Hold the dish, and carry it to the square.": "拿着菜，端到广场，摆在长桌的餐垫上。",
    "The long table. There is room on it for more.": "长桌，还摆得下几盘菜。",
    "Hold the dish in your hand to set it down.": "把菜拿在手上，才能摆。",
    "It looks very good here.": "摆在这儿真好看。",
    "Roast Chicken": "烤鸡",
    "Turnip Stew": "炖萝卜",
    "Pumpkin Cakes": "南瓜饼",
    "Me? No, no, I'm saving room.": "我？我不吃，我留着肚子呢。",
    "Sigurd: Beautiful! Me? No, no, I'm saving room.": "西格德：齐啦！我？我不吃，我留着肚子呢。",
})

# --- 给灯塔添油：没人，只有一张条子 ------------------------------------------------------------
says({
    "Carry oil up to the lighthouse.": "给灯塔送油。",
    "The label says: \"For the lighthouse. My knees are bad. Thank you.\"": "桶上贴着张条子：“送灯塔的。我膝盖不行了，劳驾。”",
    "Oil for the lighthouse.": "给灯塔的油。",
    "The oil has gone to the lighthouse.": "油已经送去灯塔了。",
    "The Oil Can": "油桶",
    "Use the oil can on the great lamp": "给灯塔的大灯添油",
    "Hold the oil can. The lamp is at the very top of the lighthouse.": "拿着油桶，上到灯塔最顶上。",
    "The great lamp. There is no oil in it.": "灯塔的大灯，里头没油了。",
    "Hold the oil can in your hand to fill it.": "把油桶拿在手上，才能添油。",
    "The lamp is full.": "油添满了。",
    "Use the lens crank": "把灯塔的大灯转起来",
    "Beside the lamp.": "摇把就在大灯旁边。",
    "The crank that turns the lens.": "转大灯用的摇把。",
    "Round and round it goes.": "转起来了。",
    "The light sweeps over the roofs, over the harbour, and out to sea.": "灯光扫过屋顶，扫过港口，一直照到海上去。",
})

# --- 入席：玛伦在长桌边 --------------------------------------------------------------------
says({
    "Sit down to supper.": "入席吃晚饭。",
    "At the long table, whenever you like. Supper ends the day: what isn't done by then stays undone.":
        "她在长桌边，几时想开席都行。一开席，白天就过完了，没干完的活儿也就不干了。",
    "Sit down whenever you're ready! If there's something you'd still like to finish, off you go, I'll keep your places. We have a guest "
    "of honour tonight, you know.":
        "想坐就坐！还想再干点儿的，只管去，位子我给你们留着。今晚可是有贵客的！",
    "We're ready for supper.": "开席吧。",
    "Once supper begins, the errands are over.": "一开席，就不能再干活儿了。",
    "Is everybody ready to sit down to supper?": "人都到齐了吗？这就开席啦？",
    "Let's eat!": "开席！",
    "A guest of honour?": "贵客？",
    "Oh, look at you, blushing! Every year they ask, and every year they blush.": "哎呀，瞧你们乐的！年年都有人这么问，一问就脸红。",
})

# --- 晚宴，片尾，黑屏 ----------------------------------------------------------------------
says({
    "\"Eat, eat!\"": "“吃呀，吃呀！”",
    "Nobody else takes a bite.": "镇上的人，自己一口没动。",
    "\"Guests first. We can wait.\"": "“先紧着客人，我们不急。”",
    "Your chair. \"This is the cat's.\"": "猫占了你的椅子。“这是猫的。”",
    "Your chair, at the foot of the table.": "你的椅子在长桌尽头。",
    "You eat standing up.": "这顿饭，你是站着吃的。",
    "Starring the whole town": "领衔主演：全体镇民",
    "Lighting: our guests": "灯光：各位客人",
    "Drinks: our guests": "酒水：各位客人",
    "Knives: our guests": "刀具：各位客人",
    "Sound: our guests": "音响：各位客人",
    "Catering: our guests": "餐饮：各位客人",
    "Navigation: our guests": "引航：各位客人",
    "The End": "剧终",
    " ": " ",
    "\"...is it done?\"": "“……好了没有？”",
    "\"Don't poke it.\"": "“别戳。”",
})

# --- 醒来：玛伦理着你的衣领 -----------------------------------------------------------------
says({
    "You are tied to the long table.": "你们躺在长桌上，手脚都捆着。",
    "\"The guest of honour?\"": "“贵客？”",
    "\"Oh, no, dear. Not you.\"": "“哎呀，不是你们。”",
    "\"They're just coming ashore.\"": "“贵客这会儿刚上岸。”",
    "Pull the cord, and get off the table.": "拉灯绳，从桌上下来。",
    "It hangs down right over your head.": "灯绳就垂在头顶，拉一把。",
    "The lamp cord is overhead.": "灯绳就垂在头顶。",
    "The ropes burn through.": "灯砸下来，火烧断了你们身上的绳子。",
})

# --- 第一堆火，兵器架 ----------------------------------------------------------------------
says({
    "The weapons are on the rack. The only way out is down the main street, to the harbour.": "兵器在架子上。想走只有一条路：顺大街下坡，去码头。",
    "A Fire": "火堆",
    "Rest": "歇一歇",
    "Heals you, and makes lamps, barrels, bell and dish ready again. Every fight you have not won starts over.":
        "伤全好，灯、酒桶、钟和菜都变回原样。没打完的仗，得从头打。",
    "Don't rest, just save": "不歇，只记个地方",
    "If you fall, you come back to this fire. Nothing else changes.": "以后再倒下，就从这堆火边起来。别的都不变。",
    "Cold ashes. It is not lit.": "一堆冷灰，火还没生起来。",
    "The weapon rack. It's only for show.": "兵器架。摆着好看的。",
    "You have that one already.": "这件你已经拿着了。",
    "Your bag is full. It is lying right here.": "你的背包满了，兵器掉在架子前了。",
    "Give the blades back to Torvald": "把兵器还给托瓦尔德",
    "He is there in the smithy, waiting to see them.": "他就在铁匠铺里，等着看呢。",
    "All four? Give them here, let me see.": "四件都磨好了？拿来，我瞧瞧。",
    "Here they are.": "都在这儿。",
    "One moment.": "稍等。",
    "You have no dull one left. Ask the others.": "你身上没有钝的了，问问别人。",
    "The lamplighter's spear": "挂灯人的长矛",
    "Long reach. If you sharpened it by day, it also lunges.": "够得远。白天要是磨过，还能挺着矛往前冲一段。",
    "The ferryman's great axe": "船夫的大斧",
    "Slow and heavy. If you sharpened it by day, it also knocks them flying.": "又慢又重。白天要是磨过，还能把人劈飞出去。",
    "The cook's cleaver": "帮厨的剁刀",
    "Comes with a pot lid for a shield. If you sharpened it by day, it also cuts a whole row.": "配个锅盖当盾牌。白天要是磨过，还能一刀扫倒一排。",
    "The cook's pot lid": "帮厨的锅盖",
    "The piper's crossbow": "吹笛人的弩",
    "Reaches an upstairs window. If you sharpened it by day, it also shoots three at a time.": "楼上窗户里的也射得着。白天要是磨过箭头，还能一回射三支。",
    "Maren's Guest List": "玛伦的宾客名单",
})

# --- 杀下大街 ------------------------------------------------------------------------------
says({
    "Fight down the main street to the quay.": "沿大街杀到码头。",
    "Go down the main street": "顺大街往下走",
    "From the square, down towards the harbour.": "从广场下坡，往码头方向。",
    "On the main street.": "在大街上。",
    "They're coming up the steps!": "他们顺着台阶冲上来了！",
    "The barrels! Pull the wedges!": "酒桶！抽楔子！",
    "Defeat the first of them": "打倒第一拨",
    "Go on down the street": "接着往下走",
    "Torvald, from below: Gently with those. A chip in the edge would break my heart.": "坡下，托瓦尔德：轻点使。崩了刃，我可要心疼的。",
    "There are three more barrels right behind you.": "你们身后还有三桶酒，楔子还塞着。",
    "Defeat Torvald and the rest": "打倒托瓦尔德那一伙",
    "Hanne, behind you: Hahaha! Wait for me!": "身后，汉娜：哈哈哈哈！等等我呀！",
    "She has to pass under the lamp to reach you. Its cord is right here.": "她追过来，得从灯底下过。灯绳就在你们手边。",
    "Defeat Hanne and the rest": "打倒汉娜那一伙",
    "They are behind you.": "在你们身后。",
    "The fire by the wall is burning. You can rest here.": "墙边那堆火点着了，可以歇一歇。",
    "They have taken the doors off the houses to hide behind.": "他们把门板卸了下来，躲在后头往上顶。",
    "Defeat the ones with the doors": "打倒举门板的",
    "Go to the quay": "去码头",
    "At the bottom of the main street.": "大街走到底就是。",
    "The harbour is empty. The boat lies on the mud, chained up, with no sail.": "港里的水全退了。船搁在泥里，拴着链子，没有帆。",
    "On the board: \"Sail lent to the castle for bunting. Brann has the key.\"": "木牌上写着：“帆借去古堡挂彩，钥匙归布兰。”",
})

# --- 钥匙，船帆 ----------------------------------------------------------------------------
says({
    "Find the key in the cathedral.": "去大教堂找钥匙。",
    "Take the harbour key": "拿船锁的钥匙",
    "At the top of the cathedral's bell tower. A light burns there.": "在大教堂钟楼顶上，亮着灯的地方。",
    "The Harbour Key": "船锁的钥匙",
    "Something gets up from between the pews.": "长椅中间，有人慢慢直起了身子。",
    "Brann, on the stairs below: Up there! Left! No, right! ...It only goes one way, doesn't it.": "楼梯底下，布兰：在上面！往左！不对，往右！……哦，就一条道啊。",
    "The bell rope is right beside you.": "钟绳就在你们手边。",
    "The bell rope.": "钟绳。",
    "The bell rings. Everything in the cathedral stops and looks up.": "钟响了。大教堂里那些人，全都站住了，抬起头听。",
    "Fetch the sail from the top of the castle.": "去古堡顶上取船帆。",
    "Take the sail": "取船帆",
    "On the castle's highest tower. The whole town can see it.": "在古堡最高的塔上，全镇都看得见。",
    "Sigurd, in the gate: You've hardly touched it! Have some more!": "西格德堵着门：怎么才吃这么点？多吃点！",
    "There is a mat before the gate. A dish on it would keep them busy.": "门前有块餐垫。摆一盘烤鸡上去，他们就顾不上你们了。",
    "A mat before the castle gate.": "古堡门前的餐垫。",
    "A roast chicken, on the mat. Everyone at the gate stops to look at it.": "烤鸡一摆上，堵门的全都转过来盯着它，不动了。",
    "Nobody fights with a sail on their shoulders. Cover whoever carries it, or lay it down first.":
        "扛着船帆没法打架。让同伴护着，要不就先放下来再打。",
    "The sail is on your shoulders. Crouch to lay it down.": "船帆扛上肩了。蹲一下就能放下。",
    "You can't hit anybody with both arms full of sail.": "肩上扛着帆，哪还腾得出手打人。",
    "Not with a loaded crossbow about you. Shoot it off first.": "弩还上着弦呢，先把箭射出去，再扛帆。",
    "The sail slid off your shoulders.": "船帆从肩上滑下去了。",
    "The sail.": "船帆。",
    "Bring the sail to the boat": "把船帆扛到船边",
    "The boat goes nowhere without it. Whoever carries the sail, down the slip and across the mud.": "没有帆，船哪儿也去不了。扛帆的人从斜坡下去，穿过泥滩。",
    "The rope that held the sail.": "原先拴着船帆的绳子。",
    "If the sail gets lost, take it back at Maren's guest list, beside any fire.": "帆丢了不要紧，随便哪堆火边，翻翻玛伦的宾客名单就能领回来。",
    "More of them are coming up the street. They have seen the sail.": "大街上又上来一拨，他们看见船帆了。",
    "Take the sail back": "领回船帆",
    "Somebody found it lying about.": "有人捡到了。",
})

# --- 港底，开锁，全镇都来了 --------------------------------------------------------------------
says({
    "Undo the lock on the harbour floor.": "下港底开锁。",
    "Go down to the harbour floor": "下到港底",
    "Down the slip from the quay, with the key and the sail. Once the lock is off, there is no rest until it is over.":
        "带上钥匙和船帆，从码头边的斜坡下去。锁一开就没工夫歇了，先准备好。",
    "Tove, far off, with a lantern: Is somebody down there? Don't move! I'll bring you a light!": "远处，托韦提着灯：呼……底下有人吗？别动！我给你们送灯来！",
    "Use the lock": "开锁",
    "On the chain, by the boat. You have the key. Bring the sail along.": "锁在船边的链子上。钥匙有了，把船帆也扛过来。",
    "The lock needs its key, and the boat needs its sail.": "锁要钥匙，船要帆，少一样都不行。",
    "Is everybody ready to undo the lock?": "要开锁了，大家都准备好了吗？",
    "Undo it.": "开吧。",
    "The lock is off.": "锁开了。",
    "The lock is off. The whole town heard it.": "锁开了。这一声，全镇都听见了。",
    "Get up out of the harbour, onto the quay!": "快上去！回码头！",
    "Two lamps hang over the quay. Pull their cords.": "码头上挂着两盏灯，拉灯绳！",
    "Stand until the last of the townsfolk is down.": "撑到最后一个镇民倒下。",
    "Defeat the townsfolk still standing": "打倒剩下的镇民",
    "They are all coming to the quay.": "他们全往码头来了。",
    "The cord of a street lamp.": "路灯的灯绳。",
    "That barrel is heavier than you are.": "这桶比你还沉。",
})

# --- 贵客 ----------------------------------------------------------------------------------
says({
    "Bring the Guest of Honour down.": "打倒贵客。",
    "The Guest of Honour": "贵客",
    "Something stands up in the harbour. It smells of fish.": "港里有什么东西站起来了。风里全是鱼腥味。",
    "Maren, down on the quay: There. The guest of honour. Always so punctual.": "码头上，玛伦：瞧，贵客。年年都这么准时。",
    "Strike the Guest of Honour": "对贵客动手",
    "It stands in the harbour, and waits until you do.": "它站在港里。你们不动手，它就等着。",
    "Like hitting the sea.": "像打在海水上。",
    "Bring the Guest of Honour down": "打倒贵客",
    "It is quicker than it looks. Everything you set up by day works on it too.": "它跑得比看上去快。你们白天布置的东西，对它照样管用。",
    "The sea water runs off it. There is weed underneath.": "它身上的海水淌尽了，底下是一层海草。",
    "The weed is gone. There is stone underneath.": "海草没了，底下是一层石头。",
    "The stone is gone. Now it is only the Guest.": "石头也没了，只剩它自己。",
    "It thinks dinner is over.": "它以为散席了。",
    "A mat, for a dish.": "摆菜用的餐垫。",
    "The dish is on the mat, under the lamp.": "菜摆好了，就在灯底下。",
    "It bends down to the dish.": "它弯下腰，去吃那盘菜。",
    "It has gone back into the harbour. It is waiting.": "它回港里去了，在那儿等着。",
    "The water comes back.": "水回来了。",
    "Maren, at the quay's edge: Well, that was something.": "码头边上，玛伦：真了不起。",
    "Maren: It doesn't die, though. There's your boat.": "玛伦：可它死不了。船在那儿。",
    "Maren: Or will you stay? There are four good chairs. As you can see, we're short of hands.": "玛伦：要不，留下？椅子都摆好了。你看，镇上正缺人手。",
    "The water round it is moving.": "它身边的水在动。",
    "It is getting its breath back.": "它快缓过来了。",
    "The Guest of Honour gets up.": "贵客站起来了。",
})

# --- 怎么收场 ------------------------------------------------------------------------------
says({
    "End the evening.": "今晚收场。",
    "Decide how the evening ends": "决定今晚怎么收场",
    "Three ways: board the boat, take the chairs on the quay, or do nothing until it gets up.":
        "三条路：上船；坐上码头的椅子；什么也不干，等它起来。",
    "The evening can end on that, or another way. To stop here, take Maren's guest list by this fire.":
        "这个结局看过了。想就这么收场，到火堆边翻玛伦的宾客名单；还想看别的，就换条路走。",
    "The boat leaves when everybody is aboard.": "人齐了才开船。",
    "Everybody is aboard.": "人齐了。",
    "One chair each. Step up onto one, all of you.": "一人一把椅子，站上去就算入座。",
    "Everybody has a chair.": "都入座了。",
    "Call it a night": "就这么收场",
    "Is this where the evening ends?": "今晚就到这儿了？",
    "Is everybody ready to cast off?": "这就开船吗？",
    "Cast off.": "开船。",
    "Is everybody staying?": "大家都留下吗？",
    "We're staying.": "留下。",
    "The evening ends here, on \"Slipping Away\". To play on, put the list down.": "今晚就这么收场：“趁乱逃走”。还想接着玩，合上名单就行。",
    "The evening ends here, on \"Dinner Is Served\". To play on, put the list down.": "今晚就这么收场：“开席了”。还想接着玩，合上名单就行。",
    "The evening ends here, on \"A Chair at the Table\". To play on, put the list down.": "今晚就这么收场：“坐下入伙”。还想接着玩，合上名单就行。",
})

says({  # 趁乱逃走
    "At dawn, another boat.": "天亮了，迎面来了一条船。",
    "Everybody on it is singing.": "一船人都在唱歌。",
    "Last night's dinner was spoiled.": "昨晚那顿没吃成。",
    "They have sent for new guests.": "镇上另请了一桌。",
    "You wave at them to turn back.": "你们拼命挥手，叫他们掉头。",
    "They wave back, delighted.": "他们也挥手，高兴极了。",
    "Slipping Away": "趁乱逃走",
})

says({  # 开席了，又一年
    "Dinner Is Served": "开席了",
    "A year later.": "一年后。",
    "\"Whose was this?\"": "“谁的？”",
    "\"Some earlier guests left them.\"": "“以前的客人留下的。”",
})

says({  # 坐下入伙
    "A year later. A fine day.": "一年后，天气真好。",
    "New guests are landing.": "有新客人上岸了。",
    "Go and say hello.": "过去打个招呼。",
    "\"Hello! Is this Kelderby?\"": "“您好！这儿是窖湾吗？”",
    "Perfect timing, we're short of hands!": "来得正好，正缺人手！",
    "The words are out before you know it.": "话自己就溜出来了。",
    "\"Perfect timing!\"": "“来得正好！”",
    "A Chair at the Table": "坐下入伙",
})

# --- 猫。她的话在 cat.py 和 catscene/lines.py；这里只有任务自己记的账，玩家看不见 ----------------------
says({
    "Cat": "猫",
    "Kelda": "凯尔达",
    "Bother a sleeping cat until she wakes up properly.": "去烦一只睡觉的猫，烦到她彻底醒了为止。",
    "Hear the cat's name, and take down the sheet in her sun before supper.": "听猫报上名字，开席前收掉挡她太阳的床单。",
    "Three things laid on a bench.": "往长凳上放三样东西。",
    "A door, three times.": "一扇门，开三回。",
    "She runs on, up to the castle.": "猫一路往城堡跑去。",
    "The red blanket, spread in the castle's highest yard.": "红毯子，铺到古堡最高的院子里。",
    "A dish that is not it.": "一盘不对的菜。",
    "She goes back to the pond, and waits at every bend.": "她往池塘边走，每到一个拐弯都停下来等人。",
    "She is at the last fire before the party is.": "她先到了最后一堆火边。",
    "The cat comes to dinner.": "猫来赴宴。",
    "Her place at the last fire.": "她在最后一堆火边的位子。",
})


def table():
    """Asked for once the campaign is written: by then `cat.py` has put every line of hers beside the scene's."""
    says(HERS)
    return ZH
