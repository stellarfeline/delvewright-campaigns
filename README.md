# Delvewright Campaigns

**Delves** are self-contained Minecraft adventure maps: story-driven RPG
dungeons with quests and NPCs, the gear already in your hands. The short ones
take twenty minutes and the longest up to three hours, and most are co-op for
up to four players. No mining, no
grinding, no building a base — you arrive equipped and you leave when the story
is done.

This repository holds the campaigns themselves. Each finished one is published
as a [**Release**](https://github.com/stellarfeline/delvewright-campaigns/releases),
which is a single server image: one command and your friends have somewhere to
join.

Want to write one instead of play one? See [CONTRIBUTING.md](CONTRIBUTING.md).

[![Hometide: Kelderby from the water, its castle on the mountain and its lighthouse on the point](https://github.com/stellarfeline/delvewright-campaigns/raw/release/hometide/v1.0.0/campaigns/hometide/media/banner.jpg)](https://github.com/stellarfeline/delvewright-campaigns/blob/release/hometide/v1.0.0/campaigns/hometide/README.md)

**[Hometide](https://github.com/stellarfeline/delvewright-campaigns/blob/release/hometide/v1.0.0/campaigns/hometide/README.md)** is the flagship: two to three hours for one to four guests in a harbour town on the day of its festival. The town is short of hands. Hang the lamps, haul the wine, and when you're done, come up to the long table. The main course comes last. **[See the town](https://github.com/stellarfeline/delvewright-campaigns/blob/release/hometide/v1.0.0/campaigns/hometide/GALLERY.md)**; what would spoil it is folded away at the end.

The other campaigns:

- **[Vesperhold](campaigns/vesperhold/README.md)** — a souls-like castle for one to four hired blades, about an hour, from a fire at the foot of the causeway to the throne.
- **[The Hush Garden](campaigns/the-hush-garden/README.md)** — a hedge maze after closing time for one or two players, about 25 minutes: one runs the lanes, one calls the way from the watchtower.
- **[The Treehouse Camp](campaigns/the-treehouse-camp/README.md)** — a gentle climb through a forest clan's treehouses for one to four guests, about 20 minutes, no combat.
- **[Doune Castle: A Guided Tour](campaigns/doune-castle-tour/README.md)** — a real fourteenth-century Scottish castle with a guide who knows it, for one to four visitors, about 35 minutes, no combat.
- **[Nobody's Isle](campaigns/nobodys-cave-island/README.md)** — an island and a cave after Book 9 of the *Odyssey*, for one player, about 20 minutes.

**[Walk through some of them in pictures](https://github.com/stellarfeline/delvewright/blob/main/docs/media/README.md)**.

## Reference levels

Beside the campaigns sit a few reference levels: short levels, ten minutes or so, each showing how to build one kind of map. They are hosted and played like any delve.

- **[The Beached Thing](references/the-beached-thing/README.md)** — an organic structure the party enters.
- **[The Thing Beyond the Fog](references/the-thing-beyond-the-fog/README.md)** — a giant statue.

---

## Play

You need **Minecraft: Java Edition 1.21.11** and someone hosting the delve (the
[Host](#host) section below — it takes one command).

Install a launcher if you do not have one:

| | Official launcher | Prism Launcher (open source) |
| --- | --- | --- |
| Windows | [Download](https://launcher.mojang.com/download/MinecraftInstaller.msi) | [Download](https://prismlauncher.org/download/windows/) |
| macOS | [Download](https://launcher.mojang.com/download/Minecraft.dmg) | [Download](https://prismlauncher.org/download/macos/) |
| Linux | [Download](https://launcher.mojang.com/download/Minecraft.tar.gz) | [Download](https://prismlauncher.org/download/linux/) |

The official links are the ones listed on
[minecraft.net/download](https://www.minecraft.net/en-us/download). A Minecraft
account is required — released delves run in online mode.

Then:

1. Start Minecraft 1.21.11.
2. **Multiplayer → Add Server**, address `your-host-address:25565`.
3. Join. Accept the resource pack when the game asks — it carries the
   characters' faces and the artwork you will see in the delve. Nothing to
   install by hand.
4. Pick a class at the start. Your gear comes with it.

Everyone joining plays the same story together; there is nothing to install per
player beyond the launcher.

## Host

You need [Docker](https://docs.docker.com/get-started/get-docker/) on a machine
you own — a desktop, a home server, a Raspberry Pi. Images are built for both
Intel/AMD and ARM, so a Pi works.

Pick a campaign and a version from the
[Releases page](https://github.com/stellarfeline/delvewright-campaigns/releases)
(one marked **Pre-release** is a test build ahead of a release), then:

```sh
docker run -d --name delve -p 25565:25565 -v delve-data:/data \
  -e EULA=TRUE \
  ghcr.io/stellarfeline/delve-<campaign>:v<version>
```

- A reference level's image is `ghcr.io/stellarfeline/delve-reference-<level>`,
  and its release is titled *Reference level: …*; everything else is the same.
- `-e EULA=TRUE` is you accepting [Mojang's EULA](https://aka.ms/MinecraftEULA).
  The delve ships no Minecraft server software; the container downloads the
  official server on first start, which is why the acceptance has to be yours.
- First start takes a couple of minutes while the world is built. After that,
  join at `localhost:25565` from the same machine.
- **Playing with friends elsewhere?** Forward TCP port `25565` from your router
  to the hosting machine and give them your public address. Everything else —
  including the resource pack — the delve serves by itself.
- Stop and start it again with `docker stop delve` / `docker start delve`. Your
  party's progress lives in the `delve-data` volume.

## Reset for a fresh party

A delve is replayable: wipe the world and it is new again.

```sh
docker rm -f delve && docker volume rm delve-data
```

Then run the same `docker run` line as before. Nothing else needs cleaning up —
the story, the gear and the map are rebuilt identically every time.

## What you may do

Short version: **play it, host it, record it, remix it — keep it free for the
next person.**

| What | Licence |
| --- | --- |
| The campaigns and reference levels in this repository, and the delves released from them | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) — see [`LICENSE`](LICENSE) |
| The building-block pieces in `prefabs/` | Mostly original to this project (GPL-3.0-or-later); a few by other creators under Apache-2.0, MIT or LGPL-3.0-only. Every piece names its source and licence in [`prefabs/LICENSE-ASSETS.md`](prefabs/LICENSE-ASSETS.md) |
| The software that builds delves | [GPL-3.0-or-later](https://www.gnu.org/licenses/gpl-3.0.html), in a separate repository |

So you may share a delve, stream or record it, change it, and build your own
campaign on top of one — as long as you credit the original and release your
version under the same CC BY-SA 4.0 terms.

**Minecraft is not part of this.** No Minecraft code, assets or server software
is included or redistributed here; a delve is a data pack plus artwork that runs
on the official server you download yourself. Delvewright is not affiliated with
Mojang or Microsoft, and hosting a Minecraft server is governed by
[Mojang's EULA](https://aka.ms/MinecraftEULA) and
[usage guidelines](https://www.minecraft.net/en-us/usage-guidelines).
