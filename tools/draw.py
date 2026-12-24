#!/usr/bin/env python3
"""Draws the cartoons and numerals in assets/ as SVG, in a dark and a light version.

Usage: INTER_DIR=/path/to/inter/otf python3 tools/draw.py assets

Needs: pip install fonttools uharfbuzz, and the static Inter .otf files (rsms.me/inter).
The fonts are only needed to redraw. Text in the drawings is stored as outlines, so the
finished SVGs depend on nothing: no scripts, no external files, no fonts.

Each element's resting style is a complete still picture. Animation only moves things away
from it and back, so a viewer that skips animation still sees a finished drawing.
"""
import base64
import math
import sys
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

import os

# Inter (SIL Open Font License). Point INTER_DIR at a folder holding the static .otf files.
FONT_DIR = Path(os.environ.get("INTER_DIR", "/usr/share/fonts/opentype/inter"))

DARK = dict(
    name="dark", bg="#0F1116", screen="#0A0C10", line="#2B3632", line2="#3A4944",
    ink="#E6EBEF", muted="#8D98AA", faint="#5B6676", green="#3CBF78", soft="#84D6A6",
    amber="#DEB04A", red="#F07676", dot="#34413C", onaccent="#0F1116",
)
LIGHT = dict(
    name="light", bg="#F9F8F6", screen="#F1ECE6", line="#D2CBC0", line2="#B9B3A8",
    ink="#26221E", muted="#5A534C", faint="#8C847B", green="#145632", soft="#1F5B3A",
    amber="#7A5210", red="#9D2C2C", dot="#C9B59C", onaccent="#F9F8F6",
)



def T(s, c):
    """Fill [[token]] markers from the theme dict."""
    for k, v in c.items():
        s = s.replace("[[" + k + "]]", str(v))
    return s


def n(v):
    return ("%.2f" % v).rstrip("0").rstrip(".")


class Face:
    def __init__(self, file):
        path = str(FONT_DIR / file)
        self.tt = TTFont(path)
        self.gs = self.tt.getGlyphSet()
        self.upem = self.tt["head"].unitsPerEm
        self.order = self.tt.getGlyphOrder()
        self.hbfont = hb.Font(hb.Face(hb.Blob.from_file_path(path)))

    def outline(self, text, size, x=0.0, y=0.0, tracking=0.0, features=None):
        """Return (path d, advance width) for text set at size with its baseline at (x, y)."""
        buf = hb.Buffer()
        buf.add_str(text)
        buf.guess_segment_properties()
        hb.shape(self.hbfont, buf, features or {})
        s = size / self.upem
        pen_x, parts = x, []
        for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
            sp = SVGPathPen(self.gs, ntos=n)
            tp = TransformPen(sp, (s, 0, 0, -s, pen_x + pos.x_offset * s, y - pos.y_offset * s))
            self.gs[self.order[info.codepoint]].draw(tp)
            d = sp.getCommands()
            if d:
                parts.append(d)
            pen_x += pos.x_advance * s + tracking
        return " ".join(parts), pen_x - x - tracking


DISPLAY = Face("InterDisplay-ExtraBold.otf")
DISPLAY_MED = Face("InterDisplay-SemiBold.otf")


# --------------------------------------------------------------------------- numerals


def numeral(c, main, tail=""):
    """A finding's headline number as outlines. `tail` is set in the muted colour."""
    size, base, pad = 46, 44, 1
    d1, w1 = DISPLAY.outline(main, size, pad, base, tracking=-0.5, features={"tnum": False})
    out = '<path d="%s" fill="[[ink]]"/>' % d1
    w = w1
    if tail:
        d2, w2 = DISPLAY_MED.outline(tail, size * 0.62, pad + w1 + 3, base, tracking=-0.2)
        out += '<path d="%s" fill="[[faint]]"/>' % d2
        w += 3 + w2
    W, H = math.ceil(w + 2 * pad + 1), 56
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" role="img" aria-label="%s">%s</svg>\n'
           % (W, H, W, H, (main + tail).replace('"', ""), out))
    return T(svg, c)


NUMERALS = {
    "n-selfsigned": ("85.1%", ""),
    "n-conflicts": ("499", "/507"),
    "n-review": ("2–3", ""),
    "n-judge": ("14", "/15"),
}



BOLD = Face("Inter-Bold.otf")
XBOLD = Face("Inter-ExtraBold.otf")

# character colours per theme (added to the base palettes)
DARK = dict(DARK, bot="#DCE3EA", bot2="#AEB9C6", eye="#0F1116", suit="#343E4B", suit2="#465363",
            sign="#DEB04A", onsign="#1A1406", pit="#07090C", paper="#151A21", grid="#2A333D", bubble="#E6EBEF", onbubble="#0F1116")
LIGHT = dict(LIGHT, bot="#2B2622", bot2="#51483F", eye="#F9F8F6", suit="#191512", suit2="#3A322B",
             sign="#E2B24A", onsign="#1A1406", pit="#E4DDD3", paper="#FFFFFF", grid="#E2DBD0", bubble="#26221E", onbubble="#F9F8F6",
             green="#17703F", soft="#1F7A47", red="#B33A3A", amber="#9A6A12")


# ----------------------------------------------------------------------------- animation helpers

class Sheet:
    """Collects CSS. Tracks are written in seconds and emitted as percentages of the loop."""

    def __init__(self, loop, loops):
        self.T, self.loops, self.rules, self.k = loop, loops, [], 0

    def _name(self):
        self.k += 1
        return "a%d" % self.k

    def move(self, frames, rest):
        """frames: [(t, {x,y,r,s,o}, [timing])]; values carry forward. rest: the still pose."""
        name, cur, out = self._name(), dict(x=0, y=0, r=0, s=1, o=1), []
        for f in frames:
            t, p = f[0], f[1]
            cur.update(p)
            tf = "translate(%spx,%spx) rotate(%sdeg) scale(%s)" % (n(cur["x"]), n(cur["y"]), n(cur["r"]), n(cur["s"]))
            ease = ";animation-timing-function:%s" % f[2] if len(f) > 2 else ""
            out.append("%s%%{transform:%s;opacity:%s%s}" % (n(100 * t / self.T), tf, n(cur["o"]), ease))
        r = dict(x=0, y=0, r=0, s=1, o=1)
        r.update(rest)
        self.rules.append("@keyframes %s{%s}" % (name, "".join(out)))
        self.rules.append(".%s{transform:translate(%spx,%spx) rotate(%sdeg) scale(%s);opacity:%s;animation:%s %ss linear %d}"
                          % (name, n(r["x"]), n(r["y"]), n(r["r"]), n(r["s"]), n(r["o"]), name, n(self.T), self.loops))
        return name

    def show(self, spans, rest=0, ramp=0.1):
        """Opacity only: visible during each (start, end) span."""
        name, out, last = self._name(), [], 0.0
        pts = [(0, 0)]
        for a, b in spans:
            pts += [(max(a - 0.001, 0), 0), (a + ramp, 1), (b, 1), (b + ramp, 0)]
        pts.append((self.T, 0))
        for t, o in pts:
            out.append("%s%%{opacity:%s}" % (n(100 * min(t, self.T) / self.T), o))
        self.rules.append("@keyframes %s{%s}" % (name, "".join(out)))
        self.rules.append(".%s{opacity:%s;animation:%s %ss linear %d}" % (name, rest, name, n(self.T), self.loops))
        return name

    def pop(self, spans, x, y, rest=0):
        """Speech-bubble pop: scales up from its tail at (x, y), holds, shrinks away."""
        frames = [(0, dict(x=x, y=y, s=0.4, o=0))]
        for a, b in spans:
            frames += [(max(a - 0.001, 0), dict(s=0.4, o=0), "cubic-bezier(.2,1.7,.4,1)"), (a + 0.22, dict(s=1, o=1)),
                       (b, dict(s=1, o=1)), (b + 0.12, dict(s=0.7, o=0))]
        frames.append((self.T, dict(s=0.4, o=0)))
        return self.move(frames, dict(x=x, y=y, s=1, o=rest))

    def css(self):
        return "\n".join(self.rules)


def text(face, s, size, x, y, fill, anchor="start", tracking=0.0):
    d, w = face.outline(s, size, 0, 0, tracking=tracking)
    dx = x - (w / 2 if anchor == "middle" else w if anchor == "end" else 0)
    d, _ = face.outline(s, size, dx, y, tracking=tracking)
    return '<path d="%s" fill="[[%s]]"/>' % (d, fill), w


def bubble(s, fill="bubble", ink="onbubble", size=13.5, shift=0.0):
    """Speech bubble whose tail tip sits at the local origin."""
    _, w = BOLD.outline(s, size, 0, 0)
    bw, bh = w + 22, size + 15
    x0 = -bw / 2 + shift
    t, _ = text(BOLD, s, size, x0 + bw / 2, -9 - (bh - size) / 2 - 1.2, ink, "middle")
    return ('<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="[[%s]]"/><path d="M-6 -9.5 H6 L0 0 Z" fill="[[%s]]"/>%s'
            % (n(x0), n(-9 - bh), n(bw), n(bh), n(bh / 2), fill, fill, t))


# ----------------------------------------------------------------------------- characters (origin at the feet)

def bot(bob_cls, eyes_cls="eyes", bulb_cls="", badge_cls="", sign=True, look=1, mouth="smile"):
    e = 3 * look
    parts = ['<g class="%s">' % bob_cls,
             '<path d="M0 -56 V-63" stroke="[[bot2]]" stroke-width="2.2" stroke-linecap="round"/>',
             '<circle cx="0" cy="-66" r="3.5" fill="[[amber]]"/>']
    if bulb_cls:
        parts.append('<circle class="%s" cx="0" cy="-66" r="3.5" fill="[[green]]"/>' % bulb_cls)
    parts += ['<rect x="-14" y="-30" width="28" height="22" rx="7" fill="[[bot]]"/>',
              '<rect x="-6" y="-24" width="12" height="5" rx="2.5" fill="[[eye]]" opacity=".22"/>',
              '<rect x="-17" y="-56" width="34" height="24" rx="9" fill="[[bot]]"/>',
              '<g transform="translate(%s -44)"><g class="%s"><circle cx="-6" cy="0" r="3.1" fill="[[eye]]"/><circle cx="6" cy="0" r="3.1" fill="[[eye]]"/></g></g>' % (n(e), eyes_cls)]
    if mouth == "smile":
        parts.append('<path d="M%s -37.5 q3.5 3.2 7 0" fill="none" stroke="[[eye]]" stroke-width="1.8" stroke-linecap="round"/>' % n(e - 3.5))
    else:
        parts.append('<path d="M%s -36 h6" fill="none" stroke="[[eye]]" stroke-width="1.8" stroke-linecap="round"/>' % n(e - 3))
    if sign:
        t, _ = text(XBOLD, "DONE", 10.5, 24, -66.2, "onsign", "middle", tracking=0.4)
        parts += ['<path d="M13 -22 L24 -36" stroke="[[bot2]]" stroke-width="4.2" stroke-linecap="round"/>',
                  '<path d="M24 -36 V-61" stroke="[[bot2]]" stroke-width="2.4" stroke-linecap="round"/>',
                  '<rect x="3" y="-80" width="42" height="20" rx="5" fill="[[sign]]"/>', t]
        if badge_cls:
            parts.append('<g transform="translate(45 -80)"><g class="%s"><circle r="8.5" fill="[[green]]" stroke="[[bg]]" stroke-width="2"/>'
                         '<path d="M-3.6 .2 L-1 2.9 L3.8 -2.7" fill="none" stroke="[[onaccent]]" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></g></g>' % badge_cls)
    parts.append("</g>")
    parts += ['<rect x="-9" y="-8" width="6" height="8" rx="2" fill="[[bot2]]"/>', '<rect x="3" y="-8" width="6" height="8" rx="2" fill="[[bot2]]"/>']
    return "".join(parts)


def bouncer(click_cls="", glint_cls=""):
    tag, _ = text(XBOLD, "YOKE", 5.6, 16, -57.6, "onsign", "middle", tracking=0.3)
    parts = ['<rect x="-16" y="-12" width="11" height="12" rx="3" fill="[[suit2]]"/><rect x="5" y="-12" width="11" height="12" rx="3" fill="[[suit2]]"/>',
             '<rect x="-27" y="-72" width="54" height="62" rx="13" fill="[[suit]]"/>',
             '<path d="M0 -70 l5.5 9 l-5.5 21 l-5.5 -21 z" fill="[[green]]"/>',
             '<rect x="6" y="-64" width="20" height="9" rx="2.5" fill="[[sign]]"/>', tag,
             # arm holding the remote, then the folded arm
             '<path d="M-24 -54 L-35 -36" stroke="[[suit2]]" stroke-width="8" stroke-linecap="round"/>',
             '<rect x="-43" y="-44" width="14" height="21" rx="3.5" fill="[[suit2]]"/>',
             '<circle cx="-36" cy="-37" r="3.2" fill="[[red]]"/>']
    if click_cls:
        parts.append('<circle class="%s" cx="-36" cy="-37" r="8" fill="none" stroke="[[red]]" stroke-width="2.2"/>' % click_cls)
    parts += ['<rect x="-20" y="-47" width="45" height="13" rx="6.5" fill="[[suit2]]"/>',
              '<rect x="-21" y="-106" width="42" height="30" rx="11" fill="[[bot]]"/>',
              '<rect x="-19" y="-98" width="38" height="12.5" rx="6.2" fill="[[green]]"/>',
              '<path d="M-13 -94.5 h7" stroke="#EFFFF6" stroke-width="2" stroke-linecap="round" opacity=".85"/>']
    if glint_cls:
        parts.append('<path class="%s" d="M-16 -88 L-8 -96 M-9 -88 L-1 -96 M6 -88 L14 -96" stroke="#FFFFFF" stroke-width="2.6" stroke-linecap="round"/>' % glint_cls)
    parts += ['<path d="M-8 -81.5 H6" stroke="[[eye]]" stroke-width="2.2" stroke-linecap="round"/>',
              '<circle cx="21.5" cy="-90" r="2.8" fill="[[green]]"/>',
              '<path d="M21.5 -87 q5 5 0 9 q-4 4 1 8" fill="none" stroke="[[green]]" stroke-width="1.4" stroke-linecap="round"/>']
    return "".join(parts)


# ----------------------------------------------------------------------------- hero: the door

def hero(c):
    W, H, GY = 760, 404, 352
    CX, Q, DX, BX = 456, [374, 292, 210], 676, 572
    S = Sheet(11.0, 12)
    L = []  # layers, back to front

    h1, _ = DISPLAY.outline("I run a fleet of AI agents.", 46, 28, 106, tracking=-0.6)
    h2, _ = DISPLAY.outline("I trust none of them.", 46, 28, 158, tracking=-0.6)
    eb1, w1 = text(XBOLD, "EASIN ARAFAT", 12.5, 28, 52, "ink", tracking=1.2)
    eb2, _ = text(BOLD, "appsec at Startise   /   builds TermStream and Yoke", 12.5, 28 + w1 + 14, 52, "muted", tracking=0.2)

    # door
    sign_t, _ = text(XBOLD, "main", 13.5, 0, -142.5, "green", "middle", tracking=0.4)
    plus, _ = text(XBOLD, "+1 merged", 12, 0, 0, "green", "middle")
    glow = S.show([(5.45, 6.2)], rest=0, ramp=0.15)
    plus_c = S.move([(0, dict(x=DX, y=GY - 166, o=0)), (5.5, dict(y=GY - 166, o=0)), (5.7, dict(y=GY - 172, o=1)),
                     (6.5, dict(y=GY - 184, o=1)), (6.8, dict(y=GY - 190, o=0)), (11, dict(y=GY - 166, o=0))], dict(x=DX, y=GY - 172, o=0))
    L.append('<g transform="translate(%d %d)">'
             '<rect x="-34" y="-128" width="68" height="128" rx="9" fill="[[screen]]" stroke="[[line2]]" stroke-width="2"/>'
             '<rect x="-27" y="-121" width="54" height="121" rx="5" fill="url(#door)"/>'
             '<rect class="%s" x="-27" y="-121" width="54" height="121" rx="5" fill="[[green]]" fill-opacity=".45"/>'
             '<rect x="-31" y="-153" width="62" height="21" rx="10.5" fill="[[bg]]" stroke="[[green]]" stroke-width="1.6"/>%s'
             '<rect x="-44" y="-1.5" width="88" height="5" rx="2.5" fill="[[green]]" opacity=".55"/></g>' % (DX, GY, glow, sign_t))
    L.append('<g class="%s">%s</g>' % (plus_c, plus))

    # the start of the queue: two posts and a rope
    L.append('<g transform="translate(0 %d)" stroke-linecap="round">'
             '<path d="M58 0 V-40 M128 0 V-40" stroke="[[bot2]]" stroke-width="3.4"/>'
             '<circle cx="58" cy="-44" r="5" fill="[[sign]]"/><circle cx="128" cy="-44" r="5" fill="[[sign]]"/>'
             '<path d="M58 -37 Q93 -14 128 -37" fill="none" stroke="[[red]]" stroke-width="3.2"/>'
             '<path d="M50 0 H66 M120 0 H136" stroke="[[bot2]]" stroke-width="3.4"/></g>' % GY)
    # ground, with a gap where the trapdoor is
    L.append('<path d="M24 %d H%d M%d %d H736" stroke="[[line2]]" stroke-width="2.4" stroke-linecap="round"/>' % (GY, CX - 29, CX + 29, GY))

    # bouncer and his lines
    click = S.move([(0, dict(s=0.3, o=0)), (6.88, dict(s=0.3, o=0)), (6.9, dict(s=0.4, o=1)), (7.2, dict(s=1.5, o=0)),
                    (9.48, dict(s=0.3, o=0)), (9.5, dict(s=0.4, o=1)), (9.8, dict(s=1.5, o=0)), (11, dict(s=0.3, o=0))], dict(s=1, o=0))
    glint = S.show([(8.85, 9.2)], rest=0, ramp=0.06)
    L.append('<g transform="translate(%d %d)">%s</g>' % (BX, GY, bouncer(click, glint)))
    # the click ring scales around the remote button, so give it that origin
    S.rules.append(".%s{transform-box:fill-box;transform-origin:center}" % click)
    for s_, spans, rest in [("prove it.", [(2.6, 3.9)], 1), ("nope.", [(6.5, 7.5)], 0), ("nice try.", [(9.0, 10.1)], 0)]:
        L.append('<g class="%s">%s</g>' % (S.pop(spans, BX - 6, GY - 112, rest), bubble(s_, "green", "onaccent", 14.5, shift=-14)))

    # scanner at the checkpoint
    scan = S.move([(0, dict(x=CX - 26, o=0)), (3.55, dict(x=CX - 26, o=0)), (3.6, dict(o=1)), (3.95, dict(x=CX + 26)), (4.3, dict(x=CX - 26, o=1)), (4.35, dict(o=0)),
                   (5.65, dict(x=CX - 26, o=0)), (5.7, dict(o=1)), (6.05, dict(x=CX + 26)), (6.4, dict(x=CX - 26, o=1)), (6.45, dict(o=0)), (11, dict(x=CX - 26, o=0))],
                  dict(x=CX, o=0))
    L.append('<g class="%s"><rect x="-9" y="%d" width="18" height="84" rx="9" fill="[[green]]" opacity=".16"/><rect x="-2" y="%d" width="4" height="84" rx="2" fill="[[green]]" opacity=".8"/></g>'
             % (scan, GY - 86, GY - 86))

    # the three agents
    def walk(a, b, t0, t1, steps=4):
        return [(t0 + (t1 - t0) * i / steps, dict(x=a + (b - a) * (i / steps) ** 2 * (3 - 2 * i / steps))) for i in range(1, steps + 1)]

    def fall(t0):
        out = [(t0, dict(y=GY, r=0), "cubic-bezier(.5,0,1,.6)")]
        out += [(t0 + 0.5, dict(y=GY + 150, r=-16)), (t0 + 0.52, dict(o=0))]
        return out

    # A: passes
    fa = [(0, dict(x=-40, y=GY, o=1))] + walk(-40, Q[0], 0, 0.8) + [(3.0, dict(x=Q[0]))] + walk(Q[0], CX, 3.0, 3.5) + [(4.7, dict(x=CX))] \
        + walk(CX, DX - 4, 4.7, 5.6) + [(5.45, dict(o=1)), (5.75, dict(x=DX, s=0.82, o=0)), (10.98, dict(x=DX, o=0)), (11, dict(x=-40, s=1, o=0))]
    fa.sort(key=lambda f: f[0])
    # B: fails the check
    fb = [(0, dict(x=-110, y=GY, o=1))] + walk(-110, Q[1], 0.1, 0.9) + [(3.1, dict(x=Q[1]))] + walk(Q[1], Q[0], 3.1, 3.6) + [(5.0, dict(x=Q[0]))] \
        + walk(Q[0], CX, 5.0, 5.5) + fall(7.05) + [(10.98, dict(o=0)), (11, dict(x=-110, y=GY, r=0, o=0))]
    # C: signs its own work
    fc = [(0, dict(x=-180, y=GY, o=1))] + walk(-180, Q[2], 0.2, 1.0) + [(3.1, dict(x=Q[2]))] + walk(Q[2], Q[1], 3.1, 3.6) + [(5.0, dict(x=Q[1]))] \
        + walk(Q[1], Q[0], 5.0, 5.5) + [(7.6, dict(x=Q[0]))] + walk(Q[0], CX, 7.6, 8.1) \
        + [(8.5, dict(y=GY)), (8.62, dict(y=GY - 9)), (8.74, dict(y=GY)), (8.84, dict(y=GY - 4)), (8.92, dict(y=GY))] \
        + fall(9.65) + [(10.98, dict(o=0)), (11, dict(x=-180, y=GY, r=0, o=0))]
    bulb_a = S.show([(4.3, 11)], rest=0, ramp=0.05)
    bulb_c = S.show([(8.5, 11)], rest=0, ramp=0.05)
    badge = S.move([(0, dict(s=0, o=0)), (8.48, dict(s=0, o=0), "cubic-bezier(.2,1.8,.4,1)"), (8.72, dict(s=1, o=1)), (10.98, dict(s=1, o=1)), (11, dict(s=0, o=0))], dict(s=1, o=0))
    for frames, rest, cls_extra, body in [
        (fa, dict(x=Q[0], y=GY), "b1", bot("bob", bulb_cls=bulb_a)),
        (fb, dict(x=Q[1], y=GY), "b2", bot("bob", look=1)),
        (fc, dict(x=Q[2], y=GY), "b3", bot("bob", badge_cls=badge, bulb_cls=bulb_c)),
    ]:
        L.append('<g class="%s %s">%s</g>' % (S.move(frames, rest), cls_extra, body))

    # what the agents say while they queue
    for s_, spans, x in [("done!", [(1.1, 2.5)], Q[0]), ("done!!", [(1.45, 2.5)], Q[1]), ("trust me", [(1.8, 2.6)], Q[2])]:
        L.append('<g class="%s">%s</g>' % (S.pop(spans, x - 4, GY - 84, 1), bubble(s_, shift=-16)))

    # the third agent vouches for itself
    L.append('<g class="%s">%s</g>' % (S.pop([(8.3, 9.05)], CX - 6, GY - 84, 0), bubble("I approved it", shift=-30)))

    # verdicts at the checkpoint
    ok = S.pop([(4.3, 4.75)], CX - 20, GY - 76, 0)
    no = S.pop([(6.4, 7.0)], CX - 20, GY - 76, 0)
    L.append('<g class="%s"><circle cy="-14" r="13" fill="[[green]]"/><path d="M-5.6 -13.7 L-1.6 -9.6 L6 -18.4" fill="none" stroke="[[onaccent]]" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></g>' % ok)
    L.append('<g class="%s">%s</g>' % (no, bubble("tests: red", "red", "onaccent", 12.5)))

    # pit cover, then the trapdoor flaps on top of it
    L.append('<rect x="1" y="%d" width="758" height="%d" fill="[[bg]]"/>' % (GY + 2, H - GY - 3))
    pit = S.show([(6.98, 7.95), (9.58, 10.55)], rest=0, ramp=0.06)
    L.append('<rect class="%s" x="%d" y="%d" width="58" height="%d" fill="[[pit]]"/>' % (pit, CX - 29, GY + 2, H - GY - 3))
    fl = S.move([(0, dict(r=0)), (7.0, dict(r=0), "ease-out"), (7.14, dict(r=82)), (7.7, dict(r=82), "ease-in"), (7.9, dict(r=0)),
                 (9.6, dict(r=0), "ease-out"), (9.74, dict(r=82)), (10.3, dict(r=82), "ease-in"), (10.5, dict(r=0)), (11, dict(r=0))], dict(r=0))
    fr = S.move([(0, dict(r=0)), (7.0, dict(r=0), "ease-out"), (7.14, dict(r=-82)), (7.7, dict(r=-82), "ease-in"), (7.9, dict(r=0)),
                 (9.6, dict(r=0), "ease-out"), (9.74, dict(r=-82)), (10.3, dict(r=-82), "ease-in"), (10.5, dict(r=0)), (11, dict(r=0))], dict(r=0))
    L.append('<g transform="translate(%d %d)"><path class="%s" d="M0 0 H29" stroke="[[amber]]" stroke-width="3.4" stroke-linecap="round" stroke-dasharray="6 5"/></g>' % (CX - 29, GY, fl))
    L.append('<g transform="translate(%d %d)"><path class="%s" d="M0 0 H-29" stroke="[[amber]]" stroke-width="3.4" stroke-linecap="round" stroke-dasharray="6 5"/></g>' % (CX + 29, GY, fr))

    css = """
.bob{animation:bob .46s ease-in-out 286 alternate}
.b2 .bob{animation-delay:-.2s}.b3 .bob{animation-delay:-.33s}
.eyes{animation:blink 3.6s linear 36}
.b2 .eyes{animation-delay:-1.3s}.b3 .eyes{animation-delay:-2.4s}
@keyframes bob{to{transform:translateY(-2.6px)}}
@keyframes blink{0%%,94%%,100%%{transform:scaleY(1)}96.5%%{transform:scaleY(.12)}}
%s
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
""" % S.css()

    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %(W)d %(H)d" width="%(W)d" height="%(H)d" role="img" aria-labelledby="t d">
<title id="t">Easin Arafat: I run a fleet of AI agents. I trust none of them.</title>
<desc id="d">A cartoon. Three small robots queue for a door marked main, each holding a sign that says done. A bouncer robot in green shades says prove it. The first robot is scanned, passes and walks in. The second fails its tests and drops through a trapdoor. The third signs its own work, the bouncer says nice try, and it drops through the trapdoor too.</desc>
<style>%(css)s</style>
<defs>
<linearGradient id="door" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="[[green]]" stop-opacity=".55"/><stop offset="1" stop-color="[[green]]" stop-opacity=".08"/></linearGradient>
<clipPath id="card"><rect x="1" y="1" width="%(Wc)d" height="%(Hc)d" rx="13"/></clipPath>
</defs>
<rect x=".5" y=".5" width="%(Wm)d" height="%(Hm)d" rx="14" fill="[[bg]]" stroke="[[line2]]"/>
%(eb1)s%(eb2)s
<path d="%(h1)s" fill="[[ink]]"/>
<path d="%(h2)s" fill="[[green]]"/>
<g clip-path="url(#card)">
%(layers)s
</g>
</svg>
""" % dict(W=W, H=H, Wm=W - 1, Hm=H - 1, Wc=W - 2, Hc=H - 2, css=css, eb1=eb1, eb2=eb2, h1=h1, h2=h2, layers="\n".join(L))
    return T(svg, c)


# ----------------------------------------------------------------------------- polygraph strip

def polygraph(c):
    W, H, GY = 760, 132, 108
    S = Sheet(8.0, 16)
    claims = ["CI is green", "posted all five", "exit code 0", "task complete"]
    X0, X1, MID = 322, 716, 70
    L = ['<rect x=".5" y=".5" width="%d" height="%d" rx="14" fill="[[bg]]" stroke="[[line2]]"/>' % (W - 1, H - 1)]

    # the paper
    L.append('<rect x="%d" y="22" width="%d" height="92" rx="9" fill="[[paper]]" stroke="[[line2]]"/>' % (X0 - 22, X1 - X0 + 42))

    # trace: calm, then a spike each time a new claim comes out (at 0.25s, 2.25s, 4.25s, 6.25s)
    def yat(t):
        y = math.sin(t * 9.5) * 1.6 + math.sin(t * 23) * 0.9
        for t0 in (0.25, 2.25, 4.25, 6.25):
            u = t - t0
            if 0 <= u < 0.9:
                y += math.sin(u * 30) * 30 * math.exp(-u * 3.4)
        return MID + y
    N = 400
    pts = [(X0 + (X1 - X0) * i / N, yat(7.6 * i / N)) for i in range(N + 1)]
    L.append('<path d="M%s" fill="none" stroke="[[red]]" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>'
             % " L".join("%s %s" % (n(x), n(y)) for x, y in pts))
    cover = S.move([(0, dict(x=0)), (7.6, dict(x=X1 - X0)), (7.85, dict(x=X1 - X0 + 30)), (7.86, dict(x=X1 - X0 + 30, o=0)), (8, dict(x=0, o=0))], dict(x=X1 - X0 + 30, o=0))
    L.append('<clipPath id="pp"><rect x="%d" y="23" width="%d" height="90" rx="8"/></clipPath>' % (X0 - 21, X1 - X0 + 40))
    L.append('<g clip-path="url(#pp)"><g class="%s"><rect x="%d" y="24" width="%d" height="88" fill="[[paper]]"/></g></g>' % (cover, X0 - 1, X1 - X0 + 22))
    for gx in range(X0, X1 + 1, 38):
        L.append('<path d="M%d 26 V110" stroke="[[grid]]" stroke-width="1"/>' % gx)
    L.append('<path d="M%d %d H%d" stroke="[[grid]]" stroke-width="1" stroke-dasharray="3 4"/>' % (X0 - 14, MID, X1 + 14))
    # redraw the frame edge the cover may have passed over
    L.append('<rect x="%d" y="22" width="%d" height="92" rx="9" fill="none" stroke="[[line2]]"/>' % (X0 - 22, X1 - X0 + 42))
    pen = [(0, dict(x=X0, y=yat(0)))]
    K = 96
    pen += [(7.6 * i / K, dict(x=X0 + (X1 - X0) * i / K, y=yat(7.6 * i / K))) for i in range(1, K + 1)]
    pen += [(7.85, dict(o=1)), (7.9, dict(o=0)), (7.95, dict(x=X0, y=yat(0), o=0)), (8, dict(o=1))]
    L.append('<g class="%s"><circle r="4.2" fill="[[red]]"/><circle r="8.5" fill="[[red]]" opacity=".18"/></g>' % S.move(pen, dict(x=X1, y=yat(7.6))))
    lab, _ = text(XBOLD, "POLYGRAPH", 8.5, X0 - 10, 37, "faint", tracking=1.4)
    L.append(lab)
    bust, bw = text(XBOLD, "BUSTED", 10.5, 0, 0, "onaccent", "middle", tracking=1)
    b = S.show([(0.45, 1.5), (2.45, 3.5), (4.45, 5.5), (6.45, 7.5)], rest=1, ramp=0.05)
    L.append('<g class="%s" transform="translate(%d 38)"><rect x="%s" y="-13" width="%s" height="19" rx="9.5" fill="[[red]]"/>%s</g>' % (b, X1 - 22, n(-bw / 2 - 11), n(bw + 22), bust))

    # the suspect, wired up
    L.append('<path d="M118 %d C170 %d 220 108 %d 96" fill="none" stroke="[[bot2]]" stroke-width="1.8" stroke-dasharray="1 5" stroke-linecap="round"/>' % (GY - 50, GY - 96, X0 - 22))
    L.append('<g transform="translate(96 %d)">%s</g>' % (GY, bot("bob", eyes_cls="shifty", sign=False, mouth="flat")))
    L.append('<g transform="translate(110 %d)"><path class="sweat" d="M0 0 q-3.4 5.4 0 8 q3.4 -2.6 0 -8z" fill="[[soft]]"/></g>' % (GY - 52))
    L.append('<path d="M24 %d H232" stroke="[[line2]]" stroke-width="2.4" stroke-linecap="round"/>' % GY)
    for i, s_ in enumerate(claims):
        L.append('<g class="%s">%s</g>' % (S.pop([(0.25 + 2 * i, 1.9 + 2 * i)], 112, GY - 60, 1 if i == 0 else 0), bubble(s_, shift=46)))

    css = """
.bob{animation:bob .5s ease-in-out 256 alternate}
.shifty{animation:shifty 2s ease-in-out 64}
.sweat{animation:sweat 2s ease-in 64}
@keyframes bob{to{transform:translateY(-1.6px)}}
@keyframes shifty{0%%,18%%{transform:translateX(0)}26%%,44%%{transform:translateX(-5.5px)}54%%,74%%{transform:translateX(2.5px)}84%%,100%%{transform:translateX(0)}}
@keyframes sweat{0%%,20%%{transform:translateY(-3px);opacity:0}32%%{opacity:1}80%%{transform:translateY(16px);opacity:1}92%%,100%%{transform:translateY(20px);opacity:0}}
%s
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
""" % S.css()
    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" role="img" aria-labelledby="t d">
<title id="t">A coding agent on a lie detector</title>
<desc id="d">A cartoon. A small robot with shifty eyes is wired to a polygraph. It says CI is green, posted all five, exit code 0 and task complete. The needle spikes on every one and a red light says busted.</desc>
<style>%s</style>
%s
</svg>
""" % (W, H, W, H, css, "\n".join(L))
    return T(svg, c)


# ----------------------------------------------------------------------------- TermStream: the laptop closes, the fleet does not

def termstream(c):
    W, H, GY = 760, 196, 166
    S = Sheet(9.0, 14)
    L = ['<rect x=".5" y=".5" width="%d" height="%d" rx="14" fill="[[bg]]" stroke="[[line2]]"/>' % (W - 1, H - 1)]

    # links: laptop to server, then phone to server
    la = S.show([(0, 1.25), (8.75, 9)], rest=1, ramp=0.12)
    lp = S.show([(5.1, 8.0)], rest=0, ramp=0.15)
    L.append('<path d="M160 %d C232 44 318 52 404 84" fill="none" stroke="[[line2]]" stroke-width="2" stroke-dasharray="2 7" stroke-linecap="round"/>' % (GY - 46))
    L.append('<g class="%s"><path class="flow" d="M160 %d C232 44 318 52 404 84" fill="none" stroke="[[green]]" stroke-width="2.4" stroke-dasharray="2 7" stroke-linecap="round"/></g>' % (la, GY - 46))
    L.append('<g class="%s"><path class="flow" d="M222 %d C276 %d 336 128 404 122" fill="none" stroke="[[green]]" stroke-width="2.4" stroke-dasharray="2 7" stroke-linecap="round"/></g>' % (lp, GY - 40, GY - 96))

    # the server and the three agents inside it
    lab, _ = text(XBOLD, "YOUR SERVER", 8.5, 722, 50, "faint", "end", tracking=1.4)
    L.append('<rect x="404" y="30" width="332" height="%d" rx="10" fill="[[screen]]" stroke="[[line2]]" stroke-width="2"/>' % (GY - 30))
    L.append('<circle class="led" cx="421" cy="46.5" r="3.2" fill="[[green]]"/><circle class="led l2" cx="433" cy="46.5" r="3.2" fill="[[green]]"/><circle class="led l3" cx="445" cy="46.5" r="3.2" fill="[[amber]]"/>' + lab)
    xs = [466, 568, 670]
    for i, x in enumerate(xs):
        L.append('<g transform="translate(%d %d) scale(.8)" class="w%d">%s</g>' % (x, GY, i, bot("bob", sign=False)))
        L.append('<rect x="%d" y="%d" width="30" height="6" rx="3" fill="[[line2]]"/>' % (x + 20, GY - 30))
        L.append('<g transform="translate(%d %d)"><rect class="bar b%d" width="30" height="6" rx="3" fill="[[green]]"/></g>' % (x + 20, GY - 30, i))

    # the laptop: lid folds down onto the base
    lid = S.move([(0, dict(s=1)), (1.2, dict(s=1), "ease-in"), (1.6, dict(s=1)), (8.3, dict(s=1), "ease-out"), (8.7, dict(s=1)), (9, dict(s=1))], dict(s=1))
    # scaleY only: swap the generated uniform scale for a vertical one
    lid_frames = [(0, 1), (1.2, 1), (1.6, 0.07), (8.3, 0.07), (8.7, 1), (9, 1)]
    S.rules = [r for r in S.rules if ("@keyframes %s{" % lid) not in r and (".%s{" % lid) not in r]
    S.rules.append("@keyframes %s{%s}" % (lid, "".join("%s%%{transform:scaleY(%s)}" % (n(100 * t / 9.0), v) for t, v in lid_frames)))
    S.rules.append(".%s{transform:scaleY(1);animation:%s 9s cubic-bezier(.5,0,.3,1) %d}" % (lid, lid, S.loops))
    L.append('<g transform="translate(110 %d)"><g class="%s">'
             '<rect x="-46" y="-62" width="92" height="62" rx="7" fill="[[suit]]"/>'
             '<rect x="-40" y="-56" width="80" height="50" rx="3" fill="[[green]]" opacity=".22"/>'
             '<path d="M-32 -44 h34 M-32 -34 h52 M-32 -24 h24 M-2 -24 h14" stroke="[[green]]" stroke-width="3.2" stroke-linecap="round"/>'
             '</g><rect x="-58" y="0" width="116" height="9" rx="4.5" fill="[[suit2]]"/></g>' % (GY - 11, lid))
    zz = S.show([(1.9, 8.1)], rest=0, ramp=0.25)
    z1, _ = text(XBOLD, "z", 11, 150, GY - 30, "muted")
    z2, _ = text(XBOLD, "z", 14, 160, GY - 44, "muted")
    z3, _ = text(XBOLD, "z", 18, 172, GY - 60, "muted")
    L.append('<g class="%s"><g class="zf">%s</g><g class="zf z2">%s</g><g class="zf z3">%s</g></g>' % (zz, z1, z2, z3))

    # the phone comes up from below the floor
    ph = S.move([(0, dict(x=206, y=GY + 70)), (4.6, dict(y=GY + 70), "cubic-bezier(.2,1.3,.4,1)"), (5.0, dict(y=GY - 6)), (8.0, dict(y=GY - 6), "ease-in"),
                 (8.3, dict(y=GY + 70)), (9, dict(y=GY + 70))], dict(x=206, y=GY - 6))
    L.append('<g class="%s"><rect x="-16" y="-56" width="32" height="56" rx="7" fill="[[suit]]"/><rect x="-12" y="-50" width="24" height="42" rx="3.5" fill="[[green]]" opacity=".9"/>'
             '<circle cx="-6" cy="-24" r="2.6" fill="[[onaccent]]"/><circle cx="0" cy="-24" r="2.6" fill="[[onaccent]]"/><circle cx="6" cy="-24" r="2.6" fill="[[onaccent]]"/>'
             '<path d="M-7 -37 q7 -8 14 0 q-7 8 -14 0z" fill="none" stroke="[[onaccent]]" stroke-width="1.7"/><circle cx="0" cy="-37" r="1.9" fill="[[onaccent]]"/></g>' % ph)
    L.append('<rect x="1" y="%d" width="758" height="%d" fill="[[bg]]"/>' % (GY + 1, H - GY - 2))
    L.append('<path d="M24 %d H736" stroke="[[line2]]" stroke-width="2.4" stroke-linecap="round"/>' % GY)
    L.append('<rect x=".5" y=".5" width="%d" height="%d" rx="14" fill="none" stroke="[[line2]]"/>' % (W - 1, H - 1))

    # what the agents say about it
    for s_, spans, x, sh, rest in [("he's gone.", [(2.0, 3.4)], xs[0], 10, 0), ("we're not.", [(2.9, 4.4)], xs[2], -22, 0), ("...he has a phone.", [(5.4, 7.6)], xs[1], 0, 1)]:
        L.append('<g class="%s">%s</g>' % (S.pop(spans, x - 2, GY - 52, rest), bubble(s_, shift=sh)))

    css = """
.bob{animation:bob .44s ease-in-out 290 alternate}
.w1 .bob{animation-delay:-.15s}.w2 .bob{animation-delay:-.3s}
.eyes{animation:blink 3.4s linear 38}
.bar{animation:bar 1.7s cubic-bezier(.4,0,.6,1) 76}
.b1{animation-delay:-.6s}.b2{animation-delay:-1.1s}
.led{animation:led 1.3s steps(1) 98}.l2{animation-delay:-.4s}.l3{animation-delay:-.9s}
.flow{animation:flow .9s linear 140}
.zf{animation:zf 1.8s ease-in-out 70 alternate}.z2{animation-delay:-.5s}.z3{animation-delay:-1s}
@keyframes bob{to{transform:translateY(-2.4px)}}
@keyframes blink{0%%,94%%,100%%{transform:scaleY(1)}96.5%%{transform:scaleY(.12)}}
@keyframes bar{0%%{transform:scaleX(.06)}85%%,100%%{transform:scaleX(1)}}
@keyframes led{50%%{opacity:.25}}
@keyframes zf{to{transform:translate(3px,-5px)}}
@keyframes flow{to{stroke-dashoffset:-18}}
%s
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
""" % S.css()
    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" role="img" aria-labelledby="t d">
<title id="t">TermStream: close the laptop, the agents keep working</title>
<desc id="d">A cartoon. A laptop is linked to a server where three small robots are working. The laptop closes and goes to sleep. One robot says he's gone. Another says we're not. Then a phone rises next to the laptop and links to the server, and the third robot says he has a phone.</desc>
<style>%s</style>
%s
</svg>
""" % (W, H, W, H, css, "\n".join(L))
    return T(svg, c)


# ----------------------------------------------------------------------------- footer: the stowaway

FLAG = "flag{no_proof_no_entry}"


def footer(c):
    W, H, GY = 760, 150, 132
    S = Sheet(7.0, 18)
    crate = ('<g transform="translate(150 %d)"><rect x="-37" y="-58" width="74" height="58" rx="5" fill="[[screen]]" stroke="[[line2]]" stroke-width="2"/>'
             '<path d="M-37 -58 L37 0 M37 -58 L-37 0" stroke="[[line2]]" stroke-width="1.6"/></g>' % GY)
    peek = S.move([(0, dict(x=150, y=GY)), (1.0, dict(y=GY), "cubic-bezier(.3,1.4,.5,1)"), (1.35, dict(y=GY - 38)), (3.4, dict(y=GY - 38)),
                   (3.5, dict(y=GY - 42)), (3.62, dict(y=GY)), (7, dict(y=GY))], dict(x=150, y=GY - 38))
    flag = ('<g transform="translate(-20 -30)"><path d="M0 0 V-34" stroke="[[bot2]]" stroke-width="2.2" stroke-linecap="round"/>'
            '<g transform="translate(0 -34)"><path class="wave" d="M0 0 h20 l-5 6.5 l5 6.5 h-20z" fill="[[green]]"/></g></g>')
    L = ['<g class="%s">%s%s</g>' % (peek, flag, bot("still", eyes_cls="shifty", sign=False)), crate,
         '<path d="M24 %d H736" stroke="[[line2]]" stroke-width="2.4" stroke-linecap="round"/>' % GY]
    seen = S.show([(3.05, 3.9)], rest=0, ramp=0.05)
    L.append('<g transform="translate(610 %d) scale(.78)">%s</g>' % (GY, bouncer(glint_cls=seen)))
    L.append('<g class="%s">%s</g>' % (S.pop([(3.1, 4.4)], 604, GY - 88, 0), bubble("I saw that.", "green", "onaccent", 13, shift=-22)))
    css = """
.shifty{animation:shifty 7s ease-in-out 18}
.wave{animation:wave .5s ease-in-out 252 alternate}
@keyframes shifty{0%%,22%%{transform:translateX(0)}28%%,40%%{transform:translateX(5px)}44%%,100%%{transform:translateX(0)}}
@keyframes wave{to{transform:skewY(-10deg)}}
%s
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
""" % S.css()
    secret = base64.b64encode(FLAG.encode()).decode()
    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" role="img" aria-labelledby="t d">
<title id="t">A stowaway and a bouncer</title>
<desc id="d">A cartoon. A small robot pops up from behind a crate waving a little flag. The bouncer robot at the other end says I saw that, and the small robot ducks back down.</desc>
<!-- you opened the bouncer. good instinct. %s -->
<style>%s</style>
%s
</svg>
""" % (W, H, W, H, secret, css, "\n".join(L))
    return T(svg, c)


def main():
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    for c in (DARK, LIGHT):
        cc = dict(c, canvas="#0d1117" if c["name"] == "dark" else "#ffffff")
        (out / ("door-%s.svg" % c["name"])).write_text(hero(cc))
        (out / ("polygraph-%s.svg" % c["name"])).write_text(polygraph(cc))
        (out / ("stowaway-%s.svg" % c["name"])).write_text(footer(cc))
        (out / ("termstream-%s.svg" % c["name"])).write_text(termstream(cc))
        for name, (m, t) in NUMERALS.items():
            (out / ("%s-%s.svg" % (name, c["name"]))).write_text(numeral(cc, m, t))
    for f in sorted(out.glob("*.svg")):
        print("%-28s %6d bytes" % (f.name, f.stat().st_size))


if __name__ == "__main__":
    main()
