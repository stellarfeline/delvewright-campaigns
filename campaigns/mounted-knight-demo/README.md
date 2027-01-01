# The Mounted Knight

One knight on one field, to try how his blows feel. Every number of the fight is in `design/knight_numbers.py`.

    python3 design/make.py                                  # the numbers become the documents, `content/` and `beyond/`
    delvec build . -o <out> --look --prefabs <dir>          # the field, unproven
    python3 design/lay_over.py <out>                        # the fight, laid over the built datapack

The third step is needed because the engine refuses what the fight is made of, in a look build too: a wound or a throw dealt to a player by content, a change of
a player's attributes, items or view, and a shield with a set delay. `beyond/` holds those files; no check of the engine has read them, `<out>/laid-over.json`
lists them, and a build made so is a look and never a release. Without the third step the field is empty.

The image is built with `DELVE_LOOK=1`, as any look is.

A tool that runs `delvec build` itself takes `design/delvec-with-the-fight.sh` in its place, which does the second and the third step:

    KNIGHT_DELVEC=<delvec> playtest-server.sh up <this directory> --prefabs <dir> --delvec design/delvec-with-the-fight.sh --stage-anyway "<reason>"

