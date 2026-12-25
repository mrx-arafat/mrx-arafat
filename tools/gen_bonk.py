#!/usr/bin/env python3
"""BONK cut: banner and footer. Usage: gen_bonk.py <assets_dir>"""
import base64, math, random, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import gen_hack as g, gen_kick as k
from gen_hack import XB, B, HCSS, bubble, rain, wrap, Sheet, n, C
tx = g._text
C.update(jean="#4C86FF", jean2="#2F5FCB")
LINE1, LINE2 = "Hacker. Builder.", "Part-time philosopher."
PACE = .87  # below 1 plays faster
Z = 1.45   # the bug's size

def raw(S, frames, rest):
    name = S._name()
    S.rules.append("@keyframes %s{%s}" % (name, "".join("%s%%{transform:%s%s}" % (n(100 * f[0] / S.T), f[1], ";animation-timing-function:" + f[2] if len(f) > 2 else "") for f in frames)))
    S.rules.append(".%s{transform:%s;animation:%s %ss linear %d}" % (name, rest, name, n(S.T), S.loops))
    return name

PANTS = ('<path d="M-19 -29 H19 L18 -3 H4 L0 -15 L-4 -3 H-18 Z" fill="[[jean]]"/><path d="M-19 -29 H19 V-25 H-19 Z" fill="[[jean2]]"/><path d="M-18 -6 h14 M4 -6 h14" stroke="[[jean2]]" stroke-width="2"/>'
         '<rect x="-14.5" y="-23.5" width="29" height="8.6" rx="1.5" fill="#fff"/>' + tx(XB, "TESTED", 7, 0, -16.7, "eye", "middle")[0])

def bug(paper="", pants="", shock="", walk="leg", free=""):
    legs = '<path class="%s" d="M-9 -16 V-2 h-5" fill="none" stroke="[[bug2]]" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><path class="%s alt" d="M9 -16 V-2 h5" fill="none" stroke="[[bug2]]" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>' % (walk, walk)
    box = '<path d="M-18 -30 H18 L17 -13 H3 L0 -18 L-3 -13 H-17 Z" fill="#fff"/><path d="M-18 -30 H18 V-27 H-18 Z" fill="[[red]]"/>' + "".join('<circle cx="%s" cy="%s" r="1.9" fill="[[red]]"/>' % p for p in [(-13, -22), (-7, -18), (-4, -24), (3, -21.5), (8, -17), (12, -23)])
    pap = ('<g class="%s"><path d="M17 -38 L24 -47" stroke="[[bug2]]" stroke-width="3.6" stroke-linecap="round"/><g transform="translate(-7 0) rotate(8 34 -64)"><rect x="20" y="-86" width="32" height="40" rx="2.5" fill="[[ink]]"/><path d="M25 -79 h16 M25 -73 h21 M25 -61 h12 M25 -55 h18" stroke="[[bot2]]" stroke-width="2.4"/><path d="M25 -67 q2.5 -3 5 0 t5 0 t5 0 t5 0" fill="none" stroke="[[red]]" stroke-width="2.4"/></g></g>' % paper) if paper else ""
    sh = '<g class="%s"><ellipse cx="4" cy="-33.5" rx="5" ry="5.5" fill="[[eye]]"/><path d="M-10 -38 h20 v3 h-20z" fill="[[bug]]"/><ellipse cx="4" cy="-32.5" rx="4" ry="4.6" fill="[[eye]]"/><circle cx="-14" cy="-38" r="3" fill="[[red]]" opacity=".6"/></g>' % shock if shock else ""
    return (legs + '<g>' + box + '</g>' + ('<g class="%s">%s</g>' % (pants, PANTS) if pants else "") + pap +
        '<path d="M-7 -58 Q-11 -68 -16 -69 M8 -58 Q12 -68 16 -69" fill="none" stroke="[[bug2]]" stroke-width="2.4" stroke-linecap="round"/><circle cx="-16" cy="-69" r="2.8" fill="[[amber]]"/><circle cx="16" cy="-69" r="2.8" fill="[[amber]]"/>'
        '<ellipse cx="0" cy="-44" rx="21" ry="17" fill="[[bug]]"/><g transform="translate(-19 -39)"><path class="fl" d="M0 0 L-9 8" stroke="[[bug2]]" stroke-width="3.8" stroke-linecap="round"/></g>'
        + ('<g class="%s"><g transform="translate(19 -39)"><path class="fl alt" d="M0 0 L9 8" stroke="[[bug2]]" stroke-width="3.8" stroke-linecap="round"/></g></g>' % free if free else '<path d="M18 -39 L24 -45" stroke="[[bug2]]" stroke-width="3.8" stroke-linecap="round"/>' if not paper else "") +
        '<circle cx="-4" cy="-49" r="7" fill="#fff"/><circle cx="11" cy="-49" r="8" fill="#fff"/><g class="beyes"><circle cx="-2" cy="-49.5" r="3" fill="[[eye]]"/><circle cx="13" cy="-49.5" r="3.4" fill="[[eye]]"/></g>'
        '<path d="M-7 -38.5 Q4 -27 15 -38.5 Z" fill="[[eye]]"/><path d="M1 -38 h5 v3.6 h-5z" fill="#fff"/>' + sh)

def word(s, size, fill="[[amber]]", ink="[[eye]]"):
    d, w = XB.outline(s, size); d, _ = XB.outline(s, size, -w / 2, size * .36)
    pts = []
    for i in range(28):
        a = i / 28 * 2 * math.pi; r = 1.0 if i % 2 == 0 else .74
        pts.append("%s %s" % (n(math.cos(a) * r * (w * .5 + 38)), n(math.sin(a) * r * (size * .5 + 32))))
    return '<path d="M%sZ" fill="%s" stroke="#fff" stroke-width="3" stroke-linejoin="round"/><path d="%s" fill="%s"/>' % (" L".join(pts), fill, d, ink)

ARM = '<path d="M0 0 V%d" stroke="[[hood]]" stroke-width="15" stroke-linecap="round"/><circle cx="0" cy="%d" r="8.5" fill="[[bot]]"/>'
KEYB = ('<g transform="translate(0 116)"><rect x="-13" y="-36" width="26" height="76" rx="4" fill="[[bot2]]" stroke="[[ink]]" stroke-width="1.6"/>' +
        "".join('<rect x="%d" y="%d" width="5.4" height="5.4" rx="1.2" fill="%s"/>' % (-9 + 6.5 * a, -31 + 8 * b, "[[green]]" if (a + b) % 5 == 0 else "[[eye]]") for a in range(3) for b in range(9)) + '</g>')

# ---- smooth motion: tracks are evaluated in Python, sampled finely, then thinned
def track(*keys):
    """Smooth curve through (t, v) keys. A third item '!' marks an impact: arrive at full speed, stop dead."""
    ts, vs = [q[0] for q in keys], [q[1] for q in keys]; m = len(keys)
    sl = [(vs[i + 1] - vs[i]) / (ts[i + 1] - ts[i]) for i in range(m - 1)]
    tan = [0.0] * m
    for i in range(1, m - 1):
        a, b = sl[i - 1], sl[i]
        tan[i] = 0.0 if a * b <= 0 else 2 * a * b / (a + b)
    hit = [len(q) > 2 for q in keys]
    def f(t):
        if t <= ts[0]: return vs[0]
        if t >= ts[-1]: return vs[-1]
        i = max(j for j in range(m) if ts[j] <= t); h = ts[i + 1] - ts[i]; u = (t - ts[i]) / h
        a, b = (0.0 if hit[i] else tan[i]) * h, (sl[i] * 1.9 if hit[i + 1] else tan[i + 1]) * h
        return (2*u**3 - 3*u*u + 1) * vs[i] + (u**3 - 2*u*u + u) * a + (3*u*u - 2*u**3) * vs[i + 1] + (u**3 - u*u) * b
    return f

def rot(x, y, deg):
    a = math.radians(deg); return x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)

def bake(S, f, rest_t, tol=(.3, .3, .5, .006, .006, .04)):
    """f(t) -> (x, y, rotation, scale x, scale y, opacity)."""
    N = round(S.T * 50); P = [(S.T * i / N, f(S.T * i / N)) for i in range(N + 1)]
    keep = {0, N}; st = [(0, N)]
    while st:
        a, b = st.pop(); worst, wi = 1.0, None
        for i in range(a + 1, b):
            u = (i - a) / (b - a); e = max(abs(P[i][1][q] - P[a][1][q] * (1 - u) - P[b][1][q] * u) / tol[q] for q in range(6))
            if e > worst: worst, wi = e, i
        if wi is not None: keep.add(wi); st += [(a, wi), (wi, b)]
    css = lambda v: "transform:translate(%spx,%spx) rotate(%sdeg) scale(%s,%s);opacity:%s" % (n(v[0]), n(v[1]), n(v[2]), "%.3g" % v[3], "%.3g" % v[4], n(v[5]))
    name = S._name()
    S.rules.append("@keyframes %s{%s}" % (name, "".join("%s%%{%s}" % ("%.4g" % (100 * P[i][0] / S.T), css(P[i][1])) for i in sorted(keep))))
    S.rules.append(".%s{%s;animation:%s %ss linear %d}" % (name, css(f(rest_t)), name, n(S.T), S.loops))
    return name

def elbow(sx, sy, hx, hy, l, side):
    dx, dy = hx - sx, hy - sy; d = max(1e-3, math.hypot(dx, dy)); c = min(d, 2 * l - .5)
    hx, hy = sx + dx / d * c, sy + dy / d * c; q = math.sqrt(max(0, l * l - c * c / 4))
    ex, ey = (sx + hx) / 2 - dy / d * q * side, (sy + hy) / 2 + dx / d * q * side
    return ex, ey, hx, hy
def unwrap(f, T):
    N = 1400; out = []; last = None
    for i in range(N + 1):
        a = f(T * i / N)
        if last is not None:
            while a - last > 180: a -= 360
            while a - last < -180: a += 360
        out.append(a); last = a
    return lambda t: out[min(N, max(0, round(t / T * N)))]

def hero():
    W, H, GY, HX, DX = 760, 476, 438, 530, 676
    SX, SY = HX - 26, GY - 102            # shoulder
    BX = 384                              # where he stops
    BO, GR, YK, K = 5.0, 6.5, 8.6, 10.7   # bonk, grab, yank, kick
    TT, RT = 14.0, 3.7
    REL, THROW, DROP = K - .3, 5.72, 9.35
    S = Sheet(TT, 10); L, P = [], []
    defs, rcss, r = rain(W, H, 7, .5, mask=' mask="url(#rm)"')
    defs += ('<linearGradient id="rg" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".22"/><stop offset=".36" stop-color="#fff" stop-opacity=".2"/><stop offset=".55" stop-color="#fff" stop-opacity=".62"/><stop offset="1" stop-color="#fff" stop-opacity=".3"/></linearGradient>'
             '<mask id="rm"><rect width="760" height="476" fill="url(#rg)"/></mask><linearGradient id="door" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="[[green]]" stop-opacity=".5"/><stop offset="1" stop-color="[[green]]" stop-opacity=".06"/></linearGradient>')
    L.append(r)
    a, w = tx(XB, "root@arafat:~#", 13, 30, 48, "green"); L.append(a)
    L.append(tx(B, "whoami", 13, 30 + w + 8, 48, "ink")[0]); L.append(tx(B, "Easin Arafat / appsec at Startise / builds TermStream and Yoke", 12, 30, 70, "muted")[0])
    h1, _ = XB.outline(LINE1, 42, 28, 122, tracking=-.4); h2, hw = XB.outline(LINE2, 42, 28, 172, tracking=-.4)
    defs += '<path id="h" d="%s"/><path id="h2" d="%s"/><clipPath id="s1"><path d="M0 92H760V104H0Z M0 146H760V157H0Z"/></clipPath><clipPath id="s2"><path d="M0 110H760V122H0Z M0 162H760V175H0Z"/></clipPath>' % (h1, h2)
    L.append('<use href="#h" fill="[[ink]]"/><use href="#h2" fill="[[green]]"/><rect class="cur" x="%s" y="140" width="20" height="36" fill="[[green]]"/>' % n(28 + hw + 10))
    for cls, col, d in [("gl1", "red", 1), ("gl2", "cyan", -1)]:
        L.append('<g class="%s"><g clip-path="url(#s%s)"><rect y="88" width="760" height="90" fill="[[bg]]"/><g transform="translate(%d 0)" fill="[[%s]]"><use href="#h"/><use href="#h2"/></g><g transform="translate(%d 0)"><use href="#h" fill="[[ink]]"/><use href="#h2" fill="[[green]]"/></g></g></g>' % (cls, cls[-1], 9 * d, col, 5 * d))
    P.append('<g transform="translate(%d %d)"><rect x="-38" y="-134" width="76" height="134" rx="4" fill="[[screen]]" stroke="[[line2]]" stroke-width="2"/><rect x="-31" y="-127" width="62" height="127" fill="url(#door)"/><path d="M-34 -158 h-6 v18 h6 M34 -158 h6 v18 h-6" fill="none" stroke="[[green]]" stroke-width="1.8"/></g>%s' % (DX, GY, tx(XB, "master", 13, DX, GY - 145, "green", "middle")[0]))
    P.append('<path d="M24 %d H736" stroke="[[line2]]" stroke-width="2.4" stroke-linecap="round"/>' % GY)

    # hacker
    leg_r = track((0, 0), (K - .65, 0), (K - .22, -50), (K - .15, -50), (K, 80, "!"), (K + .13, 105), (K + .5, 97), (K + 1.1, 0), (TT, 0))
    lean_r = track((0, 0), (4.15, 0), (4.5, 4), (4.78, 8), (4.86, 7), (BO, -7, "!"), (5.12, -8), (5.45, -4), (5.75, 3), (6.1, 0), (GR, -5), (7.2, 3), (7.5, 2), (8.05, -4), (8.5, -5), (8.75, 5), (9.3, -2), (9.8, 0), (K - .6, 0), (K - .2, -7), (K, 9, "!"), (K + .5, 8), (K + 1.1, 0), (TT, 0))
    leg = bake(S, lambda t: (0, 0, leg_r(t), 1, 1, 1), RT); lean = bake(S, lambda t: (0, 0, lean_r(t), 1, 1, 1), RT, (.3, .3, .15, 1, 1, 1))
    ang = S.show([(BO - .7, BO + .7), (K - .7, K + 1.4)], ramp=.05)
    man = k.stand(leg, lean, ang)
    both = "M-31 -104 Q-50 -84 -21 -64 M32 -104 Q50 -84 20 -64"; assert man.count(both) == 1
    i = man.index('<path d="' + both); j = man.index("/>", i) + 2
    man = man[:i] + man[j:]
    P.append('<g transform="translate(%d %d)">%s</g>' % (HX, GY, man))

    # everything that moves, as functions of time
    TOP = 65 * Z
    body = lambda x, y, t: (lambda q: (HX + q[0], GY + q[1]))(rot(x, y, lean_r(t)))
    # hacker's left hand: pocket, wind-up, bonk, toss, grab, lift, hold, let go
    out1 = track((0, 0), (4.05, 0), (4.4, 1), (REL + .1, 1), (K + .5, 0), (TT, 0))
    h1x = track((0, BX), (GR + .12, BX), (7.25, 426), (REL, 426), (REL + .22, 436), (K + .5, HX - 14), (TT, HX - 14))
    h1y = track((0, GY - TOP), (GR + .12, GY - TOP), (7.25, GY - 147), (REL, GY - 147), (REL + .22, GY - 156), (K + .5, GY - 66), (TT, GY - 66))
    tug = track((0, 0), (8.1, 0), (8.22, 5), (8.32, 1), (8.44, 9), (8.53, 4), (YK, 12), (YK + .01, 12), (TT, 12))
    dip = track((0, 0), (8.1, 0), (8.22, 4), (8.32, 0), (8.44, 7), (8.53, 2), (YK, 9), (YK + .16, -7), (YK + .36, 3), (YK + .6, 0), (TT, 0))
    # the bonk is a real swing: angle and reach measured from the shoulder (0 down, 90 forward, 180 up)
    ph = track((0, -21), (3.85, -21), (4.1, 20), (4.4, 116), (4.68, 160), (4.8, 170), (4.86, 169), (4.93, 146), (BO, 90, "!"), (BO + .07, 71), (5.24, 88), (5.5, 91), (THROW, 142), (5.95, 158), (TT, 158))
    rh = track((0, 40), (3.85, 40), (4.1, 38), (4.4, 58), (4.68, 88), (4.86, 90), (4.93, 84), (BO, 65), (5.5, 66), (THROW, 90), (5.95, 90), (TT, 90))
    take = track((0, 0), (5.86, 0), (GR, 1), (TT, 1))
    def hand1(t):
        sx, sy = body(-28, -103, t); a = math.radians(ph(t)); px, py = sx - rh(t) * math.sin(a), sy + rh(t) * math.cos(a); w = take(t)
        if w == 0: return px, py
        x, y = h1x(t), h1y(t) + dip(t); o = 1 - out1(t); bx, by = body(-14, -66, t)
        x, y = x + (bx - (HX - 14)) * o, y + (by - (GY - 66)) * o
        return px + (x - px) * w, py + (y - py) * w
    # the visitor hangs from that hand like a pendulum
    def swing(t):
        a = 0 if t < GR + .12 else 11 * math.exp(-1.1 * (t - GR - .12)) * math.sin((t - GR - .12) * 5.2)
        if t > YK: a += 13 * math.exp(-1.5 * (t - YK)) * math.sin((t - YK) * 7)
        w = track((0, 0), (GR + .3, 0), (GR + .8, 1), (REL - .25, 1), (REL, 0), (TT, 0))(t)
        return (a + 2.2 * math.sin(t * 13)) * w
    sq = track((0, 1), (BO, 1), (BO + .06, .66), (BO + .24, 1.2), (BO + .37, .91), (BO + .5, 1.03), (BO + .62, 1), (GR + .12, 1), (GR + .5, 1.07), (7.3, 1), (8.1, 1), (8.22, 1.05), (8.32, 1), (8.44, 1.09), (8.53, 1.03), (YK, 1.14), (YK + .15, .88), (YK + .32, 1.06), (YK + .5, 1), (REL, 1), (K - .03, 1.06), (K, .7), (K + .15, 1), (TT, 1))
    daze = track((0, 0), (BO + .5, 0), (BO + .75, -9), (BO + 1.02, 8), (BO + 1.25, -4), (GR, 0), (TT, 0))
    WALK, HOPS = 2.95, 8
    FAR, STX, STY = 1.1, 84, 222         # where he ends up: a twinkle in the sky
    def bugpos(t):
        sy = sq(t); sx = 1 / math.sqrt(sy) 
        if t < GR + .12:
            u = min(1, max(0, (t - .15) / (WALK - .15))); e = u if u < .8 else .8 + .2 * (1 - (1 - (u - .8) / .2) ** 2) * 1.0
            ph = u * HOPS * math.pi; up = abs(math.sin(ph)) * 15 * (1 if u < 1 else 0)
            return -50 + (BX + 50) * e, GY - up, (6 * math.sin(ph) if u < 1 else 0) + daze(t), Z * sx, Z * sy, 1
        if t < REL:
            hx, hy = hand1(t); a = swing(t); dx, dy = rot(0, TOP * sy, a)
            return hx + dx, hy + dy, a, Z * sx, Z * sy, 1
        hx, hy = hand1(REL); y0 = hy + TOP
        if t < K:
            u = (t - REL) / (K - REL); return hx, y0 + (GY - 12 - y0) * u * u, 0, Z * sx, Z * sy, 1
        q = t - K
        if q < FAR:                      # shrinking into the distance
            u = q / FAR; z = 1 - .95 * u ** 1.15
            return hx + (STX - hx) * u ** .9, GY - 12 + (STY - GY + 12) * (1 - (1 - u) ** 1.9), -1300 * u, Z * sx * z, Z * sy * z, 1
        return (STX, STY, -1300, .07, .07, 0) if t < TT - .05 else (-50, GY, -1300 if t < TT - .02 else 0, Z, Z, 0)
    pap, pon = S.show([(0, BO)], rest=1, ramp=.01), S.show([(0, GR)], rest=1, ramp=.001)
    shock = S.show([(BO, BO + .4), (YK - .5, TT - .1)], ramp=.04)
    P.append('<g class="%s">%s</g>' % (bake(S, bugpos, RT), bug(pap, pon, shock, free=S.show([(BO, TT - .1)], ramp=.01))))
    # his right hand: reaches the waistband, tugs twice, pulls, sets the pants down
    WX, WY = 17, -27
    def waist(t):
        x, y, a, sx, sy, _ = bugpos(t); dx, dy = rot(WX * sx, WY * sy + tug(t), a); return x + dx, y + dy
    w0 = waist(YK)
    h2x = track((YK, w0[0]), (YK + .15, 452), (YK + .3, 453), (9.15, 487), (DROP, 487), (9.55, 500), (10.0, HX + 14), (TT, HX + 14))
    h2y = track((YK, w0[1]), (YK + .15, GY - 47), (YK + .3, GY - 54), (9.15, GY - 45), (DROP, GY + WY * Z), (9.55, GY - 60), (10.0, GY - 66), (TT, GY - 66))
    reach = track((0, 0), (7.4, 0), (8.05, 1), (YK, 1), (TT, 1)); in2 = track((0, 1), (7.4, 1), (8.0, 0), (9.5, 0), (10.0, 1), (TT, 1))
    def hand2(t):
        hx, hy = body(14, -66, t)
        if t < YK:
            w = reach(t); a, b = waist(t) if t > 7.3 else (0, 0)
            return (hx, hy) if w == 0 else (hx + (a - hx) * w, hy + (b - hy) * w - 16 * math.sin(math.pi * w))
        o = in2(t); return h2x(t) + (hx - (HX + 14)) * o, h2y(t) + (hy - (GY - 66)) * o
    pr = lambda t: swing(YK) * math.exp(-6 * (t - YK)) + 15 * math.exp(-3.2 * (t - YK)) * math.sin((t - YK) * 11) * track((0, 1), (9.0, 1), (DROP, 0), (TT, 0))(t)
    def pants(t):
        if t < GR - .02 : return (BX, GY, 0, Z, Z, 0)
        if t < YK:
            x, y, a, sx, sy, _ = bugpos(t); dx, dy = rot(0, tug(t), a); return x + dx, y + dy, a, sx, sy, 1
        tt = min(t, DROP); gx, gy = hand2(tt); a = pr(tt); dx, dy = rot(WX * Z, WY * Z, a)
        return gx - dx, gy - dy, a, Z, Z, 1 if t < TT - .5 else max(0, 1 - (t - TT + .5) / .3)
    P.append('<g class="%s">%s</g>' % (bake(S, pants, RT), PANTS))
    # keyboard: out of the pocket, onto the head, over the shoulder
    kr = track((0, 150), (3.9, 150), (4.15, 178), (4.4, 184), (4.68, 200), (4.82, 222), (4.93, 196), (BO, 91, "!"), (BO + .08, 98), (5.24, 91), (5.5, 88), (THROW, 172), (TT, 172))
    ks = track((0, .05), (3.92, .05), (4.24, 1.06), (4.38, 1), (TT, 1))
    def keyb(t):
        if t < THROW: x, y = hand1(t); return x, y, kr(t), ks(t), ks(t), 1 if t > 3.92 else 0
        q = min(1.0, t - THROW); x, y = hand1(THROW)
        return x + 350 * q, y - 430 * q + 700 * q * q, 172 + 620 * q, 1, 1, 1 if q < .88 else max(0, 1 - (q - .88) / .1)
    P.append('<g class="%s"><g transform="translate(0 -84)">%s</g></g>' % (bake(S, keyb, RT), KEYB))
    # arms: two bones each, solved from shoulder and hand on every sample
    def arm(shx, hand, l, side, ln=lambda t: 1):
        def pose(t):
            sh = body(shx, -103, t); return sh + elbow(*sh, *hand(t), l * ln(t), side(t))
        ang = lambda ax, ay, bx, by: math.degrees(math.atan2(-(bx - ax), by - ay))
        ua = unwrap(lambda t: ang(*pose(t)[:4]), TT); fa = unwrap(lambda t: ang(*pose(t)[2:6]), TT)
        def bone(k_, an): return lambda t: (lambda q: (q[k_], q[k_ + 1], an(t), 1, math.hypot(q[k_ + 2] - q[k_], q[k_ + 3] - q[k_ + 1]) / l, 1))(pose(t))
        up, fo = bake(S, bone(0, ua), RT), bake(S, bone(2, fa), RT)
        hd = bake(S, lambda t: pose(t)[4:6] + (0, 1, 1, 1), RT)
        seg = '<g class="%s"><path d="M0 0 V%d" stroke="[[line2]]" stroke-width="19" stroke-linecap="round"/><path d="M0 0 V%d" stroke="[[hood]]" stroke-width="15" stroke-linecap="round"/></g>'
        return seg % (up, l, l) + '<g class="%s"><circle r="8.5" fill="[[bot]]"/></g>' % hd + seg % (fo, l - 9, l - 9)
    P.append(arm(27, hand2, 60, lambda t: -1, track((0, .7), (7.35, .7), (7.95, 1), (9.4, 1), (10.0, .7), (TT, .7)))); P.append(arm(-28, hand1, 58, track((0, 1), (3.85, 1), (4.3, -1), (6.15, -1), (6.95, 1), (TT, 1)), track((0, .64), (3.85, .64), (4.35, .85), (5.9, .85), (GR, 1.02), (6.75, 1.02), (7.25, .83), (REL, .83), (K + .5, .64), (TT, .64))))
    P.append('<g transform="translate(%d %d)"><g class="%s"><path d="M-19 -72 H17 L22 -54 Q0 -49 -24 -54 Z" fill="[[hood]]" stroke="[[line2]]" stroke-width="1.6"/></g></g>' % (HX, GY, lean))
    hang = (426, GY - 147 + TOP)

    # hits
    head = GY - 60 * Z
    def boom(t, x, y, s_, size, hold=.75, r0=-9, fill="[[amber]]"):
        c = S.move([(0, dict(x=x, y=y, s=.2, r=r0 - 20, o=0)), (t - .01, dict()), (t, dict(o=1), "cubic-bezier(.2,1.7,.4,1)"), (t + .16, dict(s=1.12, r=r0)), (t + .28, dict(s=1)), (t + hold, dict(s=1.03)), (t + hold + .15, dict(s=1.3, o=0)), (TT, dict(s=.2, r=r0 - 20))], dict(x=x, y=y, r=r0, o=0))
        P.append('<g class="%s">%s</g>' % (c, word(s_, size, fill)))
    rnd = random.Random(9)
    def sparks(t, x, y, num, dist):
        ds = {c: "" for c in ("amber", "ink", "green")}
        for i in range(num):
            a = i / num * 2 * math.pi + rnd.uniform(-.1, .1); d = dist * rnd.uniform(.75, 1.2)
            pt = lambda u, v: "%s %s" % (n(math.cos(a) * u - math.sin(a) * v), n(math.sin(a) * u + math.cos(a) * v))
            ds[["amber", "ink", "green"][i % 3]] += "M%sL%sL%sL%sZ" % (pt(d - 13, 0), pt(d, -2.6), pt(d + 15, 0), pt(d, 2.6))
        c = S.move([(0, dict(x=x, y=y, s=.15, o=0)), (t - .01, dict()), (t, dict(o=1), "cubic-bezier(.1,.7,.3,1)"), (t + .32, dict(s=1, r=6)), (t + .46, dict(s=1.12, o=0)), (TT, dict(s=.15, r=0))], dict(x=x, y=y, o=0))
        P.append('<g class="%s">%s</g>' % (c, "".join('<path d="%s" fill="[[%s]]"/>' % (v, k_) for k_, v in ds.items())))
    sparks(BO, BX + 6, head, 16, 112)
    for i in range(8):                  # keycaps leaving the keyboard
        x, y = BX + rnd.uniform(-10, 30), head - 6; dx, dy = rnd.uniform(-150, 90), rnd.uniform(-90, -30)
        c = S.move([(0, dict(x=x, y=y, o=0)), (BO - .01, dict()), (BO, dict(o=1), "cubic-bezier(.2,.7,.5,1)"), (BO + .35, dict(x=x + dx * .6, y=y + dy, r=rnd.randint(-300, 300)), "ease-in"), (BO + .85, dict(x=x + dx, y=GY - 5)), (BO + 1.5, dict()), (BO + 1.8, dict(o=0)), (TT, dict(x=x, y=y, r=0))], dict(x=x, y=y, o=0))
        P.append('<g class="%s"><rect x="-6" y="-6" width="12" height="12" rx="2.5" fill="[[ink]]"/><g transform="translate(-3.6 4.2) scale(.92)"><use href="#g%d" fill="[[eye]]"/></g></g>' % (c, rnd.randrange(16)))
    boom(BO, BX - 92, GY - 158, "BONK!", 36)
    # stars around the head while he sees them
    for i in range(3):
        fr = [(0, dict(x=BX, y=head - 14, o=0)), (BO + .5, dict()), (BO + .55, dict(o=1))]
        for q in range(11):
            a = q / 10 * 2 * math.pi + i * 2.09; fr.append((BO + .56 + q * .085, dict(x=BX + math.cos(a) * 34, y=head - 14 + math.sin(a) * 8)))
        fr += [(BO + 1.46, dict(o=0)), (TT, dict())]
        P.append('<g class="%s"><path d="M0 -6 L1.8 -1.8 L6 0 L1.8 1.8 L0 6 L-1.8 1.8 L-6 0 L-1.8 -1.8 Z" fill="[[amber]]"/></g>' % S.move(fr, dict(x=BX, y=head, o=0)))
    boom(YK + .04, hang[0] - 130, GY - 58, "YOINK!", 25, .75, 7, "[[jean]]")
    sparks(K, hang[0] + 2, GY - 48, 14, 96); boom(K, hang[0] - 70, GY - 62, "POW!", 34, .55, -6, "[[red]]")

    # lines
    say = lambda s_, a, b, x, y, f="bubble", z=13, sh=0, rest=0: P.append('<g class="%s">%s</g>' % (S.pop([(a, b)], x, y, rest), bubble(s_, f, "onbubble" if f == "bubble" else "onaccent", z, sh)))
    say("done!", .7, 1.2, 80, GY - 106, z=12); say("done!!", 1.45, 1.95, 195, GY - 106, z=14); say("DONE!!!", 2.15, 2.85, 320, GY - 108, z=17)
    say("here's your code. 100% tested!", 3.0, BO - .35, BX, GY - 110, sh=-108, rest=1)
    say("oh really?", 3.75, BO - .35, HX - 10, GY - 199, "green", 14, 40)
    say("hey! put me down!", GR + .5, YK - .5, hang[0] - 26, hang[1] - 74, z=12, sh=-80)
    say("As I suspected.", YK + .5, K - .35, HX - 10, GY - 199, "green", 14, 40)
    say("MY PANTS!", YK + .75, K - .35, hang[0] - 26, hang[1] - 74, z=13, sh=-50)
    say("git push --force", K + .1, K + 1.7, HX - 10, GY - 199, "red", 14, 40)
    t1 = K + FAR
    tw = [(0, dict(x=STX, y=STY, s=.1, o=0)), (t1 - .04, dict())]
    for a_, z_ in [(0, 1.9), (.75, 1.1), (1.45, 1.1)]:
        tw += [(t1 + a_ - .03, dict(s=.1, o=1 if a_ else 0)), (t1 + a_, dict(o=1), "ease-out"), (t1 + a_ + .16, dict(s=z_, r=45)), (t1 + a_ + .42, dict(s=.35, r=90))]
    tw += [(TT - .15, dict(s=.35)), (TT - .05, dict(o=0)), (TT, dict(s=.1, r=0))]
    P.append('<g class="%s"><path d="M0 -15 L2.6 -2.6 L15 0 L2.6 2.6 L0 15 L-2.6 2.6 L-15 0 L-2.6 -2.6 Z" fill="#fff"/><circle r="4" fill="[[amber]]"/></g>' % S.move(tw, dict(x=STX, y=STY, o=0)))
    q_ = "can I at least have my pants?"; qw = B.outline(q_, 12)[1] + 20
    P.append('<g class="%s"><path d="M-6 9.5 H6 L0 0 Z" fill="[[bubble]]"/><rect x="-38" y="9" width="%s" height="26" rx="3" fill="[[bubble]]"/>%s</g>'
             % (S.pop([(t1 + .4, TT - .15)], STX, STY + 13, 0), n(qw), tx(B, q_, 12, -28, 26.4, "onbubble")[0]))
    def jolt(t, p): return [(t, dict()), (t + .04, dict(x=-p, y=p * .6)), (t + .09, dict(x=p * .8, y=-p * .5)), (t + .14, dict(x=-p * .5, y=p * .3)), (t + .2, dict(x=p * .3, y=0)), (t + .26, dict(x=0, y=0))]
    shake = S.move([(0, dict())] + jolt(BO, 8) + jolt(K, 10) + [(TT, dict())], dict())
    css = HCSS + rcss + S.css() + """
.fl{animation:fl .19s ease-in-out 740 alternate}@keyframes fl{from{transform:rotate(-24deg)}to{transform:rotate(30deg)}}
.leg{animation:leg .13s linear 1000 alternate}.alt{animation-direction:alternate-reverse}@keyframes leg{from{transform:translateX(-3px)}to{transform:translateX(3px)}}
.beyes{animation:be 14s steps(1) 10}@keyframes be{0%,100%{transform:translate(0,0)}30%{transform:translate(1px,-3px)}39%{transform:translate(-2px,2px)}50%{transform:translate(2px,-3px)}62%{transform:translate(-1px,3.5px)}69%{transform:translate(2px,-3px)}}
.cur{animation:cb 1.06s steps(1) 122}@keyframes cb{50%{opacity:0}}
.gl1{opacity:0;animation:g1 7s steps(1) 20}.gl2{opacity:0;animation:g2 7s steps(1) 20}
@keyframes g1{0%,100%{opacity:0}71%{opacity:1}71.4%{opacity:0}76.6%{opacity:1}78%{opacity:0}79%{opacity:1}80%{opacity:0}}
@keyframes g2{0%,100%{opacity:0}71.4%{opacity:1}72%{opacity:0}77.4%{opacity:1}78.6%{opacity:0}79.4%{opacity:1}80.6%{opacity:0}}
.heyes{animation:he 14s ease-in-out 10}@keyframes he{0%,15%{transform:translate(0,0)}22%,48%{transform:translate(-3px,3px)}55%,75%{transform:translate(-4px,0)}80%,95%{transform:translate(-4px,-2px)}100%{transform:translate(0,0)}}
"""
    css = re.sub(r'(\s)(14|7)s\b', lambda m: m[1] + n(float(m[2]) * PACE) + 's', css)
    return wrap(W, H, "Easin Arafat: Hacker. Builder. Part-time philosopher.",
        "A cartoon over falling hex code. A tiny bug in jeans labelled TESTED scurries in shouting done, done, done and holds up broken code. A hooded hacker bonks it with a keyboard in a burst of sparks, lifts it by the antennae and yanks its jeans off, revealing polka dot boxers. He says as I suspected and boots it off the screen. It shrinks to a twinkle in the sky, which asks for its pants back.",
        css, defs, "\n".join(L) + '<g class="%s">%s</g>' % (shake, "\n".join(P)))

def footer():
    W, H, GY = 760, 232, 208
    S = Sheet(8.0, 16); defs, rcss, r = rain(W, H, 11, .18)
    up = GY - 58
    peek = S.move([(0, dict(x=150, y=GY + 34)), (.8, dict(), "cubic-bezier(.3,1.4,.5,1)"), (1.15, dict(y=up)), (5.2, dict()), (5.3, dict(y=up - 5)), (5.45, dict(y=GY + 34)), (8, dict())], dict(x=150, y=up))
    L = [r, '<clipPath id="bx"><rect x="60" y="0" width="190" height="%d"/></clipPath><g clip-path="url(#bx)"><g class="%s"><path d="M24 -20 V-62" stroke="[[bug2]]" stroke-width="2.4"/><g transform="translate(24 -62)"><path class="wave" d="M0 0 h22 v14 h-22z" fill="#fff"/></g>%s</g></g>' % (GY - 40, peek, bug(walk="still")),
         '<rect x="106" y="%d" width="88" height="62" rx="3" fill="[[screen]]" stroke="[[line2]]" stroke-width="2"/>%s' % (GY - 62, tx(B, "/dev/null", 11, 150, GY - 27, "muted", "middle")[0]),
         '<path d="M24 %d H736" stroke="[[line2]]" stroke-width="2.4" stroke-linecap="round"/>' % GY]
    ang = S.show([(3.5, 5.6)], ramp=.05)
    L.append('<g transform="translate(610 %d) scale(.9)">%s</g>' % (GY, k.stand("", "", ang)))
    # the trophy
    L.append('<g transform="translate(706 %d)"><path d="M0 0 V-92 M-22 -92 H22" stroke="[[bot2]]" stroke-width="3" stroke-linecap="round"/><g transform="translate(0 -88)"><g class="sway"><g transform="translate(0 38) scale(1.3)">%s</g></g></g></g>' % (GY, PANTS))
    L.append('<g class="%s">%s</g>' % (S.pop([(1.6, 3.2)], 176, GY - 118, 1), bubble("pants. please.", size=13, shift=50)))
    L.append('<g class="%s">%s</g>' % (S.pop([(3.5, 5.0)], 562, GY - 138, 1), bubble("show me the tests.", "green", "onaccent", 13, shift=-70)))
    css = HCSS + rcss + S.css() + ".sway{animation:sway 1.4s ease-in-out 92 alternate}@keyframes sway{from{transform:rotate(-5deg)}to{transform:rotate(5deg)}}.wave{animation:wave .5s ease-in-out 256 alternate}@keyframes wave{to{transform:skewY(-10deg)}}"
    return wrap(W, H, "The bug wants its pants back", "A cartoon. The tiny bug pops out of a box labelled /dev/null waving a white flag and says pants, please. The hacker, with the jeans hung up beside him, says show me the tests. The bug ducks back down.",
                css, defs, "\n".join(L), "<!-- you opened the hacker. good instinct. %s -->\n" % base64.b64encode(b"flag{no_proof_no_pants}").decode())

if __name__ == "__main__":
    a = Path(sys.argv[1]); (a / "hacker.svg").write_text(hero()); (a / "stowaway.svg").write_text(footer())
