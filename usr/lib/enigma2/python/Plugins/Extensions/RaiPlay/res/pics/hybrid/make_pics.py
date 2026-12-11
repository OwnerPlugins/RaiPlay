"""Generate the RaiPlay hybrid skin graphics for HD / FHD / WQHD.

All geometry is on the 1920x1080 grid and scaled with the same rounding
used by HybridSkin.px(), so baked frames line up with the widgets.
usage: python3 make_pics.py <plugin_dir>
"""
import math
import os
import sys

import cairocffi as cairo

OUT = os.path.join(sys.argv[1], "res/pics/hybrid")
RES = {"hd": 1280, "fhd": 1920, "wqhd": 2560}

# palette
BG_TOP = (0.027, 0.043, 0.094)       # #070b18
BG_BOT = (0.047, 0.071, 0.157)       # #0c1228
ACCENT = (0.000, 0.522, 1.000)       # #0085ff
ACCENT2 = (0.000, 0.769, 1.000)      # #00c4ff
PANEL = (1, 1, 1, 0.045)
BORDER = (1, 1, 1, 0.10)

# layout (1920 grid) - keep in sync with res/skins/hybrid/*.xml
LEFT = (60, 150, 1120, 800)
RIGHT = (1210, 150, 650, 800)
TV = (1240, 180, 590, 332)
POSTER = (1240, 540, 590, 380)
SEP = (90, 222, 1060, 2)
SEP2 = (90, 892, 1060, 2)
FOOT_Y = 970
CHIPS = [(1400, 1003, 120, 44), (1540, 1003, 120, 44), (1680, 1003, 120, 44)]
LIST_W, ITEM_H = 1060, 54


def rrect(ctx, x, y, w, h, r):
    r = min(r, w / 2.0, h / 2.0)
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    ctx.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    ctx.close_path()


def surface(w, h):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    return s, cairo.Context(s)


def panel(ctx, k, box, radius=26, fill=PANEL, border=BORDER):
    x, y, w, h = [v * k for v in box]
    rrect(ctx, x, y, w, h, radius * k)
    g = cairo.LinearGradient(0, y, 0, y + h)
    g.add_color_stop_rgba(0, 1, 1, 1, fill[3] * 1.6)
    g.add_color_stop_rgba(1, 1, 1, 1, fill[3] * 0.6)
    ctx.set_source(g)
    ctx.fill_preserve()
    ctx.set_line_width(max(1, 1.5 * k))
    ctx.set_source_rgba(*border)
    ctx.stroke()


def glow(ctx, cx, cy, r, rgb, a):
    g = cairo.RadialGradient(cx, cy, 0, cx, cy, r)
    g.add_color_stop_rgba(0, rgb[0], rgb[1], rgb[2], a)
    g.add_color_stop_rgba(1, rgb[0], rgb[1], rgb[2], 0)
    ctx.set_source(g)
    ctx.paint()


def background(W):
    k = W / 1920.0
    H = int(round(1080 * k))
    s, ctx = surface(W, H)
    g = cairo.LinearGradient(0, 0, W * 0.3, H)
    g.add_color_stop_rgb(0, *BG_TOP)
    g.add_color_stop_rgb(1, *BG_BOT)
    ctx.set_source(g)
    ctx.paint()
    glow(ctx, 260 * k, -120 * k, 900 * k, ACCENT, 0.30)
    glow(ctx, 1800 * k, 1150 * k, 800 * k, (0.35, 0.15, 0.85), 0.16)
    glow(ctx, 1500 * k, 300 * k, 600 * k, ACCENT2, 0.06)

    # diagonal light streaks
    ctx.save()
    for i, a in enumerate((0.035, 0.025, 0.02)):
        ctx.set_source_rgba(1, 1, 1, a)
        x0 = (900 + i * 170) * k
        ctx.move_to(x0, 0)
        ctx.line_to(x0 + 90 * k, 0)
        ctx.line_to(x0 - 520 * k, H)
        ctx.line_to(x0 - 610 * k, H)
        ctx.close_path()
        ctx.fill()
    ctx.restore()

    # header accent line
    g = cairo.LinearGradient(60 * k, 0, 1860 * k, 0)
    g.add_color_stop_rgba(0, *ACCENT, 1)
    g.add_color_stop_rgba(0.45, *ACCENT2, 0.6)
    g.add_color_stop_rgba(1, *ACCENT2, 0)
    ctx.set_source(g)
    ctx.rectangle(60 * k, 126 * k, 1800 * k, max(1, 3 * k))
    ctx.fill()

    panel(ctx, k, LEFT)
    panel(ctx, k, RIGHT)

    # separators inside left panel (under status line, above hint line)
    for box in (SEP, SEP2):
        x, y, w, h = [v * k for v in box]
        g = cairo.LinearGradient(x, 0, x + w, 0)
        g.add_color_stop_rgba(0, 1, 1, 1, 0.18)
        g.add_color_stop_rgba(1, 1, 1, 1, 0.0)
        ctx.set_source(g)
        ctx.rectangle(x, y, w, max(1, h * k))
        ctx.fill()

    # tv + poster frames
    for box in (TV, POSTER):
        x, y, w, h = [v * k for v in box]
        rrect(ctx, x - 4 * k, y - 4 * k, w + 8 * k, h + 8 * k, 14 * k)
        ctx.set_source_rgba(0, 0, 0, 0.55)
        ctx.fill_preserve()
        ctx.set_source_rgba(1, 1, 1, 0.12)
        ctx.set_line_width(max(1, 1.5 * k))
        ctx.stroke()
    # tv area must be fully transparent so the Pig shows through
    x, y, w, h = [v * k for v in TV]
    ctx.set_operator(cairo.OPERATOR_CLEAR)
    ctx.rectangle(x, y, w, h)
    ctx.fill()
    ctx.set_operator(cairo.OPERATOR_OVER)

    # footer
    ctx.rectangle(0, FOOT_Y * k, W, H - FOOT_Y * k)
    g = cairo.LinearGradient(0, FOOT_Y * k, 0, H)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.35)
    g.add_color_stop_rgba(1, 0, 0, 0, 0.65)
    ctx.set_source(g)
    ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.08)
    ctx.rectangle(0, FOOT_Y * k, W, max(1, 1 * k))
    ctx.fill()

    # key chips (OK / EXIT / INFO): text is an eLabel in the skin
    return s


def chip(W):
    k = W / 1920.0
    w, h = int(round(100 * k)), int(round(44 * k))
    s, ctx = surface(w, h)
    p = 1.0 * k
    rrect(ctx, p, p, w - 2 * p, h - 2 * p, 10 * k)
    ctx.set_source_rgba(1, 1, 1, 0.10)
    ctx.fill_preserve()
    ctx.set_source_rgba(1, 1, 1, 0.22)
    ctx.set_line_width(max(1, 1.2 * k))
    ctx.stroke()
    return s


def selection(W):
    k = W / 1920.0
    w, h = int(round(LIST_W * k)), int(round(ITEM_H * k))
    s, ctx = surface(w, h)
    pad = 2 * k
    rrect(ctx, pad, pad, w - 2 * pad, h - 2 * pad, 10 * k)
    g = cairo.LinearGradient(0, 0, w, 0)
    g.add_color_stop_rgba(0, *ACCENT, 0.95)
    g.add_color_stop_rgba(0.7, *ACCENT2, 0.55)
    g.add_color_stop_rgba(1, *ACCENT2, 0.15)
    ctx.set_source(g)
    ctx.fill()
    # left marker
    rrect(ctx, pad, pad, 6 * k, h - 2 * pad, 3 * k)
    ctx.set_source_rgba(1, 1, 1, 0.95)
    ctx.fill()
    return s


def icon(W, kind):
    k = W / 1920.0
    n = int(round(30 * k))
    s, ctx = surface(n, n)
    ctx.scale(n / 30.0, n / 30.0)
    if kind == "bullet":
        ctx.arc(15, 15, 11, 0, 2 * math.pi)
        ctx.set_source_rgba(*ACCENT2, 0.22)
        ctx.fill_preserve()
        ctx.set_source_rgba(*ACCENT2, 0.9)
        ctx.set_line_width(1.6)
        ctx.stroke()
        ctx.move_to(12.5, 10)
        ctx.line_to(20, 15)
        ctx.line_to(12.5, 20)
        ctx.close_path()
        ctx.set_source_rgba(1, 1, 1, 0.95)
        ctx.fill()
    elif kind in ("check_on", "check_off"):
        rrect(ctx, 3, 3, 24, 24, 6)
        if kind == "check_on":
            g = cairo.LinearGradient(0, 3, 0, 27)
            g.add_color_stop_rgb(0, *ACCENT2)
            g.add_color_stop_rgb(1, *ACCENT)
            ctx.set_source(g)
            ctx.fill()
            ctx.move_to(8.5, 15.5)
            ctx.line_to(13, 20)
            ctx.line_to(22, 10)
            ctx.set_source_rgb(1, 1, 1)
            ctx.set_line_width(3)
            ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.set_line_join(cairo.LINE_JOIN_ROUND)
            ctx.stroke()
        else:
            ctx.set_source_rgba(1, 1, 1, 0.06)
            ctx.fill_preserve()
            ctx.set_source_rgba(1, 1, 1, 0.55)
            ctx.set_line_width(2)
            ctx.stroke()
    return s


DOTS = {"red": (0.94, 0.20, 0.24), "green": (0.18, 0.80, 0.38),
        "yellow": (1.0, 0.78, 0.10), "blue": (0.15, 0.50, 1.0)}


def dot(W, rgb):
    k = W / 1920.0
    n = int(round(24 * k))
    s, ctx = surface(n, n)
    ctx.scale(n / 24.0, n / 24.0)
    glow(ctx, 12, 12, 12, rgb, 0.45)
    ctx.arc(12, 12, 7, 0, 2 * math.pi)
    ctx.set_source_rgb(*rgb)
    ctx.fill()
    ctx.arc(10, 10, 2.5, 0, 2 * math.pi)
    ctx.set_source_rgba(1, 1, 1, 0.45)
    ctx.fill()
    return s


if __name__ == "__main__":
    for name, W in RES.items():
        d = os.path.join(OUT, name)
        os.makedirs(d, exist_ok=True)
        background(W).write_to_png(os.path.join(d, "bg.png"))
        chip(W).write_to_png(os.path.join(d, "chip.png"))
        selection(W).write_to_png(os.path.join(d, "sel.png"))
        for kind in ("bullet", "check_on", "check_off"):
            icon(W, kind).write_to_png(os.path.join(d, kind + ".png"))
        for c, rgb in DOTS.items():
            dot(W, rgb).write_to_png(os.path.join(d, "dot_%s.png" % c))
        print(name, "ok")
