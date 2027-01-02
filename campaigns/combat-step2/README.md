# The Weighty Fighter

The mounted knight, whole, fought by a fighter whose blows, rolls and blocks cost stamina and cannot be taken back. It is the second step of the fighting system and is not a
release.

    python3 design/make.py                                  # the numbers become the documents, `content/`, `beyond/` and `pack/`
    delvec build . -o <out> --look --prefabs <dir>          # the field, the camp and the gear, unproven
    python3 design/lay_over.py <out>                        # the fight, laid over the built datapack and the built resource pack

- Your numbers are in `design/combat_numbers.py`, the knight's in `design/knight_numbers.py`.
- The knight is `../mounted-knight-demo/design`, the blows, the roll and the sword's pictures are `../combat-step1/design`; both are used from where they lie. What is here:
  `bridge.py`, where the two meet (what his blows ask of you, what yours do to him), and `level.py`, the camp, the hands and the frame round both.
- One rule staggers and throws a player, the knight's own. The blow says how long, the armour's poise says whether, and the fighter's move is dropped for as long as it lasts.
- The engine refuses wounds, throws and changes of a player's attributes dealt by content, so no check has read the fight. Without the third step the field is empty.
- `measure/bot.mjs` fights him with a player's inputs: it hugs, it only swings, or it reads him with a 250 ms reaction, rolling or behind the shield. `measure/drill.mjs` puts one
  attack at a time against one answer. `measure/signs.py > measure/signs.json` first: it tells both what the knight's numbers are.
- A tool that runs `delvec build` itself takes `design/delvec-with-the-fight.sh` in its place, which does the second and the third step:

      COMBAT_DELVEC=<delvec> playtest-server.sh up <this directory> --prefabs <dir with a file in it> --delvec design/delvec-with-the-fight.sh --stage-anyway "<reason>"
