# Redrawing the cartoons

Everything in `assets/` is generated. The banner story, its timing and every speech bubble live in `gen_bonk.py`.

```sh
pip install fonttools uharfbuzz
INTER_DIR=/path/to/inter/otf MONO_DIR=/path/to/jetbrains-mono python3 tools/draw.py assets
```

Then film the four cartoons into the 60 fps AVIFs the README shows (needs Chrome, Playwright and ffmpeg with libaom):

```sh
tools/render.sh assets
```

- `INTER_DIR`: static `.otf` files from [rsms.me/inter](https://rsms.me/inter/).
- `MONO_DIR`: JetBrains Mono Bold and ExtraBold, saved as `JBM-700.ttf` and `JBM-800.ttf`.

Text is stored as outlines, so the fonts are needed to redraw and never to view.
