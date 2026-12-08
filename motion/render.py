#!/usr/bin/env python3
"""Animated architecture diagrams for LinkedIn posts.

    python3 render.py                    # render every spec in specs.json
    python3 render.py service-queue      # render one spec by name
    python3 render.py --keep-frames      # keep the PNG frames too

Each spec is a pure function of loop phase, so the first and last frame match
and the mp4 loops with no jump. Output: out/<name>.mp4 and out/<name>.png
(the still, for places that will not play video).
"""

import json
import os
import shutil
import subprocess
import sys
import tempfile

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.abspath(__file__))
W = H = 1080          # design units; the file is 1080x1080
SS = 2                # supersample factor, downsampled at the end
FPS = 30

FONT_DIRS = [
    "/usr/share/fonts/truetype/noto",
    "/usr/share/fonts/truetype/dejavu",
    "/usr/share/fonts",
    "/Library/Fonts",
    "/System/Library/Fonts",
]
FONT_FILES = {
    "bold": ["NotoSans-Bold.ttf", "DejaVuSans-Bold.ttf", "Arial Bold.ttf"],
    "semi": ["NotoSans-SemiBold.ttf", "NotoSans-Bold.ttf", "DejaVuSans-Bold.ttf"],
    "med": ["NotoSans-Medium.ttf", "NotoSans-Regular.ttf", "DejaVuSans.ttf"],
    "ar": ["NotoKufiArabic-Bold.ttf", "NotoSansArabic-Bold.ttf", "NotoNaskhArabic-Bold.ttf"],
    "ar_semi": ["NotoKufiArabic-SemiBold.ttf", "NotoKufiArabic-Bold.ttf", "NotoNaskhArabic-SemiBold.ttf"],
}

_font_cache = {}


def _find_font(kind):
    for name in FONT_FILES[kind]:
        for d in FONT_DIRS:
            p = os.path.join(d, name)
            if os.path.exists(p):
                return p
    raise SystemExit("no font found for %r; install Noto Sans and Noto Kufi Arabic" % kind)


def font(kind, size):
    key = (kind, size)
    if key not in _font_cache:
        _font_cache[key] = ImageFont.truetype(_find_font(kind), int(size * SS))
    return _font_cache[key]


# ---------------------------------------------------------------- palette


def hex_rgb(h):
    if not isinstance(h, str):
        return tuple(h)
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def mix(a, b, t):
    """Blend two colours, each either hex or an rgb tuple; t=0 gives a, t=1 gives b."""
    ca = hex_rgb(a) if isinstance(a, str) else a
    cb = hex_rgb(b) if isinstance(b, str) else b
    return tuple(int(round(ca[i] + (cb[i] - ca[i]) * t)) for i in range(3))


# ---------------------------------------------------------------- canvas


class Canvas:
    """Draws in design units, keeps everything at SS times that, downscales at the end."""

    def __init__(self, bg, ss=SS):
        self.ss = ss
        self.img = Image.new("RGBA", (W * ss, H * ss), hex_rgb(bg) + (255,))
        self.d = ImageDraw.Draw(self.img)

    def box(self, b):
        return [v * self.ss for v in b]

    def rrect(self, b, radius, fill=None, outline=None, width=1):
        self.d.rounded_rectangle(
            self.box(b), radius=radius * self.ss,
            fill=fill, outline=outline, width=int(width * self.ss) if outline else 0,
        )

    def rect(self, b, fill=None, outline=None, width=1):
        self.d.rectangle(self.box(b), fill=fill, outline=outline,
                         width=int(width * self.ss) if outline else 0)

    def line(self, pts, fill, width=2):
        self.d.line([(x * self.ss, y * self.ss) for x, y in pts],
                    fill=fill, width=max(1, int(width * self.ss)), joint="curve")

    def dashed(self, pts, fill, width=2, dash=14, gap=12, offset=0.0):
        """Straight-segment dashes along a polyline, offset in design units."""
        carry = 0.0
        period = dash + gap
        pos = offset % period
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            seg = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
            t = 0.0
            while t < seg:
                # position inside the dash cycle
                in_dash = pos < dash
                remaining = (dash - pos) if in_dash else (period - pos)
                step = min(remaining, seg - t)
                if in_dash:
                    a = (x0 + (x1 - x0) * t / seg, y0 + (y1 - y0) * t / seg)
                    b = (x0 + (x1 - x0) * (t + step) / seg, y0 + (y1 - y0) * (t + step) / seg)
                    self.line([a, b], fill=fill, width=width)
                t += step
                pos = (pos + step) % period
            carry += seg

    def ellipse(self, b, fill=None, outline=None, width=1):
        self.d.ellipse(self.box(b), fill=fill, outline=outline,
                       width=int(width * self.ss) if outline else 0)

    def arc(self, b, start, end, fill, width=2):
        self.d.arc(self.box(b), start=start, end=end, fill=fill,
                   width=max(1, int(width * self.ss)))

    def poly(self, pts, fill):
        self.d.polygon([(x * self.ss, y * self.ss) for x, y in pts], fill=fill)

    def text(self, xy, s, kind, size, fill, anchor="la", rtl=False):
        kw = {}
        if rtl:
            kw["direction"] = "rtl"
            kw["language"] = "ar"
        self.d.text((xy[0] * self.ss, xy[1] * self.ss), s, font=font(kind, size),
                    fill=fill, anchor=anchor, **kw)

    def tracked(self, xy, s, kind, size, fill, track=6, anchor="la"):
        """Letter-spaced text, for small eyebrow labels."""
        f = font(kind, size)
        widths = [self.d.textlength(ch, font=f) / self.ss for ch in s]
        total = sum(widths) + track * (len(s) - 1)
        if anchor == "ma":
            x = xy[0] - total / 2
        elif anchor == "ra":
            x = xy[0] - total
        else:
            x = xy[0]
        for ch, w in zip(s, widths):
            self.text((x, xy[1]), ch, kind, size, fill, anchor="la")
            x += w + track
        return total

    def layer(self):
        lay = Image.new("RGBA", self.img.size, (0, 0, 0, 0))
        return lay, ImageDraw.Draw(lay)

    def over(self, lay, alpha=1.0):
        if alpha < 1.0:
            a = lay.getchannel("A").point(lambda v: int(v * alpha))
            lay.putalpha(a)
        self.img = Image.alpha_composite(self.img, lay)
        self.d = ImageDraw.Draw(self.img)

    def out(self):
        return self.img.convert("RGB").resize((W, H), Image.LANCZOS)


# ---------------------------------------------------------------- motion helpers


def clamp(v, lo=0.0, hi=1.0):
    return max(lo, min(hi, v))


def smooth(t):
    t = clamp(t)
    return t * t * (3 - 2 * t)


def ramp(p, a, b):
    """0 before a, 1 after b, smooth between."""
    if b <= a:
        return 1.0 if p >= b else 0.0
    return smooth((p - a) / (b - a))


def pulse(p, start, up=0.05, down=0.22):
    """Rises at start, falls to zero by start+down; wraps cleanly."""
    if p < start:
        return 0.0
    d = p - start
    if d < up:
        return smooth(d / up)
    return 1.0 - smooth((d - up) / max(1e-6, down - up))


def piecewise(keys, p):
    """keys: [(phase, value), ...] sorted; linear between, eased at the ends."""
    if p <= keys[0][0]:
        return keys[0][1]
    for (pa, va), (pb, vb) in zip(keys, keys[1:]):
        if pa <= p <= pb:
            t = (p - pa) / max(1e-6, pb - pa)
            return va + (vb - va) * smooth(t)
    return keys[-1][1]


# ---------------------------------------------------------------- chrome


_bg_cache = {}
_sweep_cache = {}


def _sweep_blob(pal):
    """A soft light pass, built once, pasted at a moving offset each frame."""
    key = pal["accent2"]
    if key not in _sweep_cache:
        bw, bh = 900, 1400
        blob = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
        bd = ImageDraw.Draw(blob)
        for i in range(30, 0, -1):
            r = i * 14
            a = int(1.4 * (30 - i) + 2)
            bd.ellipse([bw / 2 - r, bh / 2 - r * 1.5, bw / 2 + r, bh / 2 + r * 1.5],
                       fill=hex_rgb(pal["accent2"]) + (a,))
        _sweep_cache[key] = blob
    return _sweep_cache[key]


def background(cv, pal, p):
    """Navy field, a faint dot grid, a slow light sweep. Same every loop."""
    key = (pal["bg"], pal["bg_grid"])
    if key not in _bg_cache:
        base = Image.new("RGBA", (W * SS, H * SS), hex_rgb(pal["bg"]) + (255,))
        bd = ImageDraw.Draw(base)
        step = 36
        for gx in range(step, W, step):
            for gy in range(step, H, step):
                bd.rectangle([gx * SS, gy * SS, (gx + 2) * SS, (gy + 2) * SS],
                             fill=hex_rgb(pal["bg_grid"]))
        _bg_cache[key] = base
    cv.img = _bg_cache[key].copy()
    blob = _sweep_blob(pal)
    half = blob.width / (2 * SS)
    x = -half + (W + 2 * half) * p
    dx = int(x * SS - blob.width / 2)
    dy = int(H * 0.45 * SS - blob.height / 2)
    cv.img.paste(blob, (dx, dy), blob)
    cv.d = ImageDraw.Draw(cv.img)


def header(cv, pal, spec, p):
    rtl = spec.get("lang") == "ar"
    kind = "ar" if rtl else "bold"
    x = W - 96 if rtl else 96
    anchor = "ra" if rtl else "la"
    if rtl:
        cv.text((x, 100), spec.get("eyebrow", ""), "ar_semi", 24,
                hex_rgb(pal["accent"]), anchor=anchor, rtl=True)
    else:
        cv.tracked((x, 96), spec.get("eyebrow", "").upper(), "semi", 22,
                   hex_rgb(pal["accent"]), track=5, anchor=anchor)
    cv.text((x, 140), spec.get("title", ""), kind, 64, hex_rgb(pal["ink"]), anchor=anchor, rtl=rtl)
    if spec.get("subtitle"):
        cv.text((x, 224), spec["subtitle"], "ar_semi" if rtl else "med", 34,
                hex_rgb(pal["ink_dim"]), anchor=anchor, rtl=rtl)


def footer(cv, pal, spec):
    rtl = spec.get("lang") == "ar"
    if not spec.get("footer"):
        return
    x = W - 96 if rtl else 96
    anchor = "ra" if rtl else "la"
    cv.text((x, H - 88), spec["footer"], "ar_semi" if rtl else "med", 26,
            hex_rgb(pal["ink_dim"]), anchor=anchor, rtl=rtl)


def notes_block(cv, pal, spec, y0=880):
    """Two or three short lines at the foot of the frame, so the composition is not top-heavy."""
    items = spec.get("notes") or []
    rtl = spec.get("lang") == "ar"
    for i, item in enumerate(items[:3]):
        y = y0 + i * 46
        if rtl:
            cv.rect([W - 104, y - 9, W - 96, y - 1], fill=hex_rgb(pal["accent"]))
            cv.text((W - 122, y - 5), item, "ar_semi" if rtl else "med", 28,
                    hex_rgb(pal["ink_dim"]), anchor="rm", rtl=rtl)
        else:
            cv.rect([96, y - 9, 104, y - 1], fill=hex_rgb(pal["accent"]))
            cv.text((122, y - 5), item, "med", 28, hex_rgb(pal["ink_dim"]), anchor="lm")


def dot(cv, pal, x, y, r, colour, alpha=1.0):
    lay, ld = cv.layer()
    for k, a in ((3.0, 10), (1.9, 22), (1.3, 44)):
        rr = r * k
        ld.ellipse([(x - rr) * SS, (y - rr) * SS, (x + rr) * SS, (y + rr) * SS],
                   fill=hex_rgb(colour) + (int(a * alpha),))
    cv.over(lay)
    cv.ellipse([x - r, y - r, x + r, y + r], fill=hex_rgb(colour))


def arrowhead(cv, pal, tip, direction, size, colour):
    dx, dy = direction
    n = (dx * dx + dy * dy) ** 0.5 or 1
    dx, dy = dx / n, dy / n
    px, py = -dy, dx
    cv.poly([
        (tip[0], tip[1]),
        (tip[0] - dx * size + px * size * 0.6, tip[1] - dy * size + py * size * 0.6),
        (tip[0] - dx * size - px * size * 0.6, tip[1] - dy * size - py * size * 0.6),
    ], fill=hex_rgb(colour))


# ---------------------------------------------------------------- variant 1: pipeline


def v1(cv, pal, spec, p):
    background(cv, pal, p)
    header(cv, pal, spec, p)
    footer(cv, pal, spec)
    rtl = spec.get("lang") == "ar"
    notes_block(cv, pal, spec)
    nodes = spec["nodes"]
    n = len(nodes)
    y = 600
    h = 124
    bw = 208
    gap = (W - 2 * 96 - n * bw) / (n - 1)
    cx = [96 + bw / 2 + i * (bw + gap) for i in range(n)]
    if rtl:
        cx = [W - x for x in cx]
    arrive = [0.10, 0.34, 0.58, 0.82][:n]

    # connectors, marching dashes; direction follows the reading order
    for i in range(n - 1):
        d = 1 if cx[i + 1] > cx[i] else -1
        a = cx[i] + d * (bw / 2 + 6)
        b = cx[i + 1] - d * (bw / 2 + 12)
        cv.line([(a, y), (b, y)], fill=hex_rgb(pal["line"]), width=3)
        cv.dashed([(a, y), (b, y)], fill=hex_rgb(pal["accent2"]), width=3,
                  dash=16, gap=14, offset=(p * 240) % 30)
        arrowhead(cv, pal, (b, y), (d, 0), 14, pal["line"])

    lit = [pulse(p, a, 0.05, 0.24) for a in arrive]

    for i, node in enumerate(nodes):
        kind = node.get("kind", "box")
        box = [cx[i] - bw / 2, y - h / 2, cx[i] + bw / 2, y + h / 2]
        fill = mix(pal["panel"], pal["accent"], 0.15 * lit[i])
        edge = mix(pal["line"], pal["accent"], lit[i])
        if kind == "queue":
            # three stacked bars inside the box
            depth = piecewise([(0.0, 0.0), (0.34, 0.0), (0.50, 3.0),
                               (0.58, 3.0), (0.72, 0.0), (1.0, 0.0)], p)
            cv.rrect(box, 22, fill=fill, outline=edge, width=2)
            for b in range(3):
                by = y - 34 + b * 26
                frac = clamp(depth - b)
                bar = mix(pal["panel"], pal["accent"], 0.15 + 0.85 * frac)
                cv.rrect([cx[i] - 52, by - 7, cx[i] + 52, by + 7], 7,
                         fill=bar if frac > 0.02 else hex_rgb(pal["line"]))
            cv.text((cx[i], y + h / 2 + 30), node["label"], "ar_semi" if rtl else "semi", 28,
                    hex_rgb(pal["ink"]), anchor="mm", rtl=rtl)
        else:
            cv.rrect(box, 22, fill=fill, outline=edge, width=2)
            cv.text((cx[i], y + 2), node["label"], "ar" if rtl else "bold", 40,
                    hex_rgb(pal["ink"]), anchor="mm", rtl=rtl)

    # the packet
    keys = [(0.00, cx[0]), (arrive[0], cx[0])]
    for i in range(1, n):
        keys.append((arrive[i - 1] + 0.06, cx[i - 1]))
        keys.append((arrive[i], cx[i]))
    keys.append((0.98, cx[-1]))
    px = piecewise(keys, p)
    alpha = ramp(p, 0.00, 0.06) * (1 - ramp(p, 0.86, 0.97))
    if alpha > 0.01:
        dot(cv, pal, px, y, 15, pal["accent"], alpha)

    # retry arc over the worker
    if n >= 3:
        prog = ramp(p, 0.58, 0.72)
        fade = 1 - ramp(p, 0.80, 0.92)
        if prog > 0.02 and fade > 0.02:
            x0, x1 = cx[2] - 46, cx[2] + 46
            top = y - h / 2 - 54
            lay, ld = cv.layer()
            ld.arc([x0 * SS, (top - 26) * SS, x1 * SS, (y - h / 2 + 26) * SS],
                   start=200, end=200 + 140 * prog,
                   fill=hex_rgb(pal["accent_soft"]) + (int(255 * fade),), width=int(3 * SS))
            cv.over(lay)
            if prog > 0.9:
                arrowhead(cv, pal, (x1 - 6, y - h / 2 - 4), (0.4, 1), 12, pal["accent_soft"])
            cv.text((cx[2], top - 34), spec.get("retry_label", "retry"), "ar_semi" if rtl else "semi",
                    24, hex_rgb(pal["accent_soft"]), anchor="mm", rtl=rtl)


# ---------------------------------------------------------------- variant 2: before / after


def v2(cv, pal, spec, p):
    """The same four components, tangled then layered: the change is the animation."""
    background(cv, pal, p)
    header(cv, pal, spec, p)
    notes_block(cv, pal, spec)
    labels = spec["nodes"]
    n = len(labels)
    morph = ramp(p, 0.30, 0.50) - ramp(p, 0.86, 1.00)
    scatter = spec.get("scatter") or [(0.16, 0.26), (0.80, 0.20), (0.24, 0.74), (0.74, 0.80)]
    col_x = W / 2
    col_top = 400
    col_step = 118
    w, h = 320, 88

    pos = []
    for i in range(n):
        sx = 200 + (W - 400) * scatter[i % len(scatter)][0]
        sy = 390 + 400 * scatter[i % len(scatter)][1]
        ax = col_x
        ay = col_top + i * col_step
        pos.append((sx + (ax - sx) * morph, sy + (ay - sy) * morph))

    # every pair talks: the tangle
    lay, ld = cv.layer()
    tangle = ImageDraw.Draw(lay)
    for i in range(n):
        for j in range(i + 1, n):
            tangle.line([(pos[i][0] * SS, pos[i][1] * SS), (pos[j][0] * SS, pos[j][1] * SS)],
                        fill=hex_rgb(pal["line"]) + (255,), width=int(3 * SS))
    cv.over(lay, 1 - morph)

    # one owner per layer: the chain
    if morph > 0.01:
        lay, ld = cv.layer()
        chain = ImageDraw.Draw(lay)
        for i in range(n - 1):
            a = (pos[i][0], pos[i][1] + h / 2)
            b = (pos[i + 1][0], pos[i + 1][1] - h / 2)
            chain.line([(a[0] * SS, a[1] * SS), (b[0] * SS, b[1] * SS)],
                       fill=hex_rgb(pal["accent2"]) + (255,), width=int(3 * SS))
            chain.polygon([(b[0] * SS, (b[1] - 2) * SS),
                           ((b[0] - 8) * SS, (b[1] - 16) * SS),
                           ((b[0] + 8) * SS, (b[1] - 16) * SS)],
                          fill=hex_rgb(pal["accent2"]) + (255,))
        cv.over(lay, morph)

    for i, lab in enumerate(labels):
        x, y = pos[i]
        edge = mix(pal["line"], pal["accent"], morph)
        fill = mix(pal["panel"], pal["accent"], 0.10 * morph)
        cv.rrect([x - w / 2, y - h / 2, x + w / 2, y + h / 2], 16, fill=fill, outline=edge, width=2)
        cv.text((x, y + 1), lab, "semi", 34, hex_rgb(pal["ink"]), anchor="mm")

    # state chip, crossfading with the morph
    chip = [96, 300, 246, 348]
    for text, a in ((spec.get("before_title", "BEFORE"), 1 - morph),
                    (spec.get("after_title", "AFTER"), morph)):
        if a <= 0.02:
            continue
        lay, ld = cv.layer()
        sub = Canvas(pal["bg"])
        sub.img = lay
        sub.d = ld
        sub.rrect(chip, 10, fill=hex_rgb(pal["panel"]), outline=hex_rgb(pal["accent"]), width=2)
        sub.tracked(((chip[0] + chip[2]) / 2, chip[1] + 16), text, "semi", 20,
                    hex_rgb(pal["accent"]), track=4, anchor="ma")
        cv.over(sub.img, a)

    # caption, next to the chip, crossfading with the morph
    for text, a in ((spec.get("before_caption", ""), 1 - morph),
                    (spec.get("after_caption", ""), morph)):
        if not text or a <= 0.02:
            continue
        lay, ld = cv.layer()
        ld.text((272 * SS, 325 * SS), text, font=font("med", 30),
                fill=hex_rgb(pal["ink_dim"]) + (255,), anchor="lm")
        cv.over(lay, a)


# ---------------------------------------------------------------- variant 3: stack


def v3(cv, pal, spec, p):
    background(cv, pal, p)
    header(cv, pal, spec, p)
    notes_block(cv, pal, spec)
    footer(cv, pal, spec)
    rtl = spec.get("lang") == "ar"
    layers = spec["layers"]
    n = len(layers)
    h = 104
    gap = 26
    top = 340
    left, right = 200, 880
    cys = [top + i * (h + gap) + h / 2 for i in range(n)]

    down = piecewise([(0.00, top - 40), (0.42, cys[-1] + 20), (0.50, cys[-1] + 20),
                      (0.90, top - 40), (1.00, top - 40)], p)
    up = piecewise([(0.00, cys[-1] + 20), (0.05, cys[-1] + 20), (0.48, top - 40),
                    (0.60, top - 40), (0.95, cys[-1] + 20), (1.00, cys[-1] + 20)], p)

    lit = []
    for cy in cys:
        d = abs(down - cy)
        lit.append(max(0.0, 1 - d / 90))

    # guide lines first, so they only read in the gaps between slabs
    xd, xu = left + 26, right - 26
    cv.line([(xd, top - 30), (xd, cys[-1] + 20)], fill=hex_rgb(pal["line"]), width=2)
    cv.line([(xu, cys[-1] + 20), (xu, top - 30)], fill=hex_rgb(pal["line"]), width=2)

    # shadows and slabs
    for i in range(n):
        y = top + i * (h + gap)
        lay, ld = cv.layer()
        ld.rounded_rectangle([left * SS, (y + 10) * SS, right * SS, (y + h + 10) * SS],
                             radius=18 * SS, fill=(0, 0, 0, 55))
        cv.over(lay)

    for i in range(n):
        y = top + i * (h + gap)
        fill = mix(pal["panel"], pal["accent"], 0.20 * lit[i])
        edge = mix(pal["line"], pal["accent"], lit[i])
        cv.rrect([left, y, right, y + h], 18, fill=fill, outline=edge, width=2)
        cv.line([(left + 18, y + 1), (right - 18, y + 1)], fill=mix(pal["panel"], pal["ink"], 0.10), width=1)
        cv.text((left + 70, y + h / 2 + 1), layers[i], "ar" if rtl else "semi", 38,
                hex_rgb(pal["ink"]), anchor="lm", rtl=rtl)
        note = (spec.get("layer_notes") or [None] * n)[i]
        if note:
            cv.text((right - 70, y + h / 2 + 1), note, "med", 24,
                    hex_rgb(pal["ink_dim"]), anchor="rm", rtl=rtl)

    # write down, ack up
    if spec.get("down_label"):
        cv.text((xd + 12, top - 46), spec["down_label"], "semi", 22, hex_rgb(pal["accent"]), anchor="lb")
    if spec.get("up_label"):
        cv.text((xu - 12, top - 46), spec["up_label"], "semi", 22, hex_rgb(pal["accent2"]), anchor="rb")

    a_down = ramp(p, 0.00, 0.04) * (1 - ramp(p, 0.88, 0.96))
    if a_down > 0.02:
        dot(cv, pal, xd, down, 12, pal["accent"], a_down)
    a_up = ramp(p, 0.06, 0.10) * (1 - ramp(p, 0.90, 0.98))
    if a_up > 0.02:
        dot(cv, pal, xu, up, 12, pal["accent2"], a_up)


# ---------------------------------------------------------------- variant 4: outbox


def v4(cv, pal, spec, p):
    """A row and the intent to announce it, committed together, published by someone else."""
    background(cv, pal, p)
    header(cv, pal, spec, p)
    notes_block(cv, pal, spec)

    fill = ramp(p, 0.10, 0.16) * (1 - ramp(p, 0.90, 0.97))
    dead = ramp(p, 0.26, 0.32) * (1 - ramp(p, 0.86, 0.94))
    tx_flash = pulse(p, 0.10, 0.06, 0.22)
    poller_lit = pulse(p, 0.40, 0.05, 0.26)
    broker_lit = pulse(p, 0.60, 0.05, 0.26)
    sent = ramp(p, 0.70, 0.74) * (1 - ramp(p, 0.90, 0.97))
    a_write = ramp(p, 0.06, 0.09) * (1 - ramp(p, 0.16, 0.22))
    a_read = ramp(p, 0.42, 0.45) * (1 - ramp(p, 0.52, 0.58))
    a_pub = ramp(p, 0.52, 0.55) * (1 - ramp(p, 0.62, 0.68))
    a_mark = ramp(p, 0.62, 0.65) * (1 - ramp(p, 0.72, 0.78))

    # geometry
    svc = [56, 424, 246, 524]
    panel = [320, 340, 680, 636]
    rows_box = [[340, 394, 660, 464], [340, 484, 660, 554]]
    tx = [330, 380, 670, 568]
    poller = [800, 469, 1020, 569]
    broker = [800, 630, 1020, 730]

    # the store
    cv.rrect(panel, 24, fill=hex_rgb(pal["panel"]), outline=hex_rgb(pal["line"]), width=2)
    cv.text((panel[0] + 24, panel[3] - 26), spec.get("store", "DB"), "semi", 24,
            hex_rgb(pal["ink_dim"]), anchor="lm")

    # one transaction around both rows
    edge = mix(pal["line"], pal["accent"], 0.35 + 0.65 * tx_flash)
    for a, b in (((tx[0], tx[1]), (tx[2], tx[1])), ((tx[2], tx[1]), (tx[2], tx[3])),
                 ((tx[2], tx[3]), (tx[0], tx[3])), ((tx[0], tx[3]), (tx[0], tx[1]))):
        cv.dashed([a, b], fill=hex_rgb(edge), width=2, dash=12, gap=9)
    cv.text((tx[2], tx[1] - 20), spec.get("tx_label", "one transaction"), "semi", 24,
            hex_rgb(mix(pal["ink_dim"], pal["accent"], tx_flash)), anchor="rb")

    # the two rows
    for i, box in enumerate(rows_box):
        on = fill
        cv.rrect(box, 14, fill=mix(pal["panel"], pal["accent"], 0.14 * on),
                 outline=mix(pal["line"], pal["accent"], 0.8 * on), width=2)
        cv.text((box[0] + 24, (box[1] + box[3]) / 2), spec["rows"][i], "semi", 30,
                hex_rgb(mix(pal["ink_dim"], pal["ink"], on)), anchor="lm")

    # status chip on the outbox row: unsent, then sent
    if fill > 0.05:
        box = rows_box[1]
        chip = [box[2] - 124, (box[1] + box[3]) / 2 - 17, box[2] - 20, (box[1] + box[3]) / 2 + 17]
        colour = mix(pal["accent"], pal["accent2"], sent)
        label = spec.get("sent", "sent") if sent > 0.5 else spec.get("unsent", "unsent")
        cv.rrect(chip, 9, fill=hex_rgb(colour))
        cv.text(((chip[0] + chip[2]) / 2, (chip[1] + chip[3]) / 2 + 1), label, "semi", 24,
                hex_rgb(pal["bg"]), anchor="mm")

    # arrows: solid cyan reads, dashed orange writes back
    def arrow(a, b, colour, width=3, dashed=False):
        if dashed:
            cv.dashed([a, b], fill=hex_rgb(colour), width=width, dash=12, gap=9)
        else:
            cv.line([a, b], fill=hex_rgb(colour), width=width)
        dx = 1 if b[0] > a[0] else (-1 if b[0] < a[0] else 0)
        dy = 1 if b[1] > a[1] else (-1 if b[1] < a[1] else 0)
        arrowhead(cv, pal, (b[0] - 3 * dx, b[1] - 3 * dy), (dx, dy), 13, colour)

    arrow((svc[2] + 4, 474), (panel[0] - 6, 474), mix(pal["line"], pal["accent"], a_write))
    arrow((rows_box[1][2] + 6, 510), (poller[0] - 6, 510), mix(pal["line"], pal["accent2"], a_read))
    arrow((910, poller[3] + 4), (910, broker[1] - 4), mix(pal["line"], pal["accent2"], a_pub))
    arrow((poller[0] - 6, 540), (rows_box[1][2] + 6, 540), mix(pal["line"], pal["accent"], a_mark),
          dashed=True)

    # the three processes
    for box, label, lit, dimmed in ((svc, spec.get("service", "Service"), a_write, dead),
                                    (poller, spec.get("poller", "Poller"), poller_lit, 0.0),
                                    (broker, spec.get("broker", "Broker"), broker_lit, 0.0)):
        f = mix(pal["panel"], pal["bg"], 0.55 * dimmed)
        f = mix(f, pal["accent"], 0.16 * lit)
        e = mix(pal["line"], pal["accent"], max(lit, 0.0))
        e = mix(e, pal["ink_dim"], 0.7 * dimmed)
        cv.rrect(box, 18, fill=f, outline=e, width=2)
        cv.text(((box[0] + box[2]) / 2, (box[1] + box[3]) / 2 + 1), label, "semi", 34,
                hex_rgb(mix(pal["ink"], pal["ink_dim"], 0.55 * dimmed)), anchor="mm")

    # the process that died after the commit, and the row that survived it
    if dead > 0.02:
        cx, cy = svc[2] - 8, svc[1] + 8
        cv.ellipse([cx - 17, cy - 17, cx + 17, cy + 17], fill=hex_rgb(pal["panel"]),
                   outline=hex_rgb(pal["ink_dim"]), width=2)
        cv.line([(cx - 7, cy - 7), (cx + 7, cy + 7)], fill=hex_rgb(pal["ink_dim"]), width=3)
        cv.line([(cx - 7, cy + 7), (cx + 7, cy - 7)], fill=hex_rgb(pal["ink_dim"]), width=3)
        cv.text((svc[0], svc[3] + 34), spec.get("dead_label", "process dies"), "semi", 24,
                hex_rgb(pal["ink_dim"]), anchor="lm")

    # the packet on each leg, driven by phase
    legs = ((((svc[2], 474), (panel[0], 474)), (0.06, 0.16), pal["accent"]),
            (((rows_box[1][2], 510), (poller[0], 510)), (0.42, 0.52), pal["accent2"]),
            (((910, poller[3]), (910, broker[1])), (0.52, 0.62), pal["accent2"]),
            (((poller[0], 540), (rows_box[1][2], 540)), (0.62, 0.72), pal["accent"]))
    for (a, b), (t0, t1), colour in legs:
        if t0 <= p <= t1:
            f = smooth((p - t0) / (t1 - t0))
            dot(cv, pal, a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f, 11, colour, 1.0)


VARIANTS = {"service-queue": v1, "refactor": v2, "stack": v3, "outbox": v4}


# ---------------------------------------------------------------- main


def render(name, spec, out_dir, keep_frames=False):
    variant = spec.get("variant", name)
    if variant not in VARIANTS:
        raise SystemExit("unknown variant %r (have %s)" % (variant, ", ".join(VARIANTS)))
    draw = VARIANTS[variant]
    pal = json.load(open(os.path.join(ROOT, "palette.json")))
    pal.update(spec.get("palette", {}))
    dur = float(spec.get("duration", 4.0))
    n_frames = int(round(dur * FPS))
    tmp = tempfile.mkdtemp(prefix="motion-")
    try:
        for i in range(n_frames):
            cv = Canvas(pal["bg"])
            draw(cv, pal, spec, i / n_frames)
            cv.out().save(os.path.join(tmp, "%04d.png" % i), optimize=False)
        mp4 = os.path.join(out_dir, "%s.mp4" % name)
        subprocess.run([
            "ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS),
            "-i", os.path.join(tmp, "%04d.png"),
            "-c:v", "libx264", "-profile:v", "high", "-pix_fmt", "yuv420p",
            "-crf", "20", "-preset", "medium", "-threads", "0", "-movflags", "+faststart", "-an", mp4,
        ], check=True)
        poster_phase = float(spec.get("poster", 0.5))
        cv = Canvas(pal["bg"])
        draw(cv, pal, spec, poster_phase)
        png = os.path.join(out_dir, "%s.png" % name)
        cv.out().save(png)
        if keep_frames:
            keep = os.path.join(out_dir, "frames-%s" % name)
            shutil.rmtree(keep, ignore_errors=True)
            shutil.copytree(tmp, keep)
        return mp4, png
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main(argv):
    keep = "--keep-frames" in argv
    names = [a for a in argv if not a.startswith("-")]
    specs = json.load(open(os.path.join(ROOT, "specs.json")))
    out_dir = os.path.join(ROOT, "out")
    os.makedirs(out_dir, exist_ok=True)
    todo = names or list(specs.keys())
    for name in todo:
        if name not in specs:
            raise SystemExit("no spec %r in specs.json" % name)
        mp4, png = render(name, specs[name], out_dir, keep)
        print("%-16s %s  %6.0f KB   %s  %6.0f KB" % (
            name, mp4, os.path.getsize(mp4) / 1024, png, os.path.getsize(png) / 1024))


if __name__ == "__main__":
    main(sys.argv[1:])
