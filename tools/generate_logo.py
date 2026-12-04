"""Generate the portfolio logo assets.

Design: dark-navy rounded-square tile with a minimal K-means-style cluster
emblem — three teal satellite dots linked to a larger violet centroid.

Outputs (all written next to the repo's `assets/` folder):
  - assets/logo.svg          scalable vector source
  - assets/logo-512.png      large raster (app icons / social)
  - assets/logo-192.png      raster 192x192
  - assets/apple-touch-icon.png  180x180 raster (iOS home screen)
  - assets/favicon-32.png    32x32 raster favicon
  - assets/favicon-16.png    16x16 raster favicon
  - assets/favicon.ico       multi-size ICO (16/32/48)

Usage:  python tools/generate_logo.py
"""
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

# Palette (matches assets/css/theme.css; dark-mode accents read best on navy)
TILE = (12, 15, 22, 255)        # #0C0F16  dark navy tile
VIOLET = (157, 140, 255, 255)   # #9D8CFF  accent violet (centroid)
TEAL = (52, 224, 196, 255)      # #34E0C4  accent teal (satellites)
LINK = (231, 235, 243, 90)      # #E7EBF3 @ ~35%  connecting lines

VIEW = 512
TILE_INSET = 16
TILE_RADIUS = 96

# K-means-style cluster: violet centroid + teal satellites (x, y, r)
CENTROID = (172, 186, 34)
SATELLITES = [
    (300, 158, 24),
    (332, 288, 24),
    (200, 322, 24),
]
LINKS = [
    (CENTROID[:2], SATELLITES[0][:2]),
    (CENTROID[:2], SATELLITES[1][:2]),
    (CENTROID[:2], SATELLITES[2][:2]),
    (SATELLITES[0][:2], SATELLITES[1][:2]),
]
LINK_WIDTH = 8

SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {v} {v}" width="{v}" height="{v}" role="img" aria-label="Logo Arraihan Tahta Ainullah">
  <rect x="{inset}" y="{inset}" width="{span}" height="{span}" rx="{radius}" fill="#0C0F16"/>
  <g stroke="#E7EBF3" stroke-opacity="0.35" stroke-width="{lw}" stroke-linecap="round">
{links}
  </g>
  <g>
{dots}
  </g>
</svg>
"""


def _svg() -> str:
    links = "\n".join(
        f'    <line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}"/>' for a, b in LINKS
    )
    dots = []
    for x, y, r in SATELLITES:
        dots.append(f'    <circle cx="{x}" cy="{y}" r="{r}" fill="#34E0C4"/>')
    dots.append(
        f'    <circle cx="{CENTROID[0]}" cy="{CENTROID[1]}" r="{CENTROID[2]}" fill="#9D8CFF"/>'
    )
    span = VIEW - 2 * TILE_INSET
    return SVG.format(
        v=VIEW, inset=TILE_INSET, span=span, radius=TILE_RADIUS,
        lw=LINK_WIDTH, links=links, dots="\n".join(dots),
    )


def render(size: int, supersample: int = 4) -> Image.Image:
    """Render the logo at `size` px with antialiasing."""
    s = size * supersample
    scale = s / VIEW
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    inset = TILE_INSET * scale
    draw.rounded_rectangle(
        [inset, inset, s - inset - 1, s - inset - 1],
        radius=TILE_RADIUS * scale, fill=TILE,
    )

    def pt(p):
        return (p[0] * scale, p[1] * scale)

    for a, b in LINKS:
        draw.line([pt(a), pt(b)], fill=LINK, width=max(1, round(LINK_WIDTH * scale)))

    for x, y, r in SATELLITES:
        cx, cy = pt((x, y))
        rr = r * scale
        draw.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=TEAL)

    cx, cy = pt(CENTROID[:2])
    rr = CENTROID[2] * scale
    draw.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=VIOLET)

    return img.resize((size, size), Image.LANCZOS)


def main() -> None:
    ASSETS.mkdir(exist_ok=True)

    (ASSETS / "logo.svg").write_text(_svg(), encoding="utf-8")

    render(512).save(ASSETS / "logo-512.png")
    render(192).save(ASSETS / "logo-192.png")
    render(180).save(ASSETS / "apple-touch-icon.png")
    render(32).save(ASSETS / "favicon-32.png")
    render(16).save(ASSETS / "favicon-16.png")

    ico = render(48)
    ico.save(
        ASSETS / "favicon.ico",
        sizes=[(16, 16), (32, 32), (48, 48)],
    )

    print("Logo assets written to", ASSETS)


if __name__ == "__main__":
    main()
