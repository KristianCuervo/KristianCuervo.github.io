"""Add a scanned print to the Small doors carousel images.

Usage: python3 tools/add_print.py path/to/Streetname_Number.jpg
Writes img/shop/small/<slug>-400.jpg and -800.jpg (EXIF stripped) and prints
the line to paste into the `prints` list in small-doors.html.
"""
import sys, re, unicodedata, pathlib
from PIL import Image, ImageOps
src = pathlib.Path(sys.argv[1])
name = src.stem.replace('_', ' ')
slug = re.sub(r'[^a-z0-9]+', '-', unicodedata.normalize('NFKD', name).encode('ascii', 'ignore').decode().lower()).strip('-')
out = pathlib.Path(__file__).resolve().parent.parent / 'img' / 'shop' / 'small'
out.mkdir(parents=True, exist_ok=True)
im = ImageOps.exif_transpose(Image.open(src)).convert('RGB')
for w in (400, 800):
    im.resize((w, round(w * im.height / im.width)), Image.LANCZOS).save(out / f'{slug}-{w}.jpg', quality=85, optimize=True, progressive=True)
print(f' {{f:"{slug}",name:"{name}"}},')
