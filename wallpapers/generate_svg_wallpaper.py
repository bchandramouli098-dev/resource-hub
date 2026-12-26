#!/usr/bin/env python3
"""Generate a simple geometric SVG wallpaper (no dependencies).

Example:
  python generate_svg_wallpaper.py --out calm-gradient.svg --width 1920 --height 1080 \
    --bg "#0f172a" --accent "#38bdf8" --accent2 "#a78bfa"

The output is an SVG you can set as wallpaper or convert with any SVG tool.
"""
from __future__ import annotations

import argparse
from pathlib import Path


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def build_svg(width: int, height: int, bg: str, accent: str, accent2: str, seed: int) -> str:
    # deterministic pseudo-random without importing random for tiny script clarity
    def rnd(i: int) -> float:
        x = (i * 9301 + seed * 49297) % 233280
        return x / 233280.0

    circles = []
    for i in range(18):
        cx = rnd(i * 3 + 1) * width
        cy = rnd(i * 3 + 2) * height
        r = (0.06 + rnd(i * 3 + 3) * 0.22) * min(width, height)
        color = accent if i % 2 == 0 else accent2
        opacity = 0.05 + (i % 5) * 0.02
        circles.append(
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{esc(color)}" fill-opacity="{opacity:.2f}" />'
        )

    lines = []
    step = max(80, min(width, height) // 10)
    for i, x in enumerate(range(0, width + step, step)):
        opacity = 0.04 if i % 2 == 0 else 0.02
        lines.append(
            f'<line x1="{x}" y1="0" x2="{x - height//3}" y2="{height}" stroke="{esc(accent)}" stroke-opacity="{opacity}" stroke-width="1" />'
        )

    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="Geometric gradient wallpaper">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{esc(bg)}" />
      <stop offset="100%" stop-color="#020617" />
    </linearGradient>
    <radialGradient id="glow" cx="75%" cy="25%" r="60%">
      <stop offset="0%" stop-color="{esc(accent)}" stop-opacity="0.35" />
      <stop offset="100%" stop-color="{esc(accent)}" stop-opacity="0" />
    </radialGradient>
    <radialGradient id="glow2" cx="20%" cy="80%" r="55%">
      <stop offset="0%" stop-color="{esc(accent2)}" stop-opacity="0.30" />
      <stop offset="100%" stop-color="{esc(accent2)}" stop-opacity="0" />
    </radialGradient>
  </defs>
  <rect width="100%" height="100%" fill="url(#bg)" />
  <rect width="100%" height="100%" fill="url(#glow)" />
  <rect width="100%" height="100%" fill="url(#glow2)" />
  <g>
    {''.join(lines)}
  </g>
  <g>
    {''.join(circles)}
  </g>
  <circle cx="{width*0.78:.1f}" cy="{height*0.28:.1f}" r="{min(width,height)*0.18:.1f}" fill="none" stroke="{esc(accent)}" stroke-opacity="0.18" stroke-width="2" />
  <circle cx="{width*0.78:.1f}" cy="{height*0.28:.1f}" r="{min(width,height)*0.24:.1f}" fill="none" stroke="{esc(accent2)}" stroke-opacity="0.12" stroke-width="1.5" />
</svg>
'''


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="wallpaper.svg")
    ap.add_argument("--width", type=int, default=1920)
    ap.add_argument("--height", type=int, default=1080)
    ap.add_argument("--bg", default="#0f172a")
    ap.add_argument("--accent", default="#38bdf8")
    ap.add_argument("--accent2", default="#a78bfa")
    ap.add_argument("--seed", type=int, default=7)
    args = ap.parse_args()
    if args.width < 320 or args.height < 320:
        raise SystemExit("width/height too small")
    out = Path(args.out)
    out.write_text(build_svg(args.width, args.height, args.bg, args.accent, args.accent2, args.seed), encoding="utf-8")
    print(f"wrote {out} ({args.width}x{args.height})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
