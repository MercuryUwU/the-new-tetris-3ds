#!/usr/bin/env python3
"""HOME Menu icon, banner and sound: drawn and synthesised here, nothing from the game."""
import math, os, struct, wave
from PIL import Image, ImageDraw, ImageFont
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'platform', '3ds')
CY, YE, PU, GR, RE, OR, BL = (60,200,225), (240,200,60), (165,85,205), (90,190,85), (215,65,60), (235,140,50), (70,100,215)
def cell(d, x, y, s, c):
    b = max(1, s // 8)
    hi = tuple(min(255, v + 60) for v in c); lo = tuple(v * 55 // 100 for v in c)
    d.rectangle([x, y, x + s - 1, y + s - 1], fill=lo)
    d.rectangle([x, y, x + s - 1 - b, y + s - 1 - b], fill=hi)
    d.rectangle([x + b, y + b, x + s - 1 - b, y + s - 1 - b], fill=c)
def piece(d, x, y, s, c, cells):
    for cx, cy in cells: cell(d, x + cx * s, y + cy * s, s, c)
def back(w, h):
    im = Image.new('RGB', (w, h)); px = im.load()
    for y in range(h):
        for x in range(w):
            t = y / h; px[x, y] = (int(58 - 30 * t), int(44 - 22 * t), int(34 - 14 * t))
    return im
S = 4
im = back(48 * S, 48 * S); d = ImageDraw.Draw(im); s = 11 * S; o = 2 * S
piece(d, o, o, s, PU, [(1,0),(0,1),(1,1),(2,1)]); piece(d, o, o, s, OR, [(3,1),(3,2),(3,3),(2,3)])
piece(d, o, o, s, CY, [(0,2),(1,2),(2,2)]); piece(d, o, o, s, GR, [(0,3),(1,3)])
im.resize((48, 48), Image.LANCZOS).save(f'{out}/icon.png')
im = back(256 * S, 128 * S); d = ImageDraw.Draw(im); s = 16 * S
rows = 8 * S * 2
piece(d, 0, 96 * S, s, BL, [(0,0),(0,1),(1,1),(2,1)]); piece(d, 0, 96 * S, s, YE, [(3,0),(4,0),(3,1),(4,1)])
piece(d, 0, 96 * S, s, RE, [(5,0),(6,0),(6,1),(7,1)]); piece(d, 0, 96 * S, s, PU, [(9,0),(8,1),(9,1),(10,1)])
piece(d, 0, 96 * S, s, OR, [(13,0),(11,1),(12,1),(13,1)]); piece(d, 0, 96 * S, s, GR, [(15,0),(14,0),(14,1),(15,1)])
def font(z):
    for p in ('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'):
        if os.path.exists(p): return ImageFont.truetype(p, z)
    return ImageFont.load_default(z)
for text, z, y in (('THE NEW', 24, 14), ('TETRIS', 44, 38)):
    f = font(z * S); w = d.textlength(text, font=f); x = (256 * S - w) / 2
    d.text((x + 2 * S, y * S + 2 * S), text, font=f, fill=(15, 10, 8)); d.text((x, y * S), text, font=f, fill=(245, 225, 190))
im.resize((256, 128), Image.LANCZOS).convert('RGBA').save(f'{out}/banner.png')
R = 22050; n = int(R * 1.4); buf = [0.0] * n
for k, (t0, f) in enumerate([(0, 392), (.13, 523.25), (.26, 659.25), (.39, 783.99)]):
    for i in range(int(t0 * R), n):
        t = i / R - t0; buf[i] += 0.2 * math.exp(-4.5 * t) * (math.sin(2 * math.pi * f * t) + .3 * math.sin(4 * math.pi * f * t)) * min(1, t * 200)
with wave.open(f'{out}/banner.wav', 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(R)
    w.writeframes(b''.join(struct.pack('<h', int(max(-1, min(1, v * min(1, (n - i) / 2000))) * 32000)) for i, v in enumerate(buf)))
