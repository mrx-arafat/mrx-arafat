#!/usr/bin/env python3
"""Hacker cut of the README cartoons. Usage: gen_hack.py <out_dir>"""
import base64, os, random, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import gen_assets as ga
import gen_fun as gf
from gen_assets import Face, T, n
from gen_fun import Sheet, bot

J = Path(os.environ.get("MONO_DIR", "fonts"))
class Mono(Face):
    def outline(self, text, size, x=0.0, y=0.0, tracking=0.0, features=None):
        return super().outline(text, size, x, y, tracking, {"calt": False, "liga": False})
ga.FONT_DIR = J
B, XB = Mono("JBM-700.ttf"), Mono("JBM-800.ttf")
gf.BOLD, gf.XBOLD = B, XB

C = dict(gf.DARK, bg="#050907", screen="#07100B", line="#14261C", line2="#234534", ink="#E6F7EC", muted="#86AD97", faint="#5C806C",
         green="#3DFF8B", soft="#8CFFBB", red="#FF4D5E", amber="#FFC44D", onaccent="#04140A", bot="#D3E9DB", bot2="#8DB29D", eye="#06100A",
         suit="#1B2A22", suit2="#2A4034", paper="#06120B", grid="#12301F", bubble="#D3E9DB", onbubble="#06100A", canvas="#050907",
         void="#010302", hood="#2F4A3C", hood2="#1D3026", cyan="#35D7FF")

_text = gf.text
SWAP = {"POLYGRAPH": "WIRETAP: AGENT-02", "BUSTED": "LIE", "YOUR SERVER": "root@your-server"}
def text(face, s, *a, **k):
    if s == "POLYGRAPH" or s == "YOUR SERVER":
        k["tracking"] = .3
    return _text(face, SWAP.get(s, s), *a, **k)
gf.text = text

def bubble(s, fill="bubble", ink="onbubble", size=13, shift=0.0):
    """Square terminal-style callout; tail tip at the local origin."""
    _, w = B.outline(s, size)
    bw, bh = w + 20, size + 14
    x0 = -bw / 2 + shift
    t, _ = _text(B, s, size, x0 + bw / 2, -9 - (bh - size) / 2 - 1.6, ink, "middle")
    return ('<rect x="%s" y="%s" width="%s" height="%s" rx="3" fill="[[%s]]"/><path d="M-6 -9.5 H6 L0 0 Z" fill="[[%s]]"/>%s'
            % (n(x0), n(-9 - bh), n(bw), n(bh), fill, fill, t))
gf.bubble = bubble

HEX = "0123456789ABCDEF$#{}<>/;"
def rain(W, H, seed, op, step=19, mask=""):
    """Falling hex. Glyphs are defined once and reused."""
    rnd = random.Random(seed)
    defs = "".join('<path id="g%d" d="%s"/>' % (i, B.outline(ch, 13)[0]) for i, ch in enumerate(HEX))
    css, cols = [".r{animation:rain 7s linear 18}@keyframes rain{from{transform:translateY(-10px)}to{transform:translateY(%dpx)}}" % (H + 180)], []
    for k, x in enumerate(range(8, W - 8, step)):
        m, dur = rnd.randint(6, 11), rnd.uniform(5, 10)
        L = m * 16
        rest = rnd.randint(0, H)
        gl = "".join('<use href="#g%d" y="%d" opacity="%s"%s/>' % (rnd.randrange(len(HEX)), -16 * j, n(1 if j == 0 else .75 * (1 - j / m)),
                     ' fill="[[ink]]"' if j == 0 else "") for j in range(m))
        cols.append('<g transform="translate(%d 0)"><g class="r r%d">%s</g></g>' % (x, k, gl))
        css.append(".r%d{transform:translateY(%dpx);animation-duration:%ss;animation-delay:-%ss;animation-iteration-count:%d}"
                   % (k, rest, n(dur), n(rnd.uniform(0, dur)), round(132 / dur)))
    return defs, "\n".join(css), '<g fill="[[green]]" opacity="%s"%s>%s</g>' % (op, mask, "".join(cols))

SCAN = '<pattern id="sl" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1.4" fill="#000" opacity=".15"/></pattern>'
def scan(W, H):
    return '<rect x="1" y="1" width="%d" height="%d" rx="13" fill="url(#sl)"/>' % (W - 2, H - 2)

def hacker(angry="", eyes="heyes"):
    """Hooded operator behind a laptop. Origin: floor, centre of the desk."""
    st, _ = _text(XB, ">_", 17, 0, -79, "green", "middle")
    p = ['<ellipse cx="0" cy="-138" rx="78" ry="70" fill="url(#halo)"/>',
         '<g class="breathe">',
         '<path d="M-62 -58 C-62 -100 -44 -112 -24 -118 H24 C44 -112 62 -100 62 -58 Z" fill="[[hood2]]"/>',
         '<path d="M-37 -106 C-46 -152 -28 -184 2 -190 C30 -184 46 -152 37 -106 C20 -96 -20 -96 -37 -106 Z" fill="[[hood]]"/>',
         '<path d="M-24 -112 C-31 -146 -18 -168 0 -170 C18 -168 31 -146 24 -112 C14 -103 -14 -103 -24 -112 Z" fill="[[void]]" stroke="[[line2]]" stroke-width="2"/>',
         '<g class="%s"><path d="M-16 -143 L-4 -138 L-5 -133 L-15 -134.5 Z M16 -143 L4 -138 L5 -133 L15 -134.5 Z" fill="[[green]]"/>' % eyes]
    if angry:
        p.append('<path class="%s" d="M-16 -143 L-4 -138 L-5 -133 L-15 -134.5 Z M16 -143 L4 -138 L5 -133 L15 -134.5 Z" fill="[[red]]"/>' % angry)
    p += ['</g>', '<path d="M-12 -103 V-88 M12 -103 V-90" stroke="[[bot2]]" stroke-width="2" stroke-linecap="round"/>',
          '</g>',
          '<g class="hl"><path d="M-58 -84 Q-66 -66 -50 -62" fill="none" stroke="[[hood]]" stroke-width="13" stroke-linecap="round"/></g>',
          '<g class="hr"><path d="M58 -84 Q66 -66 50 -62" fill="none" stroke="[[hood]]" stroke-width="13" stroke-linecap="round"/></g>',
          '<rect x="-39" y="-108" width="78" height="50" rx="5" fill="[[suit2]]" stroke="[[green]]" stroke-opacity=".55" stroke-width="1.4"/>', st,
          '<rect x="-92" y="-58" width="184" height="7" rx="3" fill="[[suit2]]"/><path d="M-80 -51 V0 M80 -51 V0" stroke="[[suit2]]" stroke-width="6"/>']
    return "".join(p)

HCSS = """
.breathe{animation:breathe 1.6s ease-in-out 82 alternate}
.hl{animation:tap .17s ease-in-out 770 alternate}.hr{animation:tap .21s ease-in-out 620 alternate}
@keyframes breathe{to{transform:translateY(1.6px)}}
@keyframes tap{to{transform:translateY(-3px)}}
.bob{animation:bob .46s ease-in-out 286 alternate}.b2 .bob{animation-delay:-.2s}.b3 .bob{animation-delay:-.33s}
.eyes{animation:blink 3.6s linear 36}
@keyframes bob{to{transform:translateY(-2.6px)}}
@keyframes blink{0%,94%,100%{transform:scaleY(1)}96.5%{transform:scaleY(.12)}}
"""
HALO = '<radialGradient id="halo"><stop offset="0" stop-color="[[green]]" stop-opacity=".34"/><stop offset="1" stop-color="[[green]]" stop-opacity="0"/></radialGradient>'
RM = "\n@media (prefers-reduced-motion:reduce){*{animation:none!important}}\n"

def wrap(W, H, title, desc, css, defs, body, comment=""):
    return T("""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" role="img" aria-labelledby="t d">
<title id="t">%s</title>
<desc id="d">%s</desc>
%s<style>%s%s</style>
<defs>%s%s%s<clipPath id="card"><rect x="1" y="1" width="%d" height="%d" rx="13"/></clipPath></defs>
<rect x=".5" y=".5" width="%d" height="%d" rx="14" fill="[[bg]]" stroke="[[line2]]"/>
<g clip-path="url(#card)">
%s
%s</g>
</svg>
""" % (W, H, W, H, title, desc, comment, css, RM, SCAN, HALO, defs, W - 2, H - 2, W - 1, H - 1, body, scan(W, H)), C)

def hero():
    W, H, GY = 760, 452, 414
    CX, Q, DX, HX = 330, [246, 168, 90], 448, 632
    S = Sheet(11.0, 12); L = []
    defs, rcss, r = rain(W, H, 7, .5, mask=' mask="url(#rm)"')
    defs += ('<linearGradient id="rg" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".22"/><stop offset=".36" stop-color="#fff" stop-opacity=".2"/>'
             '<stop offset=".55" stop-color="#fff" stop-opacity=".62"/><stop offset="1" stop-color="#fff" stop-opacity=".3"/></linearGradient>'
             '<mask id="rm"><rect width="760" height="452" fill="url(#rg)"/></mask>'
             '<linearGradient id="door" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="[[green]]" stop-opacity=".5"/><stop offset="1" stop-color="[[green]]" stop-opacity=".06"/></linearGradient>')
    L.append(r)
    # prompt + headline, with short RGB-split glitches
    a, w = _text(XB, "root@arafat:~#", 13, 30, 48, "green"); L.append(a)
    a, w2 = _text(B, "whoami", 13, 30 + w + 8, 48, "ink"); L.append(a)
    a, _ = _text(B, "Easin Arafat / appsec at Startise / builds TermStream and Yoke", 12, 30, 70, "muted"); L.append(a)
    h1, _ = XB.outline("I run a fleet of AI agents.", 42, 28, 122, tracking=-.4)
    h2, hw = XB.outline("Bad code gets the boot.", 42, 28, 172, tracking=-.4)
    defs += '<path id="h" d="%s"/><path id="h2" d="%s"/>' % (h1, h2)
    defs += '<clipPath id="s1"><path d="M0 92H760V104H0Z M0 146H760V157H0Z"/></clipPath><clipPath id="s2"><path d="M0 110H760V122H0Z M0 162H760V175H0Z"/></clipPath>'
    L.append('<use href="#h" fill="[[ink]]"/><use href="#h2" fill="[[green]]"/><rect class="cur" x="%s" y="140" width="20" height="36" fill="[[green]]"/>' % n(28 + hw + 10))
    for cls, col, cl in [("gl1", "red", "s1"), ("gl2", "cyan", "s2")]:
        L.append('<g class="%s"><g clip-path="url(#%s)"><rect y="88" width="760" height="90" fill="[[bg]]"/><g transform="translate(%d 0)"><use href="#h" fill="[[%s]]"/><use href="#h2" fill="[[%s]]"/></g>'
                 '<g transform="translate(%d 0)" ><use href="#h" fill="[[ink]]"/><use href="#h2" fill="[[green]]"/></g></g></g>' % (cls, cl, 9 if cls == "gl1" else -9, col, col, 5 if cls == "gl1" else -5))

    # main: the vault
    glow = S.show([(5.45, 6.2)], ramp=.15)
    lab, _ = _text(XB, "main", 13, DX, GY - 137, "green", "middle")
    L.append('<g transform="translate(%d %d)"><rect x="-34" y="-126" width="68" height="126" rx="4" fill="[[screen]]" stroke="[[line2]]" stroke-width="2"/>'
             '<rect x="-27" y="-119" width="54" height="119" fill="url(#door)"/><rect class="%s" x="-27" y="-119" width="54" height="119" fill="[[green]]" fill-opacity=".5"/>'
             '<path d="M-34 -150 h-6 v18 h6 M34 -150 h6 v18 h-6" fill="none" stroke="[[green]]" stroke-width="1.8"/></g>%s' % (DX, GY, glow, lab))
    m, _ = _text(XB, "+1 merged", 12, 0, 0, "soft", "middle")
    L.append('<g class="%s">%s</g>' % (S.move([(0, dict(x=DX, y=GY - 158, o=0)), (5.5, dict(o=0)), (5.7, dict(y=GY - 162, o=1)), (6.5, dict(y=GY - 172, o=1)), (6.8, dict(y=GY - 178, o=0)), (11, dict(y=GY - 158))],
             dict(x=DX, y=GY - 162, o=0)), m))
    L.append('<path d="M24 %d H736" stroke="[[line2]]" stroke-width="2.4" stroke-linecap="round"/>' % GY)

    # checkpoint: target brackets, red when a check fails
    br = "M%d %d v-10 h10 M%d %d v-10 h-10 M%d %d v10 h10 M%d %d v10 h-10" % (CX - 32, GY - 84, CX + 50, GY - 84, CX - 32, GY - 14, CX + 50, GY - 14)
    bad = S.show([(6.4, 7.5), (8.9, 10.1)], ramp=.05)
    L.append('<path d="%s" fill="none" stroke="[[green]]" stroke-width="2.4"/><path class="%s" d="%s" fill="none" stroke="[[red]]" stroke-width="3"/>' % (br, bad, br))
    sc = S.move([(0, dict(x=CX - 28, o=0)), (3.55, dict()), (3.6, dict(o=1)), (3.95, dict(x=CX + 44)), (4.3, dict(x=CX - 28)), (4.35, dict(o=0)),
                 (5.65, dict()), (5.7, dict(o=1)), (6.05, dict(x=CX + 44)), (6.4, dict(x=CX - 28)), (6.45, dict(o=0)), (11, dict())], dict(x=CX, o=0))
    L.append('<g class="%s"><rect x="-8" y="%d" width="16" height="90" fill="[[green]]" opacity=".18"/><rect x="-1.5" y="%d" width="3" height="90" fill="[[green]]"/></g>' % (sc, GY - 92, GY - 92))

    # the operator, his wall of screens
    code = lambda x, cls: ('<g transform="translate(%d %d)"><rect width="62" height="58" rx="4" fill="[[screen]]" stroke="[[line2]]" stroke-width="2"/><svg x="3" y="3" width="56" height="52"><g class="%s">%s</g></svg></g>'
        % (x, GY - 166, cls, "".join('<path d="M%d %d h%d" stroke="[[%s]]" stroke-width="3" opacity=".85"/>' % (4 + 6 * (j % 3), 5 + 8 * j, [30, 18, 38, 24, 12, 34][j % 6], ["green", "faint", "soft", "green"][j % 4]) for j in range(18))))
    L += [code(HX - 100, "sc"), code(HX + 38, "sc scb")]
    angry = S.show([(6.75, 7.6), (9.3, 10.2)], ramp=.05)
    L.append('<g transform="translate(%d %d)">%s</g>' % (HX, GY, hacker(angry)))
    for s_, sp, rest, f in [("prove it.", [(2.6, 3.9)], 1, "green"), ("kill -9 agent-02", [(6.55, 7.7)], 0, "red"), ("nice try.", [(9.05, 10.2)], 0, "green")]:
        L.append('<g class="%s">%s</g>' % (S.pop(sp, HX - 26, GY - 188, rest), bubble(s_, f, "onaccent", 14, shift=-34)))

    def walk(a, b, t0, t1, k=4):
        return [(t0 + (t1 - t0) * i / k, dict(x=a + (b - a) * (i / k) ** 2 * (3 - 2 * i / k))) for i in range(1, k + 1)]
    def derez(t0):
        return [(t0 + .07 * i, dict(x=CX + d, o=o)) for i, (d, o) in enumerate([(0, 1), (-7, .4), (6, 1), (-4, .3), (9, .9), (-9, .2), (0, 0)])]
    fa = [(0, dict(x=-60, y=GY, o=1))] + walk(-60, Q[0], 0, .8) + [(3.0, dict(x=Q[0]))] + walk(Q[0], CX, 3, 3.5) + [(4.7, dict(x=CX))] + walk(CX, DX - 4, 4.7, 5.6) + \
         [(5.62, dict(o=1)), (5.85, dict(x=DX, s=.82, o=0)), (10.98, dict()), (11, dict(x=-60, s=1))]
    fb = [(0, dict(x=-140, y=GY, o=1))] + walk(-140, Q[1], .1, .9) + [(3.1, dict(x=Q[1]))] + walk(Q[1], Q[0], 3.1, 3.6) + [(5, dict(x=Q[0]))] + walk(Q[0], CX, 5, 5.5) + [(6.95, dict(x=CX))] + derez(7.0) + [(10.98, dict()), (11, dict(x=-140))]
    fc = [(0, dict(x=-220, y=GY, o=1))] + walk(-220, Q[2], .2, 1) + [(3.1, dict(x=Q[2]))] + walk(Q[2], Q[1], 3.1, 3.6) + [(5, dict(x=Q[1]))] + walk(Q[1], Q[0], 5, 5.5) + [(7.6, dict(x=Q[0]))] + walk(Q[0], CX, 7.6, 8.1) + [(9.55, dict(x=CX))] + derez(9.6) + [(10.98, dict()), (11, dict(x=-220))]
    ba, bc = S.show([(4.3, 11)], ramp=.05), S.show([(8.5, 11)], ramp=.05)
    bd = S.move([(0, dict(s=0, o=0)), (8.48, dict(), "cubic-bezier(.2,1.8,.4,1)"), (8.72, dict(s=1, o=1)), (10.98, dict()), (11, dict(s=0, o=0))], dict(s=1, o=0))
    for fr, q, k, body in [(fa, Q[0], "b1", bot("bob", bulb_cls=ba)), (fb, Q[1], "b2", bot("bob")), (fc, Q[2], "b3", bot("bob", badge_cls=bd, bulb_cls=bc))]:
        L.append('<g class="%s"><g class="%s">%s</g></g>' % (k, S.move(fr, dict(x=q, y=GY)), body))
    # process killed: the body bursts into hex
    rnd = random.Random(3)
    for i in range(22):
        sx, sy = CX + rnd.uniform(-16, 34), GY - rnd.uniform(6, 78)
        dx, dy = rnd.uniform(-58, 58), rnd.uniform(-64, 14)
        fr = [(0, dict(x=sx, y=sy, o=0))]
        for t0 in (7.15, 9.75):
            fr += [(t0 - .01, dict(x=sx, y=sy, o=0)), (t0, dict(o=1), "cubic-bezier(.1,.7,.4,1)"), (t0 + .75, dict(x=sx + dx, y=sy + dy, o=0))]
        fr.append((11, dict(x=sx, y=sy)))
        L.append('<g class="%s"><use href="#g%d" fill="[[%s]]"/></g>' % (S.move(fr, dict(x=sx, y=sy, o=0)), rnd.randrange(16), "red" if i % 3 else "ink"))
    for s_, sp, x in [("done!", [(1.1, 2.5)], Q[0]), ("done!!", [(1.45, 2.5)], Q[1]), ("trust me", [(1.8, 2.6)], Q[2])]:
        L.append('<g class="%s">%s</g>' % (S.pop(sp, x - 4, GY - 86, 1), bubble(s_, size=12, shift=-14)))
    for s_, sp, f in [("tests: green", [(4.3, 4.8)], "green"), ("tests: red", [(6.0, 6.95)], "red"), ("I approved it", [(8.3, 9.4)], "bubble")]:
        L.append('<g class="%s">%s</g>' % (S.pop(sp, CX - 4, GY - 98, 0), bubble(s_, f, "onbubble", 12)))

    css = HCSS + rcss + S.css() + """
.cur{animation:cb 1.06s steps(1) 124}@keyframes cb{50%{opacity:0}}
.gl1{opacity:0;animation:g1 5.5s steps(1) 24}.gl2{opacity:0;animation:g2 5.5s steps(1) 24}
@keyframes g1{0%,100%{opacity:0}36%{opacity:1}37.2%{opacity:0}38.4%{opacity:1}39.4%{opacity:0}64%{opacity:1}65%{opacity:0}}
@keyframes g2{0%,100%{opacity:0}36.6%{opacity:1}37.8%{opacity:0}38.8%{opacity:1}40%{opacity:0}64.6%{opacity:1}65.6%{opacity:0}}
.sc{animation:sc 4.8s linear 28}.scb{animation-duration:3.4s;animation-iteration-count:39}@keyframes sc{to{transform:translateY(-96px)}}
.heyes{animation:he 11s ease-in-out 12}
@keyframes he{0%,6%{transform:translateX(0)}12%,42%{transform:translateX(-4px)}48%,52%{transform:translateX(-2px)}56%,94%{transform:translateX(-4px)}100%{transform:translateX(0)}}
"""
    return wrap(W, H, "Easin Arafat: I run a fleet of AI agents. Bad code gets the boot.",
                "A cartoon over falling hex code. Three small robots queue at a scanner, each holding a sign that says done. A hooded hacker with glowing eyes types at a laptop and says prove it. The first robot passes and walks into a door marked main. The second fails its tests, the hacker runs kill -9, and it bursts into hex. The third approves its own work, hears nice try, and is killed too.",
                css, defs, "\n".join(L))

def restyle(svg, W, H, seed, op):
    """Drop rain and scanlines into a cartoon drawn by gen_fun."""
    defs, css, r = rain(W, H, seed, op)
    i = svg.index("</style>"); svg = svg[:i] + T(css, C) + RM + svg[i:]
    i = svg.index("/>", svg.index('<rect x=".5"')) + 2
    svg = svg[:i] + T('<defs>%s%s<clipPath id="cd"><rect x="1" y="1" width="%d" height="%d" rx="13"/></clipPath></defs><g clip-path="url(#cd)">%s</g>' % (defs, SCAN, W - 2, H - 2, r), C) + svg[i:]
    return svg.replace("</svg>", scan(W, H) + "</svg>")

def polygraph():
    s = restyle(gf.polygraph(C), 760, 132, 5, .16)
    # green trace, red only where the agent is lying
    m = re.search(r'<path d="(M[^"]+)" fill="none" stroke="%s" stroke-width="2"[^>]*/>' % C["red"], s)
    X = lambda t: 322 + 394 * t / 7.6
    clip = "".join('<rect x="%s" y="20" width="%s" height="96"/>' % (n(X(t)), n(394 * .85 / 7.6)) for t in (.25, 2.25, 4.25, 6.25))
    a = m.group(0)
    return s.replace(a, '<clipPath id="lie">%s</clipPath>' % clip + a.replace(C["red"], C["green"]) + '<g clip-path="url(#lie)">' + a.replace('stroke-width="2"', 'stroke-width="2.6"') + "</g>")

def footer():
    W, H, GY = 760, 176, 152
    S = Sheet(7.0, 18)
    defs, rcss, r = rain(W, H, 11, .18)
    peek = S.move([(0, dict(x=150, y=GY)), (1.0, dict(), "cubic-bezier(.3,1.4,.5,1)"), (1.35, dict(y=GY - 38)), (3.4, dict()), (3.5, dict(y=GY - 42)), (3.62, dict(y=GY)), (7, dict())], dict(x=150, y=GY - 38))
    lab, _ = _text(B, "/dev/null", 11, 150, GY - 25, "muted", "middle")
    L = [r, '<g class="%s"><g transform="translate(-20 -30)"><path d="M0 0 V-34" stroke="[[bot2]]" stroke-width="2.2"/><g transform="translate(0 -34)"><path class="wave" d="M0 0 h20 l-5 6.5 l5 6.5 h-20z" fill="[[green]]"/></g></g>%s</g>'
         % (peek, bot("still", eyes_cls="shifty", sign=False)),
         '<rect x="110" y="%d" width="80" height="58" rx="3" fill="[[screen]]" stroke="[[line2]]" stroke-width="2"/>%s' % (GY - 58, lab),
         '<path d="M24 %d H736" stroke="[[line2]]" stroke-width="2.4" stroke-linecap="round"/>' % GY]
    ang = S.show([(3.05, 4.4)], ramp=.05)
    L.append('<g transform="translate(620 %d) scale(.66)">%s</g>' % (GY, hacker(ang)))
    L.append('<g class="%s">%s</g>' % (S.pop([(3.1, 4.5)], 582, GY - 92, 0), bubble("I saw that.", "green", "onaccent", 13, shift=-46)))
    css = HCSS + rcss + S.css() + """
.shifty{animation:shifty 7s ease-in-out 18}.wave{animation:wave .5s ease-in-out 252 alternate}
.heyes{animation:he 7s steps(1) 18}@keyframes he{0%,100%{transform:translateX(0)}43%{transform:translateX(-5px)}66%{transform:translateX(0)}}
@keyframes shifty{0%,22%{transform:translateX(0)}28%,40%{transform:translateX(5px)}44%,100%{transform:translateX(0)}}
@keyframes wave{to{transform:skewY(-10deg)}}
"""
    return wrap(W, H, "A stowaway and a hacker", "A cartoon. A small robot pops up from a box labelled /dev/null waving a little flag. A hooded hacker at a laptop says I saw that, and the robot ducks back down.",
                css, defs, "\n".join(L), "<!-- you opened the hacker. good instinct. %s -->\n" % base64.b64encode(gf.FLAG.encode()).decode())

def main():
    out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
    w = lambda k, s: (out / (k + ".svg")).write_text(s)
    w("hacker", hero()); w("wiretap", polygraph()); ts = restyle(gf.termstream(C), 760, 196, 9, .16)
    ts, k = re.subn(r'<rect x="1" y="167" width="758" height="28" fill="([^"]+)"/>', r'<path d="M1 167H759V181A14 14 0 0 1 745 195H15A14 14 0 0 1 1 181Z" fill="\1"/>', ts)
    assert k == 1
    w("termstream", ts); w("stowaway", footer())
    ga.DISPLAY = XB; ga.DISPLAY_MED = B
    for c in (gf.DARK, gf.LIGHT):
        for k, (m, t) in ga.NUMERALS.items():
            w("%s-%s" % (k, c["name"]), ga.numeral(dict(c), m, t))
    for f in sorted(out.glob("*.svg")): print(f.name, f.stat().st_size)
if __name__ == "__main__":
    main()
