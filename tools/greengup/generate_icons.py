#!/usr/bin/env python3
"""Generate GreengUP launcher icons from the bundled logo (base64 JPEG).

Adaptive foreground: logo scaled to 66% of the 108dp canvas and centered,
so the frog eyes and thumb stay inside the adaptive-icon safe zone on
circle/squircle masks. Background is solid black (logo background color).
Legacy ic_launcher is full-bleed. Monochrome uses luminance as alpha.
"""
import base64
import io
import pathlib

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[2]
RES = ROOT / "app/src/main/res"
DENSITIES = {  # density: (legacy px, adaptive px)
    "mdpi": (48, 108),
    "hdpi": (72, 162),
    "xhdpi": (96, 216),
    "xxhdpi": (144, 324),
    "xxxhdpi": (192, 432),
}

logo_b64 = (ROOT / "tools/greengup/logo.jpg.b64").read_text()
logo = Image.open(io.BytesIO(base64.b64decode(logo_b64))).convert("RGB")
# Source JPEG has white corners outside the black rounded square, with
# JPEG ringing along the edge. Flood-fill from the border through
# non-green pixels and paint them black; the green frog stops the fill.
px = logo.load()
w, h = logo.size
seen = [[False] * w for _ in range(h)]
stack = [(x, 0) for x in range(w)] + [(x, h - 1) for x in range(w)]
stack += [(0, y) for y in range(h)] + [(w - 1, y) for y in range(h)]
while stack:
    x, y = stack.pop()
    if seen[y][x]:
        continue
    seen[y][x] = True
    r, g, b = px[x, y]
    if g > r + 30 and g > b + 30:
        continue  # frog green: boundary
    px[x, y] = (0, 0, 0)
    for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
        if 0 <= nx < w and 0 <= ny < h and not seen[ny][nx]:
            stack.append((nx, ny))

for density, (legacy_px, adaptive_px) in DENSITIES.items():
    out = RES / f"mipmap-{density}"
    out.mkdir(parents=True, exist_ok=True)

    # Legacy full-bleed icon
    logo.resize((legacy_px, legacy_px), Image.LANCZOS).save(out / "ic_launcher.png")

    # Adaptive background: solid black
    Image.new("RGB", (adaptive_px, adaptive_px), (0, 0, 0)).save(
        out / "ic_launcher_background.png"
    )

    # Adaptive foreground: logo at 66% centered on black
    fg = Image.new("RGB", (adaptive_px, adaptive_px), (0, 0, 0))
    inner = round(adaptive_px * 0.66)
    offset = (adaptive_px - inner) // 2
    fg.paste(logo.resize((inner, inner), Image.LANCZOS), (offset, offset))
    fg.save(out / "ic_launcher_foreground.png")

    # Monochrome: white silhouette, alpha from max channel of foreground
    alpha = fg.convert("L").point(lambda v: min(255, int(v * 1.6)))
    mono = Image.new("RGBA", (adaptive_px, adaptive_px), (255, 255, 255, 0))
    mono.putalpha(alpha)
    mono.save(out / "ic_launcher_monochrome.png")

    print(density, "legacy", legacy_px, "adaptive", adaptive_px)
print("icons generated")
