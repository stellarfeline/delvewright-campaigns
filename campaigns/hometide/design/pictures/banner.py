"""banner.py <graded town-from-the-sea.png> <media folder>: the two page banners, a strip of the picture with the title laid on it.

Needs Pillow."""
import os
import sys

from PIL import Image

# title, banner, the title's width and centre on the 1920x640 strip
BANNERS = (
    ("title.png", "banner.jpg", 980, 1130, 185),
    ("title.zh-cn.png", "banner.zh-cn.jpg", 760, 1170, 190),
)

if __name__ == "__main__":
    src, media = Image.open(sys.argv[1]).convert("RGB"), sys.argv[2]
    top = src.width * 14 // 960
    strip = src.crop((0, top, src.width, top + src.width // 3)).resize((1920, 640), Image.LANCZOS)
    for title, out, width, x, y in BANNERS:
        t = Image.open(os.path.join(media, title)).convert("RGBA")
        t = t.resize((width, t.height * width // t.width), Image.LANCZOS)
        b = strip.copy()
        b.paste(t, (x - width // 2, y - t.height // 2), t)
        b.save(os.path.join(media, out), quality=90, optimize=True, progressive=True)
