# Draws the I new app icons (rings) into the current folder.
import math
from PIL import Image, ImageDraw

def icon(size, k, path):
    S = size * 4
    im = Image.new('RGB', (S, S), (0, 0, 0))
    d = ImageDraw.Draw(im)
    c = S / 2
    w = int(S * 0.085 * k)
    for col, r, frac in [((255, 159, 10), 0.36, 0.78), ((10, 132, 255), 0.255, 0.62), ((48, 209, 88), 0.15, 0.88)]:
        R = r * S * k
        box = [c - R, c - R, c + R, c + R]
        d.arc(box, 0, 360, fill=tuple(int(v * 0.28) for v in col), width=w)
        d.arc(box, -90, -90 + 360 * frac, fill=col, width=w)
        for ang in (-90, -90 + 360 * frac):
            a = math.radians(ang)
            rr = R - w / 2
            x, y = c + rr * math.cos(a), c + rr * math.sin(a)
            d.ellipse([x - w / 2, y - w / 2, x + w / 2, y + w / 2], fill=col)
    im.resize((size, size), Image.LANCZOS).save(path)

icon(192, 1.0, 'icon-192.png')
icon(512, 1.0, 'icon-512.png')
icon(180, 1.0, 'apple-touch-icon.png')
icon(512, 0.8, 'icon-maskable-512.png')
