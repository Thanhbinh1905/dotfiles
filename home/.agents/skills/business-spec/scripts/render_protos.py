"""Render <content dir>/protos/<name>.html to img/p_<name>.png, cropped to content.

Usage: uv run --with pillow python render_protos.py <content.py> [name ...]
Page width comes from the <body style="width:NNNpx"> of each file (default 1200).
"""
import glob, os, re, subprocess, sys
from PIL import Image, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
work = os.path.dirname(os.path.abspath(sys.argv[1]))
os.makedirs(f"{work}/img", exist_ok=True)
names = sys.argv[2:] or [os.path.basename(f)[:-5] for f in sorted(glob.glob(f"{work}/protos/*.html"))]
for name in names:
    src, out = f"{work}/protos/{name}.html", f"{work}/img/p_{name}.png"
    m = re.search(r"<body[^>]*width:\s*(\d+)px", open(src).read())
    w = int(m.group(1)) + 40 if m else 1240
    subprocess.run([f"{HERE}/render.sh", src, out, str(w), "4000"], check=True)
    im = Image.open(out).convert("RGB")
    bg = Image.new("RGB", im.size, im.getpixel((im.width - 1, im.height - 1)))
    box = ImageChops.difference(im, bg).getbbox()
    if box:
        pad = 16
        im = im.crop((max(0, box[0] - pad), max(0, box[1] - pad), min(im.width, box[2] + pad), min(im.height, box[3] + pad)))
    im.save(out)
    print(f"img/p_{name}.png", im.size)
