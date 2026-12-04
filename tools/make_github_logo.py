"""Use the GitHub account avatar of `tahta-id` as the portfolio logo.

Downloads https://github.com/tahta-id.png and produces:
  - assets/github-tahta-id.png   main logo (square, 256px)
  - assets/favicon-16.png / favicon-32.png / favicon.ico
  - assets/apple-touch-icon.png  (180px)
  - assets/logo-192.png / logo-512.png

Filenames match the ones already referenced in index.html / dashboard.html.
Usage: python tools/make_github_logo.py
"""
from io import BytesIO
from pathlib import Path
from urllib.request import Request, urlopen

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
AVATAR_URL = "https://github.com/tahta-id.png"


def fetch_avatar() -> Image.Image:
    req = Request(AVATAR_URL, headers={"User-Agent": "tahta-id-logo"})
    with urlopen(req, timeout=30) as resp:
        data = resp.read()
    img = Image.open(BytesIO(data)).convert("RGBA")
    # normalize to a square canvas
    w, h = img.size
    side = max(w, h)
    canvas = Image.new("RGBA", (side, side), (0, 0, 0, 0))
    canvas.paste(img, ((side - w) // 2, (side - h) // 2))
    return canvas


def square(img: Image.Image, size: int) -> Image.Image:
    return img.resize((size, size), Image.LANCZOS)


def main() -> None:
    avatar = fetch_avatar()
    ASSETS.mkdir(exist_ok=True)

    square(avatar, 256).save(ASSETS / "github-tahta-id.png")
    square(avatar, 512).save(ASSETS / "logo-512.png")
    square(avatar, 192).save(ASSETS / "logo-192.png")
    square(avatar, 180).save(ASSETS / "apple-touch-icon.png")
    square(avatar, 32).save(ASSETS / "favicon-32.png")
    square(avatar, 16).save(ASSETS / "favicon-16.png")
    square(avatar, 48).save(ASSETS / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])

    print("GitHub avatar logo assets written to", ASSETS)


if __name__ == "__main__":
    main()
