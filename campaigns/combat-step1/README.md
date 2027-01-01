# One Blow, One Roll

A level to feel one thing: a blow and a roll that the server times. A post swings a beam, a straw man takes blows, and the blocks beside the way change how the blow and the
roll work, at once. It is the first step of the fighting system and is not a release.

    python3 design/make.py                                  # the numbers become the documents, `content/`, `beyond/` and `pack/`
    delvec build . -o <out> --look --prefabs <dir>          # the empty field, unproven
    python3 design/lay_over.py <out>                        # the trial, laid over the built datapack and the built resource pack
    python3 play/delay.py --to 127.0.0.1:25565 25566:50 25567:100    # doors with real delay: port 25566 a round trip of 100 ms, 25567 of 200 ms

- Every number is in `design/combat_numbers.py`. The moves are data in `design/moves.py`; `design/fight.py` turns them into functions; `design/look.py` holds the sword's
  pictures in the hand and the drawn arc; `design/field.py` the post, the straw man, the camp.
- The third step is needed because the engine refuses what the trial is made of, in a look build too: wounds and throws dealt to a player by content, a change of a player's
  attributes, items or view, and item models of the campaign's own. No check has read those files; `<out>/laid-over.json` lists them. Without the step the field is empty.
- `measure/` is how it was measured: `wire.py` writes down what passes at the client's end of a door, `client.sh` runs the real client unseen, `drive.py` holds its keys.
- Two ways to roll are on together at first: sneak with a direction, and a direction tapped twice. `25567:100:30` in place of `25567:100` makes that door unsteady by up to
  30 ms as well. `measure/taps.py` counts what is asked for and what rolls.
- What is on is each player's own; the lit blocks at the camp show whoever pressed last, and the line over the hotbar shows your own.
- A tool that runs `delvec build` itself takes `design/delvec-with-the-fight.sh` in its place, which does the second and the third step:

      COMBAT_DELVEC=<delvec> playtest-server.sh up <this directory> --prefabs <dir with a file in it> --delvec design/delvec-with-the-fight.sh --stage-anyway "<reason>"
