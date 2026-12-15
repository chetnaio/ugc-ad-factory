#!/usr/bin/env python3
"""Phone check for thumbnails: your options next to niche outliers at feed sizes, plus greyscale.

  python3 thumb_check.py ours_a.jpg ours_b.jpg --vs outliers/*.jpg -o thumb-sheet.png

Rows: full size, phone suggested-column size, smallest feed size, greyscale. If the words or the
focal point vanish in the small rows, the thumbnail doesn't work yet. Needs Pillow.
"""
import argparse
from PIL import Image, ImageDraw, ImageOps, ImageStat

SIZES = [(320, 180), (168, 94), (120, 68)]

def fit(im, w, h): return ImageOps.fit(im.convert("RGB"), (w, h), Image.LANCZOS)

def main():
    a = argparse.ArgumentParser()
    a.add_argument("ours", nargs="+"); a.add_argument("--vs", nargs="*", default=[]); a.add_argument("-o", default="thumb-sheet.png")
    x = a.parse_args()
    files = [(f, True) for f in x.ours] + [(f, False) for f in x.vs[:8]]
    pad, colw = 16, SIZES[0][0]
    rowh = [s[1] for s in SIZES] + [SIZES[0][1]]
    W = pad + len(files) * (colw + pad); H = pad + sum(h + pad + 18 for h in rowh) + 24
    sheet = Image.new("RGB", (W, H), (245, 245, 245)); d = ImageDraw.Draw(sheet)
    for i, (f, ours) in enumerate(files):
        im = Image.open(f); x0 = pad + i * (colw + pad); y = pad
        d.text((x0, y), ("OURS " if ours else "vs ") + f.split("/")[-1][:28], fill=(200, 30, 30) if ours else (90, 90, 90)); y += 18
        for w, h in SIZES:
            sheet.paste(fit(im, w, h), (x0, y)); y += h + pad + 18
        g = ImageOps.grayscale(fit(im, *SIZES[0])); sheet.paste(g.convert("RGB"), (x0, y))
        spread = ImageStat.Stat(g).stddev[0]
        d.text((x0, y + SIZES[0][1] + 4), f"contrast {spread:.0f}" + ("  LOW" if spread < 45 else ""), fill=(0, 0, 0))
        w0, h0 = im.size
        if ours and (w0, h0) != (1280, 720) and (w0, h0) != (1080, 1920):
            print(f"{f}: {w0}x{h0}. YouTube wants 1280x720; Reels/Shorts covers 1080x1920")
    sheet.save(x.o); print("wrote", x.o, "· contrast = greyscale spread, under ~45 tends to go muddy small")

if __name__ == "__main__": main()
