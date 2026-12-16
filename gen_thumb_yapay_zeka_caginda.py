#!/usr/bin/env python3
"""Thumbnail for yapay-zeka-caginda-ogrenciler-ne-ogrenmeli — AI era learning."""
from PIL import Image, ImageDraw
import math

W, H = 800, 450
OUT = '/Users/okancimen/Documents/GitHub/new/Edualist/httpdocs/assets/blog'
SLUG = 'yapay-zeka-caginda-ogrenciler-ne-ogrenmeli'


def gradient_bg(draw, top_col, bot_col):
    for y in range(H):
        t = y / H
        r = int(top_col[0] + (bot_col[0] - top_col[0]) * t)
        g = int(top_col[1] + (bot_col[1] - top_col[1]) * t)
        b = int(top_col[2] + (bot_col[2] - top_col[2]) * t)
        draw.line([(0, y), (W, y)], fill=(r, g, b))


def make_thumb():
    img = Image.new('RGB', (W, H))
    d = ImageDraw.Draw(img)

    # Background: deep dark navy → deep blue (tech/digital feel)
    gradient_bg(d, (6, 12, 42), (12, 28, 80))

    sky_h = int(H * 0.72)

    # Ground and horizon
    d.rectangle([0, sky_h, W, H], fill=(18, 14, 10))
    d.rectangle([0, sky_h, W, sky_h + 10], fill=(30, 24, 15))

    # Dubai skyline silhouette (very dark, recedes into bg)
    bld = (10, 18, 50)

    # Burj Khalifa — slim tapered spire
    bk_cx = int(W * 0.68)
    bk_base = sky_h
    bk_top = int(H * 0.06)
    d.polygon([
        (bk_cx - 22, bk_base),
        (bk_cx - 14, int(H * 0.44)),
        (bk_cx - 7,  int(H * 0.24)),
        (bk_cx - 3,  int(H * 0.12)),
        (bk_cx,      bk_top),
        (bk_cx + 3,  int(H * 0.12)),
        (bk_cx + 7,  int(H * 0.24)),
        (bk_cx + 14, int(H * 0.44)),
        (bk_cx + 22, bk_base),
    ], fill=bld)
    d.rectangle([bk_cx - 34, int(H * 0.56), bk_cx + 34, bk_base], fill=bld)
    d.rectangle([bk_cx - 26, int(H * 0.46), bk_cx + 26, int(H * 0.57)], fill=bld)

    # Background towers
    towers = [
        (int(W * 0.48), int(H * 0.42), 32, bk_base),
        (int(W * 0.56), int(H * 0.48), 28, bk_base),
        (int(W * 0.78), int(H * 0.40), 36, bk_base),
        (int(W * 0.84), int(H * 0.46), 30, bk_base),
        (int(W * 0.90), int(H * 0.42), 42, bk_base),
        (int(W * 0.07), int(H * 0.50), 36, bk_base),
        (int(W * 0.13), int(H * 0.44), 30, bk_base),
        (int(W * 0.20), int(H * 0.48), 26, bk_base),
    ]
    for (tx, ty, tw, tb) in towers:
        d.rectangle([tx, ty, tx + tw, tb], fill=bld)
        d.rectangle([tx - 2, ty - 4, tx + tw + 2, ty], fill=bld)

    # Neural network: nodes and connections
    nodes = [
        (int(W * 0.18), int(H * 0.22)),   # 0
        (int(W * 0.30), int(H * 0.12)),   # 1
        (int(W * 0.42), int(H * 0.28)),   # 2
        (int(W * 0.50), int(H * 0.08)),   # 3
        (int(W * 0.58), int(H * 0.20)),   # 4
        (int(W * 0.70), int(H * 0.26)),   # 5
        (int(W * 0.82), int(H * 0.14)),   # 6
        (int(W * 0.25), int(H * 0.38)),   # 7
        (int(W * 0.38), int(H * 0.46)),   # 8
        (int(W * 0.62), int(H * 0.40)),   # 9
        (int(W * 0.75), int(H * 0.50)),   # 10
        (int(W * 0.10), int(H * 0.34)),   # 11
        (int(W * 0.88), int(H * 0.34)),   # 12
    ]

    connections = [
        (0, 1), (1, 2), (1, 3), (2, 3), (3, 4), (4, 5),
        (5, 6), (5, 9), (6, 12), (2, 8), (7, 8), (8, 9),
        (9, 10), (0, 7), (0, 11), (7, 11), (10, 12), (3, 5),
    ]
    for (a, b) in connections:
        d.line([nodes[a], nodes[b]], fill=(0, 70, 150), width=1)

    # Draw nodes with glow
    for (nx, ny) in nodes:
        d.ellipse([nx - 11, ny - 11, nx + 11, ny + 11], fill=(0, 45, 110))
        d.ellipse([nx - 7,  ny - 7,  nx + 7,  ny + 7],  fill=(0, 100, 200))
        d.ellipse([nx - 3,  ny - 3,  nx + 3,  ny + 3],  fill=(100, 210, 255))

    # Central "AI core" node — larger, left-of-centre, prominent
    cx, cy = int(W * 0.32), int(H * 0.28)
    # Pulsing halo rings
    for r, col in [(42, (0, 40, 95)), (32, (0, 65, 145)), (22, (0, 100, 200))]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
    # Core glow
    d.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], fill=(0, 180, 255))
    d.ellipse([cx - 6,  cy - 6,  cx + 6,  cy + 6],  fill=(200, 240, 255))

    # Connect AI core to nearby nodes
    for i in [1, 2, 7]:
        d.line([(cx, cy), nodes[i]], fill=(0, 110, 215), width=2)

    # Circuit traces along horizon (decorative)
    circ_y = sky_h - 18
    for x in range(0, W, 65):
        d.line([(x, circ_y), (x + 42, circ_y)], fill=(0, 65, 140), width=1)
        d.ellipse([x + 40, circ_y - 2, x + 46, circ_y + 2], fill=(0, 100, 190))
        d.line([(x + 21, circ_y), (x + 21, circ_y - 14)], fill=(0, 65, 140), width=1)

    # UAE flag (bottom-right)
    fw, fh = 82, 55
    fx = W - fw - 18
    fy = H - fh - 18
    d.rectangle([fx - 2, fy - 2, fx + fw + 2, fy + fh + 2], fill=(255, 255, 255))
    sh = fh // 3
    d.rectangle([fx, fy,          fx + fw, fy + sh      ], fill=(0, 115, 60))
    d.rectangle([fx, fy + sh,     fx + fw, fy + 2 * sh  ], fill=(255, 255, 255))
    d.rectangle([fx, fy + 2 * sh, fx + fw, fy + fh      ], fill=(25, 25, 25))
    d.rectangle([fx, fy, fx + fw // 4, fy + fh], fill=(195, 30, 50))

    return img


img = make_thumb()
img.save(f'{OUT}/thumb-{SLUG}.webp', 'WEBP', quality=90)
print(f"Saved thumb-{SLUG}.webp")

img.resize((640, 360), Image.LANCZOS).save(f'{OUT}/thumb-{SLUG}-640.webp', 'WEBP', quality=88)
print(f"Saved thumb-{SLUG}-640.webp")

print("Done!")
