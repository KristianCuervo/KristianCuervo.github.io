"""Add a scanned print to the Small doors carousel images.

Usage: python3 tools/add_print.py path/to/Streetname_Number.jpg [...]
Crops each scan to exactly the A6 ratio (105:148), trimming the white border
evenly so the print stays centred, then writes img/shop/small/<slug>-400.jpg
and -800.jpg (EXIF stripped) and prints the line(s) to paste into the
`prints` list in small-doors.html.
"""
import sys, re, unicodedata, pathlib
from PIL import Image, ImageOps

A6 = 105 / 148

def content_box(im, thresh=225):
    g = im.convert('L').point(lambda v: 255 if v < thresh else 0)
    return g.getbbox() or (0, 0, im.width, im.height)

def crop_a6(im):
    W, H = im.size
    x0, y0, x1, y1 = content_box(im)
    if W / H < A6:  # too tall: trim top/bottom
        nh = round(W / A6); d = H - nh
        t, b = y0, H - y1
        rt = min(max(round((t - b + d) / 2), 0), d)
        return im.crop((0, rt, W, rt + nh))
    nw = round(H * A6); d = W - nw  # too wide: trim left/right
    l, r = x0, W - x1
    rl = min(max(round((l - r + d) / 2), 0), d)
    return im.crop((rl, 0, rl + nw, H))

out = pathlib.Path(__file__).resolve().parent.parent / 'img' / 'shop' / 'small'
out.mkdir(parents=True, exist_ok=True)
for arg in sys.argv[1:]:
    src = pathlib.Path(arg)
    name = src.stem.replace('_', ' ')
    slug = re.sub(r'[^a-z0-9]+', '-', unicodedata.normalize('NFKD', name).encode('ascii', 'ignore').decode().lower()).strip('-')
    im = crop_a6(ImageOps.exif_transpose(Image.open(src)).convert('RGB'))
    for w in (400, 800):
        im.resize((w, round(w / A6)), Image.LANCZOS).save(out / f'{slug}-{w}.jpg', quality=85, optimize=True, progressive=True)
    print(f' {{f:"{slug}",name:"{name}"}},')
