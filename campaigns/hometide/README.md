# Hometide

![Hometide: Kelderby from the water, its castle on the mountain and its lighthouse on the point](media/banner.jpg)

> **Requires delve engine 0.96.0 or newer** — last verified with delvec 1.20.0 on Minecraft Java 1.21.11.

Kelderby keeps Hometide once a year, and this year it's short of hands, so you've come at the right moment. Hang the lamps, haul the wine, put an edge on the old weapons, and when you're done, come up to the long table. The whole town is waiting for you to start. There are a lot of dishes. The main course comes last.

| | |
|---|---|
| **Players** | 1–4 |
| **Playtime** | two to three hours |
| **Mode** | adventure |
| **Languages** | English, 简体中文 (`zh-cn`) |
| **Classes** | one: you're a guest |
| **Licence** | CC BY-SA 4.0 |

## The day

Kelderby is a harbour town with one main street. It climbs in steps from the quay to the cathedral square, and there's a castle on the mountain behind and a lighthouse out on the point. Tonight the whole town sits down to supper at one long table on the square. Before that, there's a good deal to do.

![Maren on the quay with her list, four guests walking up to her](media/quay.jpg)

*You're on the list. So is the work.*

Maren meets you on the quay with her guest list and gives you a lamp to hang. After that the day is yours:

- **Tove** has five street lamps to get up before dark, and only two legs.
- **Hanne** has barrels at the bottom of the hill that belong at the top.
- **Torvald** has four old weapons to sharpen for show.
- **Brann** has a bell, and no rope.
- **Sigurd** has a kitchen, and thinks you should eat something.
- **The lighthouse** is out of oil, and somebody's knees aren't what they were.

Do all of it, or some, or none, in any order. Then go and find Maren, and sit down to supper.

![Guests and townsfolk along both sides of a candlelit table](media/long-table.jpg)

*The long table. There are places left, and nobody starts without you.*

[Gallery](GALLERY.md)

## Good to know

![Two guests climbing the main street, townsfolk coming down](media/main-street.jpg)

*The main street, going up. Coming down is easier. Ask anyone coming down.*

**Talking.** Right-click a townsperson, and pick an answer.

**Lending a hand.** Winches, ropes, wedges, grindstones, mats: right-click the thing itself. If you've been given something to bring, hold it in your hand first.

**Finding your way.** Your compass points to what you're doing, and your book of Notes for Our Guests lists everything you've taken on. If you're lost, remember that the square is up and the quay is down.

**Supper ends the errands.** Once you've sat down, the day's work is over, so finish what you want to finish first.

**Everybody gets a say.** Before supper, and before anything else you can't go back on, the whole party is asked, and nothing happens until everybody has said yes.

**Bring nothing.** You have bread, and some Hometide Cordial for bumps and bruises.

## Play it

![The bay late in the day, lamps lit along the shore](media/evening.jpg)

*The bay, late in the day. The lamps are up. You'll know which ones are yours.*

One command and the town is up. Then, in the Minecraft Java client at the version named above: Multiplayer → Direct Connect → `localhost:25565`.

```sh
docker run -d --name delve -p 25565:25565 -v delve-data:/data \
  -e EULA=TRUE ghcr.io/stellarfeline/delve-hometide:<version>
```

This is a pre-release, put out for testing before the release proper. Put the version you want in place of `<version>`: the [releases page](https://github.com/stellarfeline/delvewright-campaigns/releases) names every one, each with a command ready to copy. When you join, your client offers a resource pack; accept it, because it holds the townsfolk's faces and the Chinese text. To start over, run `docker rm -f delve && docker volume rm delve-data`, then the same command again.

---

*The other files in this folder are for people who make maps. Play first.*
