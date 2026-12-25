#!/usr/bin/env python3
"""The hacker, standing."""
import base64, random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import gen_hack as g
from gen_hack import B, XB, HCSS, bubble, rain, wrap, bot, Sheet, T, n
C = g.C
C.update(bug="#FF7A5C", bug2="#C9482F")
tx = g._text

def stand(leg="", lean="", angry="", eyes="heyes"):
    """The hacker on his feet, facing left. Origin: floor. The near leg swings from the hip."""
    st, _ = tx(XB, ">_", 17, -2, -84, "green", "middle")
    eye = "M-20 -147 L-7 -142 L-8 -136.5 L-19 -138 Z M11 -147 L0 -142 L1 -136.5 L10 -138 Z"
    a = '<path class="%s" d="%s" fill="[[red]]"/>' % (angry, eye) if angry else ""
    return ('<ellipse cx="0" cy="-120" rx="92" ry="84" fill="url(#halo)"/><ellipse cx="0" cy="0" rx="40" ry="4" fill="#000" opacity=".5"/>'
      '<path d="M13 -56 L15 -8" stroke="[[suit2]]" stroke-width="18" stroke-linecap="round"/><path d="M24 0 H-6 q0 -13 12 -13 H24 Z" fill="[[ink]]"/><path d="M25 -2.5 H-7" stroke="[[green]]" stroke-width="4"/>'
      '<g class="' + lean + '"><g class="breathe">'
      '<path d="M-33 -54 C-42 -92 -36 -112 -20 -118 H22 C38 -112 42 -92 34 -54 Q0 -46 -33 -54 Z" fill="[[hood2]]" stroke="[[line2]]" stroke-width="2"/>'
      + st + '<path d="M-19 -70 H17 L22 -54 Q0 -49 -24 -54 Z" fill="[[hood]]"/>'
      '<path d="M-31 -104 Q-50 -84 -21 -64 M32 -104 Q50 -84 20 -64" fill="none" stroke="[[hood]]" stroke-width="14" stroke-linecap="round"/>'
      '<path d="M-38 -112 C-48 -156 -30 -188 2 -194 C31 -188 46 -156 36 -112 C20 -101 -21 -101 -38 -112 Z" fill="[[hood]]"/>'
      '<path d="M-28 -117 C-35 -150 -23 -171 -5 -173 C13 -171 26 -150 20 -117 C10 -108 -17 -108 -28 -117 Z" fill="[[void]]" stroke="[[line2]]" stroke-width="2"/>'
      '<g class="' + eyes + '"><path d="' + eye + '" fill="[[green]]"/>' + a + '</g>'
      '<path d="M-13 -108 V-95 M5 -108 V-97" stroke="[[bot2]]" stroke-width="2" stroke-linecap="round"/></g></g>'
      '<g transform="translate(-10 -56)"><g class="' + leg + '"><path d="M0 0 L0 46" stroke="[[suit2]]" stroke-width="19" stroke-linecap="round"/>'
      '<path d="M11 56 H-22 q0 -14 13 -14 H11 Z" fill="[[ink]]"/><path d="M12 53.5 H-23" stroke="[[green]]" stroke-width="4"/></g></g>')
