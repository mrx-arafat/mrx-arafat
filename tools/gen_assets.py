#!/usr/bin/env python3
"""Generate the profile README's SVG assets (dark + light) from one source.

Usage: python3 gen_assets.py <out_dir> [--not-after "Dec 25 03:17:00 2026 GMT"]

Design rules these files follow, so they survive GitHub's image pipeline:
  * no scripts, no external resources, no embedded fonts
  * display type is converted to outlines (Inter, OFL); mono text is live text
    with an explicit textLength so column positions hold on every platform
  * every element's resting style is its final state; animations only run
    *from* a hidden state, so a renderer that skips animation shows the full picture
"""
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

MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,'Liberation Mono',monospace"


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

CH = 9.0  # mono advance at 15px, enforced with textLength


def mono(x, y, spans, size=15, cls="", extra=""):
    """One line of mono text. spans = [(text, fill-token-or-None, bold?)]."""
    total = sum(len(t) for t, *_ in spans)
    adv = CH * size / 15
    body = ""
    for t, *rest in spans:
        fill = rest[0] if rest else None
        bold = rest[1] if len(rest) > 1 else False
        t = t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        attrs = (' fill="[[%s]]"' % fill if fill else "") + (' font-weight="700"' if bold else "")
        body += "<tspan%s>%s</tspan>" % (attrs, t) if attrs else t
    return ('<text%s x="%s" y="%s" font-size="%s" textLength="%s" lengthAdjust="spacing" xml:space="preserve"%s>%s</text>'
            % (' class="%s"' % cls if cls else "", n(x), n(y), n(size), n(total * adv), extra, body)), total * adv


# --------------------------------------------------------------------------- hero


def hero(c, not_after):
    """The banner. Its two commands and their output are what OpenSSL prints for the
    arafat.pem and ci.pem that the nightly job writes to the repository."""
    W, H = 760, 422
    h1, _ = DISPLAY.outline("I make agents", 50, 28, 136, tracking=-0.6)
    h2, _ = DISPLAY.outline("prove their work.", 50, 28, 192, tracking=-0.6)

    X0, AX = 34, 440
    Y = [247 + 24 * i for i in range(7)]
    cmd1 = "openssl x509 -in arafat.pem -noout -subject -issuer -enddate -serial"
    cmd2 = "openssl verify -CAfile ci.pem arafat.pem"
    issuer = "O = GitHub Actions, CN = prove.yml"
    out = [
        [("subject=", "muted"), ("CN = Easin Arafat, O = Startise, OU = xCloud AppSec", "ink")],
        [("issuer=", "muted"), (issuer, "ink")],
        [("notAfter=", "muted"), (not_after, "ink")],
        [("serial=", "muted"), ("666C61677B70726F76655F69747D", "soft")],
    ]
    notes = {1: ("← not the subject", "amber"), 2: ("← re-issued nightly, or it lapses", "muted")}

    lines = []
    t1, w1 = mono(X0, Y[0], [("$ ", "green", True), (cmd1, "ink")])
    lines += [t1, typed_cover(X0, Y[0], w1, "ty1")]
    for i, spans in enumerate(out):
        t, _ = mono(X0, Y[i + 1], spans, cls="ln d%d" % i)
        lines.append(t)
        if i in notes:
            txt, col = notes[i]
            a, _ = mono(AX, Y[i + 1], [(txt, col)], size=13.5, cls="note n%d" % i)
            lines.append(a)
    ux0 = X0 + CH * len("issuer=")
    lines.append('<path class="ul" d="M%s %s H%s" fill="none" stroke="[[amber]]" stroke-width="1.5" stroke-linecap="round" pathLength="100"/>'
                 % (n(ux0), n(Y[2] + 6), n(ux0 + CH * len(issuer))))
    t6, w6 = mono(X0, Y[5], [("$ ", "green", True), (cmd2, "ink")])
    lines += [t6, typed_cover(X0, Y[5], w6, "ty2")]
    t7, w7 = mono(X0, Y[6], [("arafat.pem: ", "ink"), ("OK", "green", True)], cls="ok")
    lines.append(t7)
    lines.append('<rect class="cur" x="%s" y="%s" width="8.5" height="17" rx="1" fill="[[green]]"/>' % (n(X0 + w7 + 7), n(Y[6] - 13.5)))

    bar_l, _ = mono(24, 26, [("arafat@ops", "soft"), (":", "faint"), ("~/profile", "muted")], size=13)
    st_ok, wok = mono(0, 26, [("signed by CI, not by me", "soft")], size=13, cls="st-ok")
    st_wait, wwait = mono(0, 26, [("verifying", "amber")], size=13, cls="st-wait")
    st_ok = st_ok.replace('x="0"', 'x="%s"' % n(736 - wok))
    st_wait = st_wait.replace('x="0"', 'x="%s"' % n(736 - wwait))
    dot_ok = '<circle class="st-ok" cx="%s" cy="21.5" r="3.5" fill="[[green]]"/>' % n(736 - wok - 11)
    dot_wait = '<circle class="st-wait" cx="%s" cy="21.5" r="3.5" fill="[[amber]]"/>' % n(736 - wwait - 11)
    eyebrow, _ = mono(28, 78, [("EASIN ARAFAT", "ink", True), ("  /  appsec at startise  /  agent fleets", "muted")], size=12.5)
    seal = seal_svg(630, 128)
    SY, SH = 220.5, Y[6] + 15 - 220.5

    css = """
text{font-family:%(mono)s;fill:[[ink]];white-space:pre}
.ln{animation:in .3s ease-out both}
.d0{animation-delay:1.95s}.d1{animation-delay:2.1s}.d2{animation-delay:2.25s}.d3{animation-delay:2.4s}
.note{animation:in .45s ease-out both}
.n1{animation-delay:2.95s}.n2{animation-delay:3.35s}
.ul{stroke-dasharray:100;animation:draw .6s ease-out 2.95s both}
.ty{opacity:0}
.ty1{animation:ty1 1.4s steps(%(s1)d,end) .35s both}
.ty2{animation:ty2 .9s steps(%(s2)d,end) 4s both}
.car-ty2{animation:on .01s linear 4s both}
.ok{animation:in .2s ease-out 5.15s both}
.cur{animation:in .01s linear 5.15s both,blink 1.1s steps(1) 5.2s infinite}
.st-wait{opacity:0;animation:wait 5.2s linear both}
.st-ok{animation:in .35s ease-out 5.2s both}
.seal{transform:rotate(-11deg);animation:stamp .55s cubic-bezier(.2,1.5,.35,1) 5.35s both}
.tick{stroke-dasharray:100;animation:draw .35s ease-out 5.65s both}
@keyframes in{from{opacity:0;transform:translateY(3px)}}
@keyframes on{from{opacity:0}}
@keyframes draw{from{stroke-dashoffset:100}to{stroke-dashoffset:0}}
@keyframes ty1{0%%{opacity:1;transform:translateX(0)}99%%{opacity:1;transform:translateX(%(w1)spx)}100%%{opacity:0;transform:translateX(%(w1)spx)}}
@keyframes ty2{0%%{opacity:1;transform:translateX(0)}99%%{opacity:1;transform:translateX(%(w6)spx)}100%%{opacity:0;transform:translateX(%(w6)spx)}}
@keyframes blink{50%%{opacity:0}}
@keyframes wait{0%%,96%%{opacity:1}100%%{opacity:0}}
@keyframes stamp{from{opacity:0;transform:scale(1.7) rotate(-22deg)}to{opacity:1;transform:scale(1) rotate(-11deg)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
""" % dict(mono=MONO, w1=n(w1), w6=n(w6), s1=len(cmd1) + 2, s2=len(cmd2) + 2)

    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %(W)d %(H)d" width="%(W)d" height="%(H)d" role="img" aria-labelledby="t d">
<title id="t">Easin Arafat: I make agents prove their work.</title>
<desc id="d">A terminal reads this profile's certificate with OpenSSL. The subject is Easin Arafat. The issuer is a GitHub Actions workflow, not the subject. The certificate is re-issued nightly and lapses if that stops. Verification returns OK.</desc>
<style>%(css)s</style>
<defs>
<pattern id="dots" width="18" height="18" patternUnits="userSpaceOnUse"><circle cx="1.5" cy="1.5" r=".85" fill="[[dot]]"/></pattern>
<linearGradient id="fade" x1="0" x2="1" y1="0" y2="0"><stop offset=".3" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff" stop-opacity=".9"/></linearGradient>
<mask id="m"><rect x="0" y="41" width="%(W)d" height="170" fill="url(#fade)"/></mask>
<clipPath id="scr"><rect x="16.5" y="%(SY)s" width="727" height="%(SH)s" rx="7"/></clipPath>
</defs>
<rect x=".5" y=".5" width="%(Wm)d" height="%(Hm)d" rx="10" fill="[[bg]]" stroke="[[line2]]"/>
<rect x="0" y="41" width="%(W)d" height="170" fill="url(#dots)" mask="url(#m)"/>
<path d="M1 40.5H759" stroke="[[line]]"/>
%(bar_l)s
%(dot_wait)s%(st_wait)s
%(dot_ok)s%(st_ok)s
%(eyebrow)s
<path d="%(h1)s" fill="[[ink]]"/>
<path d="%(h2)s" fill="[[green]]"/>
%(seal)s
<rect x="16.5" y="%(SY)s" width="727" height="%(SH)s" rx="7" fill="[[screen]]" stroke="[[line]]"/>
<g clip-path="url(#scr)">
%(lines)s
</g>
</svg>
""" % dict(W=W, H=H, Wm=W - 1, Hm=H - 1, SY=n(SY), SH=n(SH), css=css, bar_l=bar_l, dot_wait=dot_wait, st_wait=st_wait,
           dot_ok=dot_ok, st_ok=st_ok, eyebrow=eyebrow, h1=h1, h2=h2, seal=seal, lines="\n".join(lines))
    return T(svg, c)


def typed_cover(x, y, w, cls):
    """A screen-coloured cover with a caret on its leading edge; it steps right to reveal the text."""
    return ('<g class="ty %s"><rect x="%s" y="%s" width="%s" height="22" fill="[[screen]]"/>'
            '<rect class="car car-%s" x="%s" y="%s" width="8.5" height="17" rx="1" fill="[[green]]"/></g>'
            % (cls, n(x), n(y - 16), n(w + 12), cls, n(x), n(y - 13.5)))


def seal_svg(cx, cy):
    """Notary-style seal that stamps in when verification passes."""
    tick = ('<path class="tick" d="M-15 1 L-4 12 L17 -12" fill="none" stroke="[[green]]" stroke-width="5" '
            'stroke-linecap="round" stroke-linejoin="round" pathLength="100"/>')
    label = 'font-size="9.6" font-weight="700" letter-spacing="1.3" text-anchor="middle"'
    return """<g transform="translate(%s %s)"><g class="seal">
<circle r="58" fill="[[bg]]" fill-opacity=".88" stroke="[[green]]" stroke-width="1.6"/>
<circle r="53" fill="none" stroke="[[green]]" stroke-width=".9" stroke-dasharray="1.5 3.2"/>
<circle r="33" fill="none" stroke="[[green]]" stroke-width="1.1"/>
<path id="at" d="M-41 0 A41 41 0 0 1 41 0" fill="none"/>
<path id="ab" d="M-48 0 A48 48 0 0 0 48 0" fill="none"/>
<text %s><textPath href="#at" startOffset="50%%"><tspan fill="[[green]]">COUNTERSIGNED</tspan></textPath></text>
<text %s><textPath href="#ab" startOffset="50%%"><tspan fill="[[green]]">NOT SELF-SIGNED</tspan></textPath></text>
<circle cx="-44.5" cy="0" r="1.7" fill="[[green]]"/><circle cx="44.5" cy="0" r="1.7" fill="[[green]]"/>
%s
</g></g>""" % (n(cx), n(cy), label, label, tick)


# --------------------------------------------------------------------------- gate diagram


def cubic(p0, p1, p2, p3, t):
    u = 1 - t
    return (u ** 3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t ** 3 * p3[0],
            u ** 3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t ** 3 * p3[1])


def ease(t):
    return t * t * (3 - 2 * t)


def gate(c):
    W, H = 760, 308
    lanes = [92, 130, 168, 206]
    labels = ["claude", "codex", "claude", "codex"]
    LX0, GX, REST = 176, 404, 381
    MY = 149
    MX0, MX1 = 480, 716
    reject = 2          # lane index that fails the check
    waiting = 3         # lane whose token rests at the gate in the still picture

    parts, css = [], []
    parts.append('<rect x=".5" y=".5" width="%d" height="%d" rx="10" fill="[[bg]]" stroke="[[line2]]"/>' % (W - 1, H - 1))
    t, _ = mono(24, 31, [("how work reaches main", "muted")], size=13)
    parts.append(t)

    for i, y in enumerate(lanes):
        t, _ = mono(24, y + 4.5, [(labels[i], "ink"), (" wt/%d" % (i + 1), "faint")], size=13)
        parts.append(t)
        parts.append('<path d="M146 %d H%d" stroke="[[line2]]" stroke-width="1.2" stroke-dasharray="2 5" stroke-linecap="round"/>' % (y, GX - 14))
        if i != reject:
            parts.append('<path d="M%d %d C%d %d %d %d %d %d" fill="none" stroke="[[line2]]" stroke-width="1.2"/>'
                         % (GX + 12, y, GX + 46, y, GX + 40, MY, MX0, MY))

    # main
    parts.append('<path d="M%d %d H%d" stroke="[[soft]]" stroke-width="2.6" stroke-linecap="round"/>' % (MX0, MY, MX1 + 10))
    parts.append('<path d="M%d %d l-9 -6 v12 z" fill="[[soft]]"/>' % (MX1 + 22, MY))
    parts.append('<path class="pulse" d="M%d %d h46" stroke="[[green]]" stroke-width="2.6" stroke-linecap="round"/>' % (MX0, MY))
    t, w = mono(0, MY - 15, [("main", "ink", True)], size=13.5)
    parts.append(t.replace('x="0"', 'x="%s"' % n(MX1 + 22 - w)))
    t, w = mono(0, MY + 27, [("only countersigned work lands", "muted")], size=12)
    parts.append(t.replace('x="0"', 'x="%s"' % n(MX1 + 22 - w)))

    # gate
    parts.append('<rect x="%d" y="70" width="24" height="158" rx="12" fill="[[screen]]" stroke="[[green]]" stroke-width="1.5"/>' % (GX - 12))
    for k, ty in enumerate([111, 149, 187]):
        parts.append('<rect x="%d" y="%d" width="8" height="8" rx="2" fill="none" stroke="[[line2]]"/>' % (GX - 4, ty - 4))
        parts.append('<rect class="tk tk%d" x="%d" y="%d" width="8" height="8" rx="2" fill="[[green]]"/>' % (k, GX - 4, ty - 4))
    t, w = mono(0, 56, [("second signer", "green", True)], size=13)
    parts.append(t.replace('x="0"', 'x="%s"' % n(GX - w / 2)))
    t, w = mono(0, 249, [("re-runs the checks itself", "muted")], size=12)
    parts.append(t.replace('x="0"', 'x="%s"' % n(GX - w / 2)))

    # tokens
    Tsec = 9.0
    passing = [i for i in range(len(lanes)) if i != reject]
    for i, y in enumerate(lanes):
        off = i * 1.2
        start, rest = (LX0, y), (REST, y)
        kf = [(0, start, 0), (2 + off, start, 1)]
        for s_ in range(1, 9):
            tt = s_ / 8
            kf.append((2 + off + tt * (24 - off), (LX0 + (REST - LX0) * ease(tt), y), 1))
        kf.append((44, rest, 1))
        if i != reject:
            order = passing.index(i)
            t0, t1 = 45 + order * 4.5, 58 + order * 4.5
            p0, p1, p2, p3 = (GX + 12, y), (GX + 46, y), (GX + 40, MY), (MX0, MY)
            kf.append((t0, p0, 1))
            for s_ in range(1, 11):
                tt = s_ / 10
                kf.append((t0 + tt * (t1 - t0), cubic(p0, p1, p2, p3, tt), 1))
            kf.append((84, (MX1 - 22 - 62 * order, MY), 1))
            kf.append((90, (MX1 - 22 - 62 * order + 14, MY), 0))
            kf.append((100, start, 0))
            base = rest if i == waiting else (MX1 - 62 * order - 60, MY)
        else:
            kf += [(47, (REST - 5, y), 1), (48.5, (REST + 2, y), 1), (50, (REST - 3, y), 1)]
            for s_ in range(1, 7):
                tt = s_ / 6
                kf.append((50 + tt * 14, (REST - 3 - (REST - 3 - 262) * ease(tt), y), 1))
            kf += [(74, (262, y), 1), (80, (262, y), 0), (100, start, 0)]
            base = (262, y)
        name = "tok%d" % i
        css.append("@keyframes %s{%s}" % (name, "".join(
            "%s%%{transform:translate(%spx,%spx);opacity:%s}" % (n(pc), n(x), n(yy), o) for pc, (x, yy), o in kf)))
        css.append(".%s{transform:translate(%spx,%spx);animation:%s %ss linear 6}" % (name, n(base[0]), n(base[1]), name, n(Tsec)))
        ring = '<circle class="ring" r="6" fill="[[bg]]" stroke="[[amber]]" stroke-width="2.2"/>'
        if i != reject:
            verdict = ('<circle class="good" r="7" fill="[[green]]"/>'
                       '<path class="good" d="M-3.2 .2 L-.9 2.6 L3.4 -2.4" fill="none" stroke="[[onaccent]]" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>')
        else:
            verdict = ('<circle class="bad" r="7" fill="[[red]]"/>'
                       '<path class="bad" d="M-2.6 -2.6 L2.6 2.6 M2.6 -2.6 L-2.6 2.6" fill="none" stroke="[[onaccent]]" stroke-width="1.8" stroke-linecap="round"/>')
        parts.append('<g class="%s">%s%s</g>' % (name, ring, verdict))

    t, _ = mono(222, lanes[reject] - 11, [("sent back: tests red", "red")], size=12, cls="back")
    parts.append(t)

    # legend
    ly = 283
    parts.append('<path d="M24 264.5H736" stroke="[[line]]"/>')
    x = 24
    for shape, text in [
        ('<circle r="5.5" fill="[[bg]]" stroke="[[amber]]" stroke-width="2"/>', 'agent says "done" (self-signed)'),
        ('<circle r="6.5" fill="[[green]]"/>', "re-run on the final tree (countersigned)"),
        ('<circle r="6.5" fill="[[red]]"/>', "sent back"),
    ]:
        t, w = mono(x + 18, ly + 4.5, [(text, "muted")], size=12.5)
        parts.append('<g transform="translate(%s %s)">%s</g>%s' % (n(x + 6), ly, shape, t))
        x += 18 + w + 22

    css_all = """
text{font-family:%(mono)s;fill:[[ink]];white-space:pre}
.good,.bad{animation:verdict %(T)ss linear %(N)d}
.ring{opacity:0;animation:ring %(T)ss linear %(N)d}
.tok%(wt)d .ring{opacity:1}
.tok%(wt)d .good{opacity:0}
.tk{animation:tk0 %(T)ss linear %(N)d}
.tk1{animation-name:tk1}.tk2{animation-name:tk2}
.back{animation:back %(T)ss linear %(N)d}
.pulse{opacity:0;animation:pulse %(T)ss linear %(N)d}
@keyframes ring{0%%,44.9%%{opacity:1}45%%,100%%{opacity:0}}
@keyframes verdict{0%%,44.9%%{opacity:0}45%%,100%%{opacity:1}}
@keyframes tk0{0%%,28%%{opacity:0}30%%,92%%{opacity:1}96%%,100%%{opacity:0}}
@keyframes tk1{0%%,33%%{opacity:0}35%%,92%%{opacity:1}96%%,100%%{opacity:0}}
@keyframes tk2{0%%,38%%{opacity:0}40%%,92%%{opacity:1}96%%,100%%{opacity:0}}
@keyframes back{0%%,46%%{opacity:0}49%%,74%%{opacity:1}80%%,100%%{opacity:0}}
@keyframes pulse{0%%,62%%{opacity:0;transform:translateX(0)}66%%{opacity:1;transform:translateX(20px)}86%%{opacity:1;transform:translateX(196px)}90%%,100%%{opacity:0;transform:translateX(204px)}}
%(tok)s
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
""" % dict(mono=MONO, T=n(Tsec), wt=waiting, N=6, tok="\n".join(css))

    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" role="img" aria-labelledby="t d">
<title id="t">How work reaches main</title>
<desc id="d">Four coding agents, each in its own git worktree, report that they are done. A second signer re-runs the checks on the final tree. Three pass and merge into main. One fails and is sent back.</desc>
<style>%s</style>
%s
</svg>
""" % (W, H, W, H, css_all, "\n".join(parts))
    return T(svg, c)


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


def main():
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    not_after = "Dec 25 03:17:00 2026 GMT"
    if "--not-after" in sys.argv:
        not_after = sys.argv[sys.argv.index("--not-after") + 1]
    for c in (DARK, LIGHT):
        (out / ("hero-%s.svg" % c["name"])).write_text(hero(c, not_after))
        (out / ("gate-%s.svg" % c["name"])).write_text(gate(c))
        for name, (m, t) in NUMERALS.items():
            (out / ("%s-%s.svg" % (name, c["name"]))).write_text(numeral(c, m, t))
    for f in sorted(out.glob("*.svg")):
        print("%-28s %6d bytes" % (f.name, f.stat().st_size))


if __name__ == "__main__":
    main()
