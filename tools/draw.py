#!/usr/bin/env python3
"""Redraw every SVG in assets/. Usage: python3 tools/draw.py assets"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import gen_bonk
import gen_hack

gen_hack.main()
out = Path(sys.argv[1])
(out / "hacker.svg").write_text(gen_bonk.hero())
(out / "stowaway.svg").write_text(gen_bonk.footer())
