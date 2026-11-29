# THE WORLD LEDGER — 28 November 2026
# Renders one 1024x1024 PNG summing up the world news of 28 Nov 2026.
# Reads stories.py in the same directory, writes $MAKEFUN_OUTPUT_DIR/entry.png
# (or /output/entry.png, or ./entry.png if neither exists).
# Deterministic: no clock, no randomness, no environment-dependent order.
# The grading sandbox has no Pillow and no system fonts, so this file
# always unpacks and prefers the bundled vendor/pillow.whl (falling back
# to a system Pillow only if the wheel cannot be imported), and only
# ever uses the fonts shipped in fonts/.

import math
import os
import sys
import zipfile
import tempfile

# The script's own directory must be importable even when the interpreter
# is started with -P (safe_path), which does not put it on sys.path.
_HERE = os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)


def _ensure_pil():
    # Always prefer the bundled wheel, so text metrics are identical in
    # every environment. A system Pillow (with a different FreeType) can
    # measure a line a pixel wider and flip a tight wrap into an extra
    # line, which trips fit_check and fails the whole run; the wheel's
    # Pillow 13.0.0 / FreeType 2.14.3 is the reference the image was
    # built and checked against. Only if the wheel itself cannot be
    # imported (e.g. it is built for another Python) fall back to a
    # system Pillow.
    here = os.path.dirname(os.path.abspath(__file__))
    wheel = os.path.join(here, "vendor", "pillow.whl")
    if os.path.isfile(wheel):
        tmp = tempfile.mkdtemp(prefix="ledger_pil_")
        with zipfile.ZipFile(wheel) as zf:
            zf.extractall(tmp)
        sys.path.insert(0, tmp)
        try:
            import PIL  # noqa: F401
            # Pillow loads its C extension lazily, so a bare `import PIL`
            # succeeds even when the wheel was built for another Python;
            # importing Image forces the extension to load and proves
            # the wheel is really usable here.
            from PIL import Image  # noqa: F401
            return
        except ImportError:
            # Wheel unusable here; drop it and any half-imported PIL
            # before falling back, or the broken partial module would
            # shadow the system one.
            sys.path.remove(tmp)
            for name in [m for m in sys.modules
                         if m == "PIL" or m.startswith("PIL.")]:
                del sys.modules[name]
    import PIL  # noqa: F401  (must succeed now, or the run fails loudly)


_ensure_pil()

from PIL import Image, ImageDraw, ImageFont  # noqa: E402

import stories  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = os.path.join(HERE, "fonts")

W, H = 1024, 1024
M = 22                      # outer margin
CW = W - 2 * M              # content width: 980

PAPER = (246, 241, 229)
CARD = (255, 253, 246)
INK = (25, 23, 19)
MUTED = (107, 98, 87)
FAINT = (168, 158, 143)
RULE = (25, 23, 19)
RED = (166, 58, 42)
BLUE = (44, 74, 122)
OCEAN = (203, 220, 228)
LAND = (216, 208, 184)
LAND_LINE = (138, 130, 112)
GOLD = (185, 138, 29)


def font(path, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, path), size)


SERIF_B = "dejavu/DejaVuSerif-Bold.ttf"
SERIF = "dejavu/DejaVuSerif.ttf"
SANS = "liberation/LiberationSans-Regular.ttf"
SANS_B = "liberation/LiberationSans-Bold.ttf"
SANS_I = "liberation/LiberationSans-Italic.ttf"
SERIF_B2 = "liberation/LiberationSerif-Bold.ttf"


def wrap(text, fnt, width):
    """Greedy word wrap; hard-splits a single over-long word by characters."""
    lines = []
    for para in text.split("\n"):
        cur = ""
        for word in para.split(" "):
            if word == "":
                continue
            trial = (cur + " " + word).strip()
            if fnt.getlength(trial) <= width:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = word
                while fnt.getlength(cur) > width and len(cur) > 1:
                    cut = 1
                    while cut < len(cur) and fnt.getlength(cur[:cut + 1]) <= width:
                        cut += 1
                    lines.append(cur[:cut])
                    cur = cur[cut:]
        if cur:
            lines.append(cur)
    return lines


def draw_lines(d, lines, x, y, fnt, fill, leading):
    for i, ln in enumerate(lines):
        d.text((x, y + i * leading), ln, font=fnt, fill=fill)
    return y + len(lines) * leading


def fit_check(lines, budget, what):
    if len(lines) > budget:
        raise RuntimeError("%s needs %d lines, budget %d: %r"
                           % (what, len(lines), budget, lines))


def text_w(fnt, s):
    return fnt.getlength(s)


# ---------------------------------------------------------------- scenes
# Small flat illustrations drawn with PIL primitives. One keyword per story
# (stories.py "scene"); the picture is decorative, the facts are in text.

def _burst(d, cx, cy, r, color, n=12):
    for i in range(n):
        a = 2 * math.pi * i / n
        a2 = a + math.pi / n
        d.polygon([(cx, cy),
                   (cx + r * math.cos(a), cy + r * math.sin(a)),
                   (cx + r * 0.45 * math.cos(a2), cy + r * 0.45 * math.sin(a2))],
                  fill=color)


def _cloud(d, x, y, s, color):
    d.ellipse([x, y, x + 3 * s, y + 2 * s], fill=color)
    d.ellipse([x + s, y - s, x + 3 * s, y + s], fill=color)
    d.ellipse([x + 2 * s, y, x + 4 * s, y + 2 * s], fill=color)


def _waves(d, x, y, w, color, amp=3, step=14):
    for xx in range(x, x + w, step):
        d.arc([xx, y, xx + step, y + 2 * amp], 180, 360, fill=color, width=2)


def draw_scene(d, kind, x, y, w, h):
    """Draw a flat illustration for `kind` inside the box (x, y, w, h)."""
    cx, cy = x + w / 2, y + h / 2
    bg = {
        "blast": (232, 205, 160), "clinic": (205, 222, 228),
        "skyline": (72, 66, 96), "vaccine": (198, 226, 214),
        "helicopter": (196, 216, 230), "flood": (170, 200, 220),
        "court": (224, 214, 190), "drones": (52, 58, 78),
        "laser": (40, 44, 60), "march": (238, 214, 180),
        "vote": (232, 226, 205), "tv": (88, 92, 104),
        "outage": (200, 200, 196), "planes": (188, 212, 230),
        "cloud": (176, 204, 226), "bottle": (208, 226, 222),
        "panda": (196, 224, 190), "jet": (178, 206, 228),
        "fair": (240, 220, 170), "ship": (168, 198, 220),
        "fire": (238, 188, 130), "money": (210, 226, 180),
        "jobs": (214, 210, 200), "bike": (226, 208, 170),
        "cricket": (186, 220, 178), "wrestling": (228, 200, 190),
        "rocket": (58, 62, 88), "refinery": (96, 84, 96),
    }.get(kind, (220, 214, 198))
    d.rectangle([x, y, x + w, y + h], fill=bg)

    if kind == "blast":
        d.rectangle([x + w * 0.18, y + h * 0.55, x + w * 0.82, y + h * 0.92],
                    fill=(120, 96, 70))
        d.polygon([(x + w * 0.12, y + h * 0.55), (cx, y + h * 0.28),
                   (x + w * 0.88, y + h * 0.55)], fill=(96, 74, 52))
        d.rectangle([x + w * 0.44, y + h * 0.72, x + w * 0.56, y + h * 0.92],
                    fill=(70, 52, 36))
        for (ox, oy, r) in ((0.30, 0.30, 0.13), (0.45, 0.20, 0.16),
                            (0.62, 0.32, 0.12)):
            d.ellipse([x + w * ox - r * w, y + h * oy - r * h,
                       x + w * ox + r * w, y + h * oy + r * h],
                      fill=(120, 118, 112))
        _burst(d, x + w * 0.72, y + h * 0.30, h * 0.22, (214, 110, 40))
    elif kind == "clinic":
        d.rectangle([x + w * 0.22, y + h * 0.30, x + w * 0.78, y + h * 0.92],
                    fill=(250, 250, 246))
        d.rectangle([x + w * 0.44, y + h * 0.08, x + w * 0.56, y + h * 0.30],
                    fill=(250, 250, 246))
        d.rectangle([x + w * 0.46, y + h * 0.40, x + w * 0.54, y + h * 0.62],
                    fill=(178, 52, 44))
        d.rectangle([x + w * 0.40, y + h * 0.47, x + w * 0.60, y + h * 0.55],
                    fill=(178, 52, 44))
        d.rectangle([x + w * 0.30, y + h * 0.70, x + w * 0.38, y + h * 0.80],
                    fill=(120, 160, 180))
        d.rectangle([x + w * 0.62, y + h * 0.70, x + w * 0.70, y + h * 0.80],
                    fill=(120, 160, 180))
    elif kind == "skyline":
        for (bx, bw, bh) in ((0.08, 0.14, 0.55), (0.26, 0.12, 0.70),
                             (0.42, 0.16, 0.48), (0.62, 0.12, 0.66),
                             (0.78, 0.14, 0.52)):
            d.rectangle([x + w * bx, y + h * (0.92 - bh),
                         x + w * (bx + bw), y + h * 0.92], fill=(28, 26, 44))
        d.line([x + w * 0.10, y + h * 0.30, x + w * 0.55, y + h * 0.55],
               fill=(240, 220, 150), width=3)
        _burst(d, x + w * 0.55, y + h * 0.55, h * 0.18, (240, 200, 90))
        d.ellipse([x + w * 0.82, y + h * 0.10, x + w * 0.94, y + h * 0.26],
                  fill=(240, 230, 200))
    elif kind == "vaccine":
        d.rectangle([x + w * 0.30, y + h * 0.45, x + w * 0.62, y + h * 0.60],
                    fill=(250, 250, 246), outline=(60, 90, 80), width=2)
        d.rectangle([x + w * 0.62, y + h * 0.50, x + w * 0.72, y + h * 0.55],
                    fill=(120, 140, 130))
        d.line([x + w * 0.72, y + h * 0.52, x + w * 0.90, y + h * 0.52],
               fill=(90, 90, 90), width=2)
        d.rectangle([x + w * 0.24, y + h * 0.42, x + w * 0.30, y + h * 0.63],
                    fill=(90, 120, 110))
        d.ellipse([x + w * 0.12, y + h * 0.20, x + w * 0.24, y + h * 0.36],
                  fill=(255, 255, 255))
        d.ellipse([x + w * 0.74, y + h * 0.66, x + w * 0.86, y + h * 0.82],
                  fill=(255, 255, 255))
    elif kind == "helicopter":
        d.ellipse([x + w * 0.28, y + h * 0.42, x + w * 0.62, y + h * 0.66],
                  fill=(150, 60, 50))
        d.line([x + w * 0.20, y + h * 0.38, x + w * 0.72, y + h * 0.38],
               fill=(60, 60, 60), width=3)
        d.line([x + w * 0.62, y + h * 0.52, x + w * 0.88, y + h * 0.44],
               fill=(150, 60, 50), width=4)
        d.line([x + w * 0.84, y + h * 0.30, x + w * 0.88, y + h * 0.58],
               fill=(60, 60, 60), width=3)
        d.ellipse([x + w * 0.52, y + h * 0.46, x + w * 0.60, y + h * 0.58],
                  fill=(200, 225, 235))
        d.line([x + w * 0.40, y + h * 0.66, x + w * 0.40, y + h * 0.80],
               fill=(60, 60, 60), width=2)
        d.line([x + w * 0.54, y + h * 0.66, x + w * 0.54, y + h * 0.80],
               fill=(60, 60, 60), width=2)
    elif kind == "flood":
        d.polygon([(x + w * 0.10, y + h * 0.55), (x + w * 0.28, y + h * 0.30),
                   (x + w * 0.46, y + h * 0.55)], fill=(120, 90, 60))
        d.polygon([(x + w * 0.55, y + h * 0.55), (x + w * 0.73, y + h * 0.30),
                   (x + w * 0.91, y + h * 0.55)], fill=(100, 78, 52))
        d.rectangle([x, y + h * 0.55, x + w, y + h * 0.92], fill=(70, 120, 160))
        _waves(d, x + 4, y + h * 0.62, w - 8, (220, 235, 245))
        _waves(d, x + 4, y + h * 0.76, w - 8, (200, 220, 235))
    elif kind == "court":
        d.polygon([(x + w * 0.10, y + h * 0.34), (cx, y + h * 0.10),
                   (x + w * 0.90, y + h * 0.34)], fill=(150, 120, 80))
        for bx in (0.16, 0.38, 0.60, 0.80):
            d.rectangle([x + w * bx, y + h * 0.38, x + w * (bx + 0.07),
                         y + h * 0.88], fill=(240, 234, 214))
        d.rectangle([x + w * 0.08, y + h * 0.88, x + w * 0.92, y + h * 0.94],
                    fill=(150, 120, 80))
    elif kind == "drones":
        for (ox, oy, s) in ((0.25, 0.30, 1.0), (0.55, 0.55, 0.8),
                            (0.78, 0.25, 0.7)):
            px, py = x + w * ox, y + h * oy
            r = h * 0.10 * s
            d.ellipse([px - r, py - r * 0.5, px + r, py + r * 0.5],
                      fill=(220, 220, 215))
            d.line([px - r * 1.6, py - r, px + r * 1.6, py + r],
                   fill=(200, 200, 195), width=2)
            d.line([px - r * 1.6, py + r, px + r * 1.6, py - r],
                   fill=(200, 200, 195), width=2)
        d.line([x + w * 0.10, y + h * 0.85, x + w * 0.90, y + h * 0.85],
               fill=(240, 200, 90), width=2)
        for xx in range(0, 9):
            d.ellipse([x + w * (0.10 + xx * 0.10), y + h * 0.82,
                       x + w * (0.10 + xx * 0.10) + 3, y + h * 0.82 + 3],
                      fill=(240, 200, 90))
    elif kind == "laser":
        d.polygon([(x + w * 0.55, y + h * 0.30), (x + w * 0.75, y + h * 0.30),
                   (x + w * 0.85, y + h * 0.45), (x + w * 0.55, y + h * 0.45)],
                  fill=(200, 205, 210))
        d.polygon([(x + w * 0.75, y + h * 0.32), (x + w * 0.95, y + h * 0.38),
                   (x + w * 0.75, y + h * 0.44)], fill=(170, 175, 180))
        d.line([x + w * 0.05, y + h * 0.85, x + w * 0.60, y + h * 0.38],
               fill=(235, 60, 50), width=3)
        _burst(d, x + w * 0.62, y + h * 0.36, h * 0.14, (240, 180, 60))
    elif kind == "march":
        for (ox, s, c) in ((0.15, 1.0, (166, 58, 42)), (0.32, 0.9, (44, 74, 122)),
                           (0.50, 1.05, (46, 110, 80)), (0.68, 0.9, (185, 138, 29)),
                           (0.85, 1.0, (120, 80, 130))):
            px = x + w * ox
            d.ellipse([px - h * 0.11 * s, y + h * 0.30,
                       px + h * 0.11 * s, y + h * 0.30 + h * 0.22 * s],
                      fill=c)
            d.rectangle([px - h * 0.16 * s, y + h * 0.55,
                         px + h * 0.16 * s, y + h * 0.92], fill=c)
        d.rectangle([x + w * 0.38, y + h * 0.08, x + w * 0.62, y + h * 0.24],
                    fill=(250, 250, 246), outline=(60, 60, 60))
        d.line([x + w * 0.50, y + h * 0.24, x + w * 0.50, y + h * 0.45],
               fill=(60, 60, 60), width=2)
    elif kind == "vote":
        d.rectangle([x + w * 0.30, y + h * 0.45, x + w * 0.70, y + h * 0.92],
                    fill=(150, 70, 60))
        d.rectangle([x + w * 0.26, y + h * 0.38, x + w * 0.74, y + h * 0.48],
                    fill=(120, 55, 48))
        d.rectangle([x + w * 0.44, y + h * 0.40, x + w * 0.56, y + h * 0.45],
                    fill=(40, 40, 40))
        d.polygon([(x + w * 0.42, y + h * 0.42), (x + w * 0.52, y + h * 0.10),
                   (x + w * 0.62, y + h * 0.14), (x + w * 0.54, y + h * 0.44)],
                  fill=(250, 250, 246), outline=(90, 90, 90))
        d.line([x + w * 0.50, y + h * 0.20, x + w * 0.55, y + h * 0.28],
               fill=(46, 110, 80), width=3)
        d.line([x + w * 0.55, y + h * 0.28, x + w * 0.60, y + h * 0.16],
               fill=(46, 110, 80), width=3)
    elif kind == "tv":
        d.rectangle([x + w * 0.18, y + h * 0.25, x + w * 0.82, y + h * 0.80],
                    fill=(30, 30, 36), outline=(180, 180, 180), width=2)
        for i in range(6):
            yy = y + h * (0.32 + i * 0.07)
            d.line([x + w * 0.22, yy, x + w * 0.78, yy],
                   fill=(140 + i * 12, 140 + i * 12, 150), width=2)
        d.line([x + w * 0.50, y + h * 0.25, x + w * 0.30, y + h * 0.06],
               fill=(180, 180, 180), width=2)
        d.line([x + w * 0.50, y + h * 0.25, x + w * 0.70, y + h * 0.06],
               fill=(180, 180, 180), width=2)
        d.line([x + w * 0.28, y + h * 0.55, x + w * 0.72, y + h * 0.55],
               fill=(235, 60, 50), width=4)
    elif kind == "outage":
        d.rectangle([x + w * 0.20, y + h * 0.22, x + w * 0.80, y + h * 0.72],
                    fill=(40, 44, 52))
        d.rectangle([x + w * 0.46, y + h * 0.34, x + w * 0.54, y + h * 0.56],
                    fill=(240, 200, 90))
        d.ellipse([cx - h * 0.06, y + h * 0.60, cx + h * 0.06, y + h * 0.72],
                  fill=(240, 200, 90))
        d.line([x + w * 0.30, y + h * 0.85, x + w * 0.70, y + h * 0.85],
               fill=(90, 90, 90), width=3)
    elif kind == "planes":
        for (ox, oy, s, c) in ((0.30, 0.35, 1.0, (250, 250, 246)),
                               (0.65, 0.60, 0.85, (200, 210, 220))):
            px, py = x + w * ox, y + h * oy
            d.polygon([(px - h * 0.35 * s, py), (px + h * 0.30 * s, py - h * 0.08 * s),
                       (px + h * 0.38 * s, py), (px + h * 0.30 * s, py + h * 0.08 * s)],
                      fill=c, outline=(90, 100, 110))
            d.polygon([(px - h * 0.05 * s, py - h * 0.06 * s),
                       (px + h * 0.12 * s, py - h * 0.28 * s),
                       (px + h * 0.20 * s, py - h * 0.06 * s)], fill=c)
        d.line([x + w * 0.05, y + h * 0.15, x + w * 0.45, y + h * 0.30],
               fill=(255, 255, 255), width=2)
        d.line([x + w * 0.55, y + h * 0.70, x + w * 0.95, y + h * 0.55],
               fill=(255, 255, 255), width=2)
    elif kind == "cloud":
        _cloud(d, x + w * 0.20, y + h * 0.30, h * 0.16, (250, 250, 246))
        _cloud(d, x + w * 0.55, y + h * 0.55, h * 0.12, (235, 238, 242))
        d.polygon([(x + w * 0.62, y + h * 0.55), (x + w * 0.52, y + h * 0.80),
                   (x + w * 0.60, y + h * 0.80), (x + w * 0.55, y + h * 0.95),
                   (x + w * 0.68, y + h * 0.72)], fill=(240, 200, 90))
    elif kind == "bottle":
        d.rectangle([x + w * 0.44, y + h * 0.12, x + w * 0.56, y + h * 0.30],
                    fill=(120, 170, 190))
        d.rectangle([x + w * 0.42, y + h * 0.08, x + w * 0.58, y + h * 0.14],
                    fill=(60, 90, 110))
        d.rounded_rectangle([x + w * 0.36, y + h * 0.30, x + w * 0.64,
                             y + h * 0.92], radius=8, fill=(170, 210, 225))
        d.rectangle([x + w * 0.36, y + h * 0.52, x + w * 0.64, y + h * 0.66],
                    fill=(250, 250, 246))
        d.ellipse([x + w * 0.74, y + h * 0.60, x + w * 0.86, y + h * 0.78],
                  fill=(70, 120, 160))
    elif kind == "panda":
        d.ellipse([x + w * 0.22, y + h * 0.14, x + w * 0.36, y + h * 0.32],
                  fill=(40, 40, 40))
        d.ellipse([x + w * 0.64, y + h * 0.14, x + w * 0.78, y + h * 0.32],
                  fill=(40, 40, 40))
        d.ellipse([cx - h * 0.34, y + h * 0.16, cx + h * 0.34, y + h * 0.84],
                  fill=(250, 250, 246))
        d.ellipse([cx - h * 0.26, y + h * 0.36, cx - h * 0.06, y + h * 0.58],
                  fill=(40, 40, 40))
        d.ellipse([cx + h * 0.06, y + h * 0.36, cx + h * 0.26, y + h * 0.58],
                  fill=(40, 40, 40))
        d.ellipse([cx - h * 0.06, y + h * 0.30, cx + h * 0.06, y + h * 0.44],
                  fill=(40, 40, 40))
        d.ellipse([cx - h * 0.05, y + h * 0.60, cx + h * 0.05, y + h * 0.70],
                  fill=(40, 40, 40))
    elif kind == "jet":
        d.polygon([(x + w * 0.15, y + h * 0.55), (x + w * 0.85, y + h * 0.45),
                   (x + w * 0.90, y + h * 0.55), (x + w * 0.15, y + h * 0.65)],
                  fill=(90, 100, 115))
        d.polygon([(x + w * 0.45, y + h * 0.50), (x + w * 0.60, y + h * 0.20),
                   (x + w * 0.68, y + h * 0.50)], fill=(70, 80, 95))
        d.polygon([(x + w * 0.50, y + h * 0.55), (x + w * 0.62, y + h * 0.85),
                   (x + w * 0.70, y + h * 0.55)], fill=(70, 80, 95))
        d.ellipse([x + w * 0.78, y + h * 0.46, x + w * 0.86, y + h * 0.56],
                  fill=(180, 200, 215))
    elif kind == "fair":
        d.rectangle([x, y + h * 0.55, x + w, y + h * 0.92], fill=(120, 140, 110))
        d.polygon([(x + w * 0.20, y + h * 0.55), (x + w * 0.50, y + h * 0.12),
                   (x + w * 0.80, y + h * 0.55)], fill=(240, 235, 220))
        d.polygon([(x + w * 0.35, y + h * 0.55), (x + w * 0.50, y + h * 0.30),
                   (x + w * 0.65, y + h * 0.55)], fill=(166, 58, 42))
        for fx in (0.25, 0.50, 0.75):
            d.line([x + w * fx, y + h * 0.55, x + w * fx, y + h * 0.30],
                   fill=(80, 80, 80), width=2)
            d.polygon([(x + w * fx, y + h * 0.30), (x + w * (fx + 0.08),
                        y + h * 0.36), (x + w * fx, y + h * 0.42)],
                      fill=(44, 74, 122))
    elif kind == "ship":
        d.rectangle([x, y + h * 0.62, x + w, y + h * 0.92], fill=(70, 120, 160))
        _waves(d, x + 4, y + h * 0.68, w - 8, (220, 235, 245))
        d.polygon([(x + w * 0.15, y + h * 0.62), (x + w * 0.85, y + h * 0.62),
                   (x + w * 0.78, y + h * 0.80), (x + w * 0.22, y + h * 0.80)],
                  fill=(120, 60, 50))
        for (bx, c) in ((0.25, (240, 200, 90)), (0.42, (70, 130, 110)),
                        (0.59, (200, 90, 70))):
            d.rectangle([x + w * bx, y + h * 0.34, x + w * (bx + 0.14),
                         y + h * 0.62], fill=c)
        d.rectangle([x + w * 0.76, y + h * 0.40, x + w * 0.82, y + h * 0.62],
                    fill=(250, 250, 246))
    elif kind == "fire":
        d.rectangle([x + w * 0.20, y + h * 0.45, x + w * 0.80, y + h * 0.92],
                    fill=(120, 100, 80))
        for i in range(4):
            yy = y + h * (0.50 + i * 0.10)
            d.line([x + w * 0.24, yy, x + w * 0.76, yy], fill=(200, 190, 170),
                   width=2)
        for (fx, s, c) in ((0.35, 1.0, (235, 120, 40)), (0.55, 1.2, (240, 170, 50)),
                           (0.70, 0.85, (220, 90, 30))):
            px = x + w * fx
            d.polygon([(px - h * 0.14 * s, y + h * 0.48),
                       (px, y + h * 0.48 - h * 0.42 * s),
                       (px + h * 0.14 * s, y + h * 0.48)], fill=c)
    elif kind == "money":
        for (ox, oy, r) in ((0.30, 0.40, 0.20), (0.55, 0.55, 0.24),
                            (0.76, 0.32, 0.16)):
            px, py = x + w * ox, y + h * oy
            d.ellipse([px - r * w, py - r * h, px + r * w, py + r * h],
                      fill=(240, 200, 90), outline=(160, 120, 30), width=2)
            d.text((px - 3, py - 6), "$", font=font(SANS_B, 13), fill=(140, 100, 20))
        d.rectangle([x + w * 0.10, y + h * 0.82, x + w * 0.90, y + h * 0.90],
                    fill=(90, 130, 70))
    elif kind == "jobs":
        d.rounded_rectangle([x + w * 0.28, y + h * 0.35, x + w * 0.72,
                             y + h * 0.85], radius=6, fill=(110, 80, 50))
        d.rectangle([x + w * 0.42, y + h * 0.22, x + w * 0.58, y + h * 0.36],
                    outline=(110, 80, 50), width=4)
        d.line([x + w * 0.28, y + h * 0.60, x + w * 0.72, y + h * 0.60],
               fill=(240, 220, 180), width=3)
        d.rectangle([x + w * 0.47, y + h * 0.56, x + w * 0.53, y + h * 0.66],
                    fill=(240, 220, 180))
    elif kind == "bike":
        for wx in (0.28, 0.72):
            px = x + w * wx
            d.ellipse([px - h * 0.20, y + h * 0.55, px + h * 0.20,
                       y + h * 0.95], outline=(40, 40, 40), width=3)
        d.line([x + w * 0.28, y + h * 0.75, x + w * 0.50, y + h * 0.45],
               fill=(166, 58, 42), width=3)
        d.line([x + w * 0.50, y + h * 0.45, x + w * 0.72, y + h * 0.75],
               fill=(166, 58, 42), width=3)
        d.line([x + w * 0.50, y + h * 0.45, x + w * 0.62, y + h * 0.42],
               fill=(166, 58, 42), width=3)
        d.line([x + w * 0.62, y + h * 0.42, x + w * 0.68, y + h * 0.30],
               fill=(40, 40, 40), width=3)
        d.line([x, y + h * 0.92, x + w, y + h * 0.92], fill=(255, 255, 255),
               width=3)
        d.line([x + w * 0.10, y + h * 0.25, x + w * 0.30, y + h * 0.25],
               fill=(255, 255, 255), width=2)
    elif kind == "cricket":
        d.rectangle([x + w * 0.10, y + h * 0.70, x + w * 0.90, y + h * 0.92],
                    fill=(140, 170, 110))
        d.line([x + w * 0.30, y + h * 0.20, x + w * 0.45, y + h * 0.70],
               fill=(190, 150, 90), width=5)
        d.ellipse([x + w * 0.62, y + h * 0.55, x + w * 0.72, y + h * 0.68],
                  fill=(178, 52, 44))
        for sx in (0.78, 0.83, 0.88):
            d.line([x + w * sx, y + h * 0.45, x + w * sx, y + h * 0.70],
                   fill=(240, 230, 200), width=3)
    elif kind == "wrestling":
        d.rectangle([x + w * 0.15, y + h * 0.25, x + w * 0.85, y + h * 0.85],
                    fill=(200, 190, 170), outline=(120, 40, 40), width=3)
        for ry in (0.35, 0.55, 0.75):
            d.line([x + w * 0.15, y + h * ry, x + w * 0.85, y + h * ry],
                   fill=(178, 52, 44), width=2)
        _burst(d, cx, y + h * 0.55, h * 0.16, (240, 200, 90))
    elif kind == "rocket":
        d.polygon([(cx, y + h * 0.08), (cx + h * 0.14, y + h * 0.45),
                   (cx - h * 0.14, y + h * 0.45)], fill=(240, 240, 238))
        d.ellipse([cx - h * 0.05, y + h * 0.14, cx + h * 0.05, y + h * 0.28],
                  fill=(44, 74, 122))
        d.polygon([(cx - h * 0.14, y + h * 0.40), (cx - h * 0.26, y + h * 0.62),
                   (cx - h * 0.10, y + h * 0.55)], fill=(166, 58, 42))
        d.polygon([(cx + h * 0.14, y + h * 0.40), (cx + h * 0.26, y + h * 0.62),
                   (cx + h * 0.10, y + h * 0.55)], fill=(166, 58, 42))
        d.polygon([(cx - h * 0.08, y + h * 0.55), (cx, y + h * 0.90),
                   (cx + h * 0.08, y + h * 0.55)], fill=(240, 170, 50))
        for i in range(5):
            sx = x + w * (0.10 + i * 0.18)
            d.ellipse([sx, y + h * 0.15, sx + 3, y + h * 0.15 + 3],
                      fill=(255, 255, 255))
    elif kind == "refinery":
        d.rectangle([x + w * 0.15, y + h * 0.50, x + w * 0.30, y + h * 0.92],
                    fill=(60, 58, 70))
        d.rectangle([x + w * 0.35, y + h * 0.35, x + w * 0.50, y + h * 0.92],
                    fill=(70, 66, 80))
        d.rectangle([x + w * 0.55, y + h * 0.55, x + w * 0.75, y + h * 0.92],
                    fill=(60, 58, 70))
        d.rectangle([x + w * 0.80, y + h * 0.20, x + w * 0.86, y + h * 0.92],
                    fill=(80, 76, 90))
        d.polygon([(x + w * 0.80, y + h * 0.20), (x + w * 0.83, y + h * 0.02),
                   (x + w * 0.86, y + h * 0.20)], fill=(240, 170, 50))
        d.ellipse([x + w * 0.78, y + h * 0.30, x + w * 0.88, y + h * 0.40],
                  fill=(200, 200, 195))


# ---------------------------------------------------------------- map

CONTINENTS = [
    # North America
    [(-168, 66), (-150, 70), (-135, 69), (-125, 71), (-115, 68), (-105, 68),
     (-95, 69), (-85, 66), (-80, 62), (-75, 62), (-65, 60), (-55, 52),
     (-60, 47), (-65, 44), (-70, 42), (-75, 35), (-80, 32), (-81, 26),
     (-87, 21), (-90, 21), (-97, 16), (-94, 17), (-100, 18), (-105, 20),
     (-110, 23), (-114, 28), (-117, 33), (-122, 37), (-124, 42), (-124, 48),
     (-130, 55), (-140, 60), (-150, 59), (-158, 58), (-165, 60), (-168, 66)],
    # South America
    [(-79, 9), (-77, 4), (-80, -3), (-81, -6), (-79, -9), (-77, -12),
     (-72, -18), (-70, -23), (-70, -30), (-72, -37), (-73, -44), (-73, -50),
     (-69, -52), (-66, -55), (-65, -47), (-62, -41), (-57, -38), (-52, -33),
     (-48, -28), (-41, -23), (-39, -17), (-35, -9), (-35, -6), (-40, -3),
     (-44, -2), (-50, 0), (-52, 4), (-55, 6), (-60, 8), (-62, 9),
     (-68, 11), (-72, 12), (-77, 8)],
    # Africa
    [(-6, 35), (-10, 31), (-15, 28), (-17, 21), (-17, 15), (-16, 12),
     (-13, 8), (-8, 5), (-4, 5), (0, 6), (6, 4), (9, 4), (9, -1),
     (12, -5), (13, -12), (12, -18), (13, -22), (15, -27), (18, -33),
     (20, -35), (26, -34), (30, -29), (33, -26), (36, -22), (40, -16),
     (40, -10), (41, -4), (44, -1), (48, 1), (51, 2), (51, 10), (46, 11),
     (43, 12), (40, 15), (38, 18), (37, 22), (35, 27), (33, 31), (30, 31),
     (25, 32), (20, 32), (15, 32), (11, 34), (10, 37), (-6, 35)],
    # Eurasia
    [(-10, 36), (-9, 38), (-9, 43), (-4, 44), (-2, 44), (-1, 46), (-4, 48),
     (-1, 49), (2, 51), (4, 53), (7, 54), (8, 57), (10, 59), (6, 60),
     (5, 62), (11, 64), (15, 66), (18, 69), (22, 70), (28, 71), (32, 70),
     (38, 68), (44, 68), (50, 69), (55, 68), (62, 69), (68, 69), (72, 72),
     (78, 72), (85, 74), (92, 75), (100, 77), (108, 76), (115, 73),
     (122, 72), (130, 72), (138, 72), (146, 72), (152, 70), (158, 69),
     (162, 66), (168, 66), (178, 65), (178, 62), (172, 60), (170, 60),
     (162, 58), (158, 52), (156, 51), (150, 59), (142, 55), (140, 48),
     (138, 46), (135, 43), (132, 43), (128, 39), (126, 40), (122, 38),
     (120, 34), (121, 31), (120, 28), (118, 25), (112, 22), (109, 19),
     (108, 16), (106, 10), (104, 9), (102, 8), (100, 7), (98, 10), (97, 15),
     (94, 17), (92, 21), (90, 22), (88, 22), (86, 20), (84, 19), (80, 15),
     (80, 13), (77, 8), (76, 10), (74, 14), (72, 20), (70, 21), (68, 23),
     (66, 25), (63, 25), (60, 25), (57, 26), (55, 27), (52, 28), (50, 29),
     (48, 30), (46, 29), (44, 29), (42, 27), (40, 26), (39, 24), (38, 22),
     (36, 20), (34, 18), (33, 16), (31, 15), (29, 15), (27, 14), (25, 15),
     (22, 17), (20, 19), (18, 20), (15, 22), (13, 24), (12, 28), (11, 31),
     (10, 34), (6, 37), (0, 36), (-5, 36), (-9, 37), (-10, 36)],
    # Australia
    [(113, -22), (114, -28), (115, -35), (118, -35), (122, -34), (126, -32),
     (129, -32), (132, -32), (135, -35), (137, -35), (140, -38), (144, -38),
     (147, -39), (150, -37), (152, -34), (153, -31), (153, -27), (151, -24),
     (149, -20), (146, -19), (143, -15), (142, -11), (140, -13), (137, -12),
     (135, -15), (133, -12), (131, -12), (129, -14), (126, -14), (123, -16),
     (120, -19), (117, -20), (114, -21), (113, -22)],
    # Greenland
    [(-45, 60), (-40, 62), (-35, 65), (-30, 68), (-25, 70), (-20, 70),
     (-22, 74), (-30, 76), (-40, 76), (-50, 74), (-55, 70), (-58, 64),
     (-52, 60), (-45, 60)],
    # Japan
    [(130, 31), (132, 33), (135, 34), (137, 35), (139, 36), (140, 38),
     (141, 40), (142, 42), (143, 44), (141, 45), (140, 43), (139, 39),
     (137, 37), (134, 35), (131, 33), (130, 31)],
    # Madagascar
    [(44, -16), (47, -15), (50, -16), (49, -20), (47, -24), (45, -25),
     (44, -20)],
]

ISLANDS = [  # (lon, lat, rx, ry) ellipses for small landmasses
    (-2, 54, 3.5, 5), (103, -2, 6, 2.5), (113, -3, 5, 2), (120, -5, 4, 2),
    (130, -3, 5, 2), (167, -16, 2.5, 3), (172, -41, 2, 5), (175, -38, 2, 4),
    (20, -28, 2, 2), (55, -20, 2, 2),
]


def _project(lon, lat, x0, y0, w, h):
    # Equirectangular, lat 84..-58 so the map fills its box.
    px = x0 + (lon + 180.0) / 360.0 * w
    py = y0 + (84.0 - lat) / 142.0 * h
    return px, py


def draw_map(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=OCEAN)
    # graticule every 30 degrees
    for lon in range(-150, 181, 30):
        px, _ = _project(lon, 0, x0, y0, w, h)
        d.line([px, y0, px, y0 + h], fill=(255, 255, 255), width=1)
    for lat in range(-30, 61, 30):
        _, py = _project(0, lat, x0, y0, w, h)
        d.line([x0, py, x0 + w, py], fill=(255, 255, 255), width=1)
    for poly in CONTINENTS:
        pts = [_project(lon, lat, x0, y0, w, h) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=LAND_LINE)
    for lon, lat, rx, ry in ISLANDS:
        px, py = _project(lon, lat, x0, y0, w, h)
        sx = rx / 360.0 * w
        sy = ry / 142.0 * h
        d.ellipse([px - sx, py - sy, px + sx, py + sy],
                  fill=LAND, outline=LAND_LINE)
    # pins, in story order. Dense regions (Paris, Washington, the Pearl
    # River Delta) hold several stories within a few pixels, so each pin
    # takes the closest slot on a small deterministic grid that clears
    # every pin already placed; nothing is ever drawn on top of another pin.
    placed = []
    pin_font = font(SANS_B, 8)
    grid = sorted(
        ((dx, dy) for dx in range(-45, 46, 5) for dy in range(-35, 36, 5)),
        key=lambda p: (p[0] * p[0] + p[1] * p[1], p[0], p[1]))
    for s in stories.STORIES:
        ox0, oy0 = _project(s["lon"], s["lat"], x0, y0, w, h)
        px, py = ox0, oy0
        for dx, dy in grid:
            cx, cy = ox0 + dx, oy0 + dy
            if all((cx - qx) ** 2 + (cy - qy) ** 2 >= 15.0 ** 2
                   for qx, qy in placed):
                px, py = cx, cy
                break
        px = min(max(px, x0 + 8), x0 + w - 8)
        py = min(max(py, y0 + 8), y0 + h - 8)
        placed.append((px, py))
        d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=RED,
                  outline=(255, 255, 255), width=1)
        num = str(s["n"])
        tw = pin_font.getlength(num)
        d.text((px - tw / 2, py - 5), num, font=pin_font, fill=(255, 255, 255))


# ---------------------------------------------------------------- page

def section_label(d, x, y, text):
    fnt = font(SANS_B, 11)
    d.text((x, y), text, font=fnt, fill=INK)
    d.line([x + text_w(fnt, text) + 8, y + 6, x + CW, y + 6],
           fill=FAINT, width=1)
    return y + 16


def number_badge(d, x, y, n, size=20):
    d.rectangle([x, y, x + size, y + size], fill=INK)
    fnt = font(SANS_B, 12)
    t = str(n)
    d.text((x + (size - fnt.getlength(t)) / 2, y + 3), t, font=fnt,
           fill=(255, 255, 255))


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    by_num = {s["n"]: s for s in stories.STORIES}
    assert len(stories.STORIES) == 36, "expected 36 stories"
    assert sorted(by_num) == list(range(1, 37)), "story numbers must be 1..36"

    # ---- masthead
    d.line([M, 10, W - M, 10], fill=RULE, width=2)
    title_f = font(SERIF_B, 50)
    title = stories.EDITION
    tw = title_f.getlength(title)
    d.text(((W - tw) / 2, 14), title, font=title_f, fill=INK)
    d.line([M, 76, W - M, 76], fill=RULE, width=2)
    small_b = font(SANS_B, 11)
    small = font(SANS, 11)
    d.text((M, 82), stories.DATE_LABEL, font=small_b, fill=INK)
    tag = stories.TAGLINE
    d.text(((W - text_w(small, tag)) / 2, 82), tag, font=small, fill=MUTED)
    right = "UTC EDITION  ·  No. 28"
    d.text((W - M - text_w(small_b, right), 82), right, font=small_b, fill=INK)
    d.line([M, 100, W - M, 100], fill=RULE, width=1)

    # ---- stat strip: 6 boxes
    stat_y, stat_h = 106, 30
    box_w = 159
    gap = (CW - 6 * box_w) // 5
    for i, (num, label) in enumerate(stories.STATS):
        bx = M + i * (box_w + gap)
        d.rectangle([bx, stat_y, bx + box_w, stat_y + stat_h],
                    fill=CARD, outline=FAINT, width=1)
        nf = font(SERIF_B2, 15)
        lf = font(SANS, 8)
        nw = nf.getlength(num)
        d.text((bx + (box_w - nw) / 2, stat_y + 2), num, font=nf, fill=RED)
        lw = lf.getlength(label)
        d.text((bx + (box_w - lw) / 2, stat_y + 19), label, font=lf, fill=INK)

    # ---- three feature stories
    feat_y = 142
    feat_h = 198
    col_w = (CW - 2 * 10) // 3
    for ci, n in enumerate(stories.FEATURES):
        s = by_num[n]
        fx = M + ci * (col_w + 10)
        color = stories.REGION_COLORS[s["region"]]
        draw_scene(d, s["scene"], fx, feat_y, col_w, 72)
        number_badge(d, fx, feat_y, n)
        ky = feat_y + 78
        kf = font(SANS_B, 10)
        d.rectangle([fx, ky + 1, fx + 7, ky + 8], fill=color)
        d.text((fx + 11, ky), s["kicker"], font=kf, fill=color)
        hf = font(SERIF_B2, 19)
        head_lines = wrap(s["head"].upper(), hf, col_w)
        fit_check(head_lines, 2, "feature %d headline" % n)
        draw_lines(d, head_lines, fx, ky + 15, hf, INK, 21)
        df = font(SANS, 11)
        deck_lines = wrap(s["deck"], df, col_w)
        fit_check(deck_lines, 3, "feature %d deck" % n)
        draw_lines(d, deck_lines, fx, ky + 15 + 2 * 21 + 3, df, INK, 13)
        sf = font(SANS_I, 9)
        d.text((fx, feat_y + feat_h - 12), "Source: " + s["source"],
               font=sf, fill=MUTED)
        d.line([fx, feat_y + feat_h + 2, fx + col_w, feat_y + feat_h + 2],
               fill=FAINT, width=1)

    # ---- ten brief cards, two rows of five
    brief_y = 346
    card_w = 188
    card_gap = 10
    card_h = 116
    row_gap = 4
    for i, n in enumerate(stories.BRIEFS):
        s = by_num[n]
        row, col = divmod(i, 5)
        bx = M + col * (card_w + card_gap)
        by = brief_y + row * (card_h + row_gap)
        color = stories.REGION_COLORS[s["region"]]
        draw_scene(d, s["scene"], bx, by, card_w, 26)
        number_badge(d, bx, by, n, size=16)
        kf = font(SANS_B, 9)
        d.text((bx, by + 29), "%d · %s" % (n, s["kicker"]), font=kf, fill=color)
        hf = font(SERIF_B2, 12)
        head_lines = wrap(s["head"].upper(), hf, card_w)
        fit_check(head_lines, 2, "brief %d headline" % n)
        draw_lines(d, head_lines, bx, by + 41, hf, INK, 14)
        df = font(SANS, 9)
        deck_lines = wrap(s["deck"], df, card_w)
        fit_check(deck_lines, 3, "brief %d deck" % n)
        draw_lines(d, deck_lines, bx, by + 71, df, INK, 11)
        sf = font(SANS_I, 8)
        d.text((bx, by + card_h - 10), s["source"], font=sf, fill=MUTED)

    # ---- numbered list of the remaining 23 stories, two columns
    rest = [s for s in stories.STORIES
            if s["n"] not in stories.FEATURES and s["n"] not in stories.BRIEFS]
    assert len(rest) == 23, "expected 23 list stories, got %d" % len(rest)
    list_y = section_label(d, M, 586, "THE REST OF THE DAY — NUMBERED IN ORDER")
    col_w2 = (CW - 20) // 2
    lf = font(SANS, 11)
    bf = font(SANS_B, 11)
    left_items = rest[:12]
    right_items = rest[12:]
    for ci, items in enumerate((left_items, right_items)):
        lx = M + ci * (col_w2 + 20)
        for ri, s in enumerate(items):
            ry = list_y + ri * 14
            d.text((lx, ry), "%d." % s["n"], font=bf, fill=RED)
            num_w = bf.getlength("%d." % s["n"]) + 4
            line = s["line"] + " — " + s["source"]
            if lf.getlength(line) > col_w2 - num_w:
                raise RuntimeError("list line %d too wide: %r" % (s["n"], line))
            d.text((lx + num_w, ry), line, font=lf, fill=INK)
    list_bottom = list_y + 12 * 14

    # ---- world map with 36 numbered pins
    map_y = section_label(d, M, list_bottom + 6,
                          "WHERE IT HAPPENED — 36 STORIES ON ONE MAP")
    map_h = 100
    draw_map(d, M, map_y, CW, map_h)
    d.rectangle([M, map_y, M + CW, map_y + map_h], outline=FAINT, width=1)

    # ---- UTC timeline (approximate first-report times)
    tl_title_y = map_y + map_h + 4
    tf = font(SANS_B, 10)
    d.text((M, tl_title_y), "THE DAY IN UTC — FIRST REPORTS (APPROX.)",
           font=tf, fill=INK)
    note = "Times are approximate UTC, from first reports."
    nf2 = font(SANS_I, 9)
    d.text((W - M - text_w(nf2, note), tl_title_y), note, font=nf2, fill=MUTED)
    axis_y = tl_title_y + 34
    ax0, ax1 = M + 18, W - M - 18
    d.line([ax0, axis_y, ax1, axis_y], fill=RULE, width=2)
    for hr in range(0, 25, 4):
        tx = ax0 + hr / 24.0 * (ax1 - ax0)
        d.line([tx, axis_y - 3, tx, axis_y + 3], fill=RULE, width=1)
    for i, (hhmm, n, desc) in enumerate(stories.TIMELINE):
        hh, mm = int(hhmm[:2]), int(hhmm[3:])
        tx = ax0 + (hh + mm / 60.0) / 24.0 * (ax1 - ax0)
        d.ellipse([tx - 4, axis_y - 4, tx + 4, axis_y + 4], fill=RED,
                  outline=(255, 255, 255), width=1)
        tf1 = font(SANS_B, 9)
        tf2 = font(SANS, 8)
        t1 = hhmm + "  ·  #" + str(n)
        t2 = desc
        w1 = max(text_w(tf1, t1), text_w(tf2, t2))
        lx = min(max(tx - w1 / 2, M), W - M - w1)
        if i % 2 == 0:
            d.text((lx, axis_y - 24), t1, font=tf1, fill=INK)
            d.text((lx, axis_y - 14), t2, font=tf2, fill=MUTED)
        else:
            d.text((lx, axis_y + 6), t1, font=tf1, fill=INK)
            d.text((lx, axis_y + 16), t2, font=tf2, fill=MUTED)

    # ---- DATE CHECK box: what was cut and why
    dc_y = axis_y + 28
    d.rectangle([M, dc_y, W - M, dc_y + 36], fill=CARD, outline=RULE, width=1)
    df1 = font(SANS_B, 9)
    d.text((M + 8, dc_y + 3), "DATE CHECK — 4 STORIES CUT, 4 REASONS",
           font=df1, fill=RED)
    df2 = font(SANS, 9)
    for i, (title, reason) in enumerate(stories.CUT):
        cx = M + 8 + (i % 2) * (CW // 2)
        cy = dc_y + 15 + (i // 2) * 11
        d.text((cx, cy), title + ": ", font=df1, fill=INK)
        d.text((cx + text_w(df1, title + ": "), cy), reason, font=df2,
               fill=MUTED)

    # ---- footer
    fy = dc_y + 40
    d.line([M, fy, W - M, fy], fill=RULE, width=1)
    ff = font(SANS, 9)
    left = "THE WORLD LEDGER · 28 NOVEMBER 2026 · v1"
    d.text((M, fy + 5), left, font=ff, fill=MUTED)
    right = "36 STORIES · 10 SOURCES · ONE PAGE"
    d.text((W - M - text_w(ff, right), fy + 5), right, font=ff, fill=MUTED)
    sf2 = font(SANS, 8)
    src = stories.SOURCES_LINE
    d.text(((W - text_w(sf2, src)) / 2, fy + 15), src, font=sf2, fill=MUTED)
    return img


def main():
    img = render()
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    out_dir = env if env else "/output"
    if not os.path.isdir(out_dir):
        out_dir = os.getcwd()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    img.save(path, format="PNG")
    print("wrote %s (%dx%d, %d bytes)"
          % (path, img.width, img.height, os.path.getsize(path)))


if __name__ == "__main__":
    main()
