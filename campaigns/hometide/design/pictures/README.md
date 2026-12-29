# The pictures of Hometide

The cameras are in `../cameras.json`: nineteen of them, each with its world, hour, figures and poses. `night-01` to `night-08` give things away and belong only in the folded half of the gallery.

1. Build the campaign: `delvec build`.
2. Look first: `delvec cameras <build> --campaign <campaign> --prefabs <prefabs> -o <frames>` draws every picture small and quick, and refuses a figure that stands on air or in a wall. On a newer town this is the whole check that a camera still holds.
3. Draw the picture: the same command with `--hq --only <name>`.
4. Only for `night-01` to `night-08`, `forge`, `square` and `long-table`: take the grain out with `OIDN=<path to oidnDenoise> python denoise.py <frame> <guide> <out.png>`. The guide is the quick frame of the same camera at the same size. A quick frame is half the size its camera states, so draw it from a copy of the campaign whose `cameras.json` has `width` and `height` doubled, with step 2's command. The pictures here were made with Open Image Denoise 2.5.1.
5. Grade it: `python grade.py <frame> <out.png or out.jpg> <name>`. The values are in `grades.json`, one row per camera. The grade covers the whole frame and paints nothing.

`stage_skins.py <folder>` draws the four guests' skins in `../stage-skins/`. They are original and copy nobody's skin. The scripts need Pillow, and `grade.py` and `denoise.py` need numpy.

The banners are a 3:1 strip of the graded `town-from-the-sea` with the title from `../title/title.py` laid on it: `python banner.py <graded frame> <media folder>`.

## Tools

- **Lumenwright 0.5.0**, GPL-3.0-or-later: the renderer inside `delvec`, which draws every frame. <https://github.com/stellarfeline/lumenwright>
- **Open Image Denoise 2.5.1**, Apache-2.0, by Intel Corporation and its contributors: takes the grain out of the frames named in step 4. It is run beside the campaign and no file of it is here. <https://github.com/RenderKit/oidn>
