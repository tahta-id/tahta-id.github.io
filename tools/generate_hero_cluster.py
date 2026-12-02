#!/usr/bin/env python3
"""Generate assets/animasi/hero-cluster.svg with a fixed seed.

The SVG is pure static markup + CSS animation (transform/opacity only).
Run from anywhere:  python tools/generate_hero_cluster.py
"""

from __future__ import annotations

import math
import random
from pathlib import Path

SEED = 1391
POINTS = 85
WIDTH, HEIGHT = 800, 500

COLORS = ["#2F6FED", "#12A594", "#F2994A", "#9B51E0"]
GRAY = "#9AA5B1"
TEXT = "#323F4B"
MUTED = "#7B8794"

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "animasi" / "hero-cluster.svg"


def nearest(point: tuple[float, float], centers: list[tuple[float, float]]) -> int:
    px, py = point
    return min(
        range(len(centers)),
        key=lambda i: (px - centers[i][0]) ** 2 + (py - centers[i][1]) ** 2,
    )


def main() -> None:
    rng = random.Random(SEED)
    points = [(rng.uniform(48, 752), rng.uniform(48, 356)) for _ in range(POINTS)]

    # Four fixed K-Means centroids (k=4), one per quadrant, keep the chart legible.
    centers: list[tuple[float, float]] = [
        (200.0, 120.0),
        (600.0, 120.0),
        (200.0, 310.0),
        (600.0, 310.0),
    ]

    # Each point gets a deterministic jittered target around its cluster center.
    targets: list[tuple[float, float, int]] = []
    for x, y in points:
        cluster = nearest((x, y), centers)
        angle = rng.uniform(0, 2 * math.pi)
        radius = rng.uniform(7, 55)
        tx = centers[cluster][0] + math.cos(angle) * radius
        ty = centers[cluster][1] + math.sin(angle) * radius * 0.72
        targets.append((tx, ty, cluster))

    delay_classes = "\n".join(
        f".d{i}{{animation-delay:{i * 0.05:g}s}}" for i in range(13)
    )

    chunks: list[str] = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 500" role="img" aria-labelledby="hero-title hero-desc">',
        '<title id="hero-title">Animasi K-Means: 85 titik data menyebar lalu berkumpul menjadi empat cluster</title>',
        '<desc id="hero-desc">Titik abu-abu acak bergerak membentuk Cluster 1 sampai Cluster 4, lalu menyebar kembali. Animasi berulang setiap sembilan detik.</desc>',
        "<style>",
        f".p{{fill:{GRAY};animation:g 9s cubic-bezier(.65,0,.35,1) infinite both}}",
        f".o{{opacity:0;animation:o 9s cubic-bezier(.65,0,.35,1) infinite both}}",
        f".f{{opacity:0;animation:f 9s cubic-bezier(.65,0,.35,1) infinite both}}",
        f".l{{font:600 21px system-ui,-apple-system,'Segoe UI',sans-serif;fill:{TEXT}}}",
        f".c{{font:500 20px ui-monospace,SFMono-Regular,Consolas,monospace;fill:{MUTED};letter-spacing:.04em}}",
        delay_classes,
        "@keyframes g{0%,4%{transform:translate(0,0)}18%,62%{transform:translate(var(--x),var(--y))}78%,100%{transform:translate(0,0)}}",
        "@keyframes o{0%,23%{opacity:0}26%,60%{opacity:1}66%,100%{opacity:0}}",
        "@keyframes f{0%,22%{opacity:0}26%,60%{opacity:1}66%,100%{opacity:0}}",
        "@media (prefers-reduced-motion:reduce){.p{animation:none;transform:translate(var(--x),var(--y))}.o,.f{animation:none;opacity:1}}",
        "</style>",
        '<g aria-hidden="true">',
    ]

    # Scattered gray points, each carrying its own vector to the cluster target.
    for (x, y), (tx, ty, _cluster) in zip(points, targets):
        delay = f"d{rng.randint(0, 12)}"
        dx, dy = round(tx - x), round(ty - y)
        chunks.append(
            f'<circle class="p {delay}" cx="{x:.0f}" cy="{y:.0f}" r="5" '
            f'style="--x:{dx}px;--y:{dy}px"/>'
        )

    # Colored cluster dots appear on top of the gray points once they arrive.
    for cluster, color in enumerate(COLORS):
        chunks.append(f'<g class="o" fill="{color}">')
        for tx, ty, index in targets:
            if index == cluster:
                chunks.append(f'<circle cx="{tx:.0f}" cy="{ty:.0f}" r="5"/>')
        chunks.append("</g>")

    # Dashed cluster rings + light label chips (readable on the dark hero card).
    for cluster, color in enumerate(COLORS):
        cx, cy = (round(v) for v in centers[cluster])
        label_y = max(30, cy - 92)
        label = f"Cluster {cluster + 1}"
        chip_w = 116
        chunks.append(
            f'<g class="f"><circle cx="{cx}" cy="{cy}" r="76" fill="none" '
            f'stroke="{color}" stroke-width="1.5" stroke-dasharray="5 6"/>'
            f'<rect x="{cx - chip_w // 2}" y="{label_y - 18}" width="{chip_w}" height="28" '
            f'rx="5" fill="#F5F7FA" opacity=".92"/>'
            f'<text class="l" x="{cx}" y="{label_y}" text-anchor="middle">{label}</text></g>'
        )

    chunks.append(
        f'<text class="c" x="400" y="470" text-anchor="middle">// dari data mentah ke insight</text>'
    )
    chunks.append("</g></svg>")

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("\n".join(chunks) + "\n", encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)} ({OUT.stat().st_size} bytes)")
    print("cluster sizes:", [sum(1 for _, _, c in targets if c == i) for i in range(4)])


if __name__ == "__main__":
    main()
