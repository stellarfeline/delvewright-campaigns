# The pictures of Hometide

The cameras are in `../cameras.json`: nineteen of them, each with its world, hour, figures and poses. `night-01` to `night-08` give things away and belong only in the folded half of the gallery.

1. Build the campaign: `delvec build`.
2. Look first: `delvec cameras <build> --campaign <campaign> --prefabs <prefabs> -o <frames>` draws every picture small and quick, and refuses a figure that stands on air or in a wall. On a newer town this is the whole check that a camera still holds.
3. Draw the picture: the same command with `--hq --only <name>`.
4. Grade it: `python grade.py <frame> <out.png or out.jpg> <name>`. The values are in `grades.json`, one row per camera. The grade covers the whole frame and paints nothing.

`stage_skins.py <folder>` draws the four guests' skins in `../stage-skins/`. They are original and copy nobody's skin. Both scripts need Pillow, and `grade.py` needs numpy.
