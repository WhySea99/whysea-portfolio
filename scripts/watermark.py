#!/usr/bin/env python3
"""
YuCee Studios — batch watermark tool.

Watermarks every image in a folder in one pass, baked into the pixels
(not just a CSS overlay), so the mark survives even if someone pulls
the raw file directly. Originals are never modified — outputs go to
a separate folder.

USAGE
  python3 watermark.py <input_folder> <output_folder>

OPTIONS
  --text "YUCEE STUDIOS"   Watermark text (default: YUCEE STUDIOS)
  --opacity 0.14           0.0–1.0, how visible the mark is (default: 0.14)
  --mode tile              "tile" repeats the mark diagonally across the
                            whole image (harder to crop out — recommended
                            for anything going public).
                            "center" places a single mark in the middle
                            (matches the on-screen lightbox overlay look,
                            but is easy to crop out of a downloaded file).

EXAMPLES
  python3 watermark.py ./raw ./watermarked
  python3 watermark.py ./raw ./watermarked --opacity 0.10 --mode center

REQUIREMENTS
  pip install Pillow --break-system-packages
"""
import argparse
import os
from PIL import Image, ImageDraw, ImageFont

FONT_CANDIDATES = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
    "C:\\Windows\\Fonts\\arialbd.ttf",
]


def load_font(size):
    for path in FONT_CANDIDATES:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def watermark_tile(base, text, opacity, font_size_ratio=0.045):
    w, h = base.size
    diag = int((w ** 2 + h ** 2) ** 0.5)
    layer = Image.new("RGBA", (diag, diag), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    font = load_font(max(16, int(min(w, h) * font_size_ratio)))
    bbox = draw.textbbox((0, 0), text, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    step_x, step_y = tw + int(tw * 1.1), th + int(th * 3.6)
    alpha = max(0, min(255, int(255 * opacity)))
    for y in range(0, diag, step_y):
        for x in range(0, diag, step_x):
            draw.text((x, y), text, font=font, fill=(255, 255, 255, alpha))
    layer = layer.rotate(30, expand=False)
    left, top = (diag - w) // 2, (diag - h) // 2
    return layer.crop((left, top, left + w, top + h))


def watermark_center(base, text, opacity, font_size_ratio=0.07):
    w, h = base.size
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    font = load_font(max(20, int(min(w, h) * font_size_ratio)))
    bbox = draw.textbbox((0, 0), text, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    alpha = max(0, min(255, int(255 * opacity)))
    txt_layer = Image.new("RGBA", (tw + 40, th + 40), (0, 0, 0, 0))
    ImageDraw.Draw(txt_layer).text((20, 20), text, font=font, fill=(255, 255, 255, alpha))
    txt_layer = txt_layer.rotate(0, expand=True)
    layer.paste(txt_layer, ((w - txt_layer.width) // 2, (h - txt_layer.height) // 2), txt_layer)
    return layer


def watermark_image(in_path, out_path, text, opacity, mode):
    base = Image.open(in_path).convert("RGBA")
    layer = watermark_tile(base, text, opacity) if mode == "tile" else watermark_center(base, text, opacity)
    out = Image.alpha_composite(base, layer).convert("RGB")
    out.save(out_path, quality=92)


def main():
    p = argparse.ArgumentParser(description="Batch watermark a folder of images.")
    p.add_argument("input_folder")
    p.add_argument("output_folder")
    p.add_argument("--text", default="YUCEE STUDIOS")
    p.add_argument("--opacity", type=float, default=0.14)
    p.add_argument("--mode", choices=["tile", "center"], default="tile")
    args = p.parse_args()

    os.makedirs(args.output_folder, exist_ok=True)
    exts = (".jpg", ".jpeg", ".png")
    count = 0
    for fname in sorted(os.listdir(args.input_folder)):
        if fname.lower().endswith(exts):
            watermark_image(
                os.path.join(args.input_folder, fname),
                os.path.join(args.output_folder, fname),
                args.text, args.opacity, args.mode,
            )
            print("watermarked:", fname)
            count += 1
    print(f"\nDone — {count} image(s) watermarked into '{args.output_folder}'.")


if __name__ == "__main__":
    main()
