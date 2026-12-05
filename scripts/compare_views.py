"""Make a matched-view review sheet from a concept and a real model render. Requires Pillow."""
import argparse
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps

def region(value):
    try:
        tag, coords = value.rsplit("=", 1)
        left, top, right, bottom = map(float, coords.split(","))
        if tag and 0 <= left < right <= 1 and 0 <= top < bottom <= 1:
            return tag, (left, top, right, bottom)
    except ValueError:
        pass
    raise argparse.ArgumentTypeError("Use label=left,top,right,bottom, normalized to 0..1.")

def read(path):
    with Image.open(path) as image:
        return ImageOps.exif_transpose(image).convert("RGB")

def crop(image, bounds):
    w, h = image.size
    l, t, r, b = bounds
    from math import ceil
    return image.crop((int(l*w), int(t*h), ceil(r*w), ceil(b*h)))

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("concept", type=Path)
    ap.add_argument("render", type=Path)
    ap.add_argument("output", type=Path)
    ap.add_argument("--detail", action="append", type=region, default=[])
    ap.add_argument("--labels", nargs=2, metavar=("LEFT", "RIGHT"),
                    default=("Concept", "Model"), help="Labels for the two image columns.")
    args = ap.parse_args()
    sources = [read(args.concept), read(args.render)]
    if args.output.resolve() in {args.concept.resolve(), args.render.resolve()}:
        ap.error("Choose a separate output file.")
    pairs = [("Full view", (0, 0, 1, 1)), *args.detail]
    try:
        font = ImageFont.truetype("DejaVuSans.ttf", 22)
    except OSError:
        font = ImageFont.load_default()
    rows = []
    for label, bounds in pairs:
        crops = [crop(image, bounds) for image in sources]
        height = min(780, max(180, round(720 * crops[0].height / crops[0].width)))
        row = Image.new("RGB", (1464, height + 48), "#16232b")
        draw = ImageDraw.Draw(row)
        for i, (view, title) in enumerate(zip(crops, args.labels)):
            tile = ImageOps.contain(view, (720, height), Image.Resampling.LANCZOS)
            x = 8 + i * 728
            row.paste(tile, (x+(720-tile.width)//2, 42+(height-tile.height)//2))
            draw.text((x, 9), f"{title}  /  {label}", font=font, fill="#f4f0e6")
        rows.append(row)
    sheet = Image.new("RGB", (1464, sum(row.height for row in rows)))
    y = 0
    for row in rows:
        sheet.paste(row, (0, y))
        y += row.height
    args.output.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(args.output)

if __name__ == "__main__":
    main()
