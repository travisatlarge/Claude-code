#!/usr/bin/env python3
"""Turn a topic photo into an MTM portal hero background: 1920 x 1161, blue gradient treatment.

Usage: python3 compose_header.py PHOTO OUTPUT.jpg [--strength 0.0-1.0]

Reads one local image file and writes one JPG. Never overwrites: an existing name gets -r2, -r3.
Makes no network call, uploads nothing, sends nothing, schedules nothing.
Needs: pip install pillow
"""
import argparse, os, sys
try:
    from PIL import Image, ImageEnhance, ImageFilter
except ImportError:
    sys.exit("MISSING: pillow. Install it with: pip install pillow")

W, H = 1920, 1161
NAVY = (11, 33, 63)      # #0B213F
BLUE = (31, 159, 230)    # #1F9FE6

def free_name(path):
    if not os.path.exists(path):
        return path
    stem, ext = os.path.splitext(path)
    n = 2
    while os.path.exists(f"{stem}-r{n}{ext}"):
        n += 1
    return f"{stem}-r{n}{ext}"

def cover(img):
    r = max(W / img.width, H / img.height)
    img = img.resize((round(img.width * r), round(img.height * r)), Image.LANCZOS)
    x, y = (img.width - W) // 2, (img.height - H) // 2
    return img.crop((x, y, x + W, y + H))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("photo")
    ap.add_argument("output")
    ap.add_argument("--strength", type=float, default=0.78, help="gradient opacity on the left edge")
    a = ap.parse_args()
    if not os.path.exists(a.photo):
        sys.exit(f"MISSING: photo not found: {a.photo}")
    raw = Image.open(a.photo).convert("RGB")
    if raw.width < 1600:
        print(f"CHECK: source photo is {raw.width}x{raw.height}; use one at least 1600 wide or the header will look soft")
    src = cover(raw)
    # Cool, calm base: lower saturation, slight blur so title text stays readable.
    base = ImageEnhance.Color(src).enhance(0.55).filter(ImageFilter.GaussianBlur(2))
    tint = Image.new("RGB", (W, H), BLUE)
    base = Image.blend(base, tint, 0.28)
    # Horizontal gradient: navy on the left (text side) fading toward blue on the right.
    grad = Image.new("RGB", (W, H))
    mask = Image.new("L", (W, H))
    gp, mp = grad.load(), mask.load()
    s = max(0.0, min(1.0, a.strength))
    for x in range(W):
        t = x / (W - 1)
        col = tuple(round(NAVY[i] + (BLUE[i] - NAVY[i]) * t) for i in range(3))
        alpha = round(255 * (s - (s - 0.35) * t))
        for y in range(H):
            gp[x, y] = col
            mp[x, y] = alpha
    out = Image.composite(grad, base, mask)
    # Soft darkening at top and bottom so the theme header and course cards sit cleanly.
    shade = Image.new("L", (W, H))
    sp = shade.load()
    for y in range(H):
        d = abs(y - H / 2) / (H / 2)
        v = round(90 * max(0.0, d - 0.55) / 0.45)
        for x in range(W):
            sp[x, y] = v
    out = Image.composite(Image.new("RGB", (W, H), NAVY), out, shade)
    dest = free_name(a.output)
    out.save(dest, "JPEG", quality=88, optimize=True)
    print(f"WROTE {dest} ({W}x{H})")

if __name__ == "__main__":
    main()
