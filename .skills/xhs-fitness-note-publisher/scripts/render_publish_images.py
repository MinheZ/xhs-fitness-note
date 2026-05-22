#!/usr/bin/env python3
"""Render soft Xiaohongshu-style labels on generated fitness images."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont


DEFAULT_FONT = "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc"


def draw_label(overlay: Image.Image, text: str, x: int, y: int, font: ImageFont.FreeTypeFont, accent: tuple[int, int, int], dark: tuple[int, int, int]) -> None:
    tmp = Image.new("RGBA", overlay.size, (0, 0, 0, 0))
    td = ImageDraw.Draw(tmp)
    bbox = td.textbbox((0, 0), text, font=font)
    w = bbox[2] - bbox[0] + 28
    h = bbox[3] - bbox[1] + 16
    td.rounded_rectangle((x, y, x + w, y + h), radius=20, fill=(255, 255, 255, 135))
    overlay.alpha_composite(tmp.filter(ImageFilter.GaussianBlur(1.6)))
    d = ImageDraw.Draw(overlay)
    d.rounded_rectangle((x, y, x + w, y + h), radius=20, fill=(255, 255, 255, 150), outline=(*accent, 150), width=1)
    d.text((x + 14, y + 7), text, font=font, fill=dark)


def render_image(src: Path, out: Path, spec: dict, font_path: str) -> None:
    image = Image.open(src).convert("RGBA")
    overlay = Image.new("RGBA", image.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)

    mode = spec.get("mode", "blue")
    if mode == "red":
        accent = (222, 82, 82)
        dark = (135, 42, 42)
    else:
        accent = (56, 137, 232)
        dark = (20, 72, 128)

    font_title = ImageFont.truetype(font_path, int(spec.get("title_size", 44)))
    font_label = ImageFont.truetype(font_path, int(spec.get("label_size", 27)))
    font_tip = ImageFont.truetype(font_path, int(spec.get("tip_size", 27)))

    title = spec.get("title", "")
    if title:
        title_width = max(280, int(draw.textlength(title, font=font_title) + 60))
        draw.rounded_rectangle((50, 42, 50 + title_width, 104), radius=26, fill=(255, 255, 255, 160), outline=(*accent, 150), width=1)
        draw.text((78, 52), title, font=font_title, fill=dark)

    for item in spec.get("labels", []):
        draw_label(overlay, item["text"], int(item["x"]), int(item["y"]), font_label, accent, dark)

    tip = spec.get("tip", "")
    if tip:
        draw.rounded_rectangle((62, 1434, 962, 1490), radius=24, fill=(255, 255, 255, 148), outline=(*accent, 135), width=1)
        draw.text((88, 1448), tip, font=font_tip, fill=(38, 38, 38))

    out.parent.mkdir(parents=True, exist_ok=True)
    Image.alpha_composite(image, overlay).convert("RGB").save(out, quality=95)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--spec", required=True, help="JSON file with image specs")
    parser.add_argument("--root", default=".", help="base directory for relative paths")
    parser.add_argument("--font", default=DEFAULT_FONT)
    args = parser.parse_args()

    root = Path(args.root)
    specs = json.loads(Path(args.spec).read_text(encoding="utf-8"))
    for spec in specs:
        render_image(root / spec["src"], root / spec["out"], spec, args.font)
        print(root / spec["out"])


if __name__ == "__main__":
    main()
