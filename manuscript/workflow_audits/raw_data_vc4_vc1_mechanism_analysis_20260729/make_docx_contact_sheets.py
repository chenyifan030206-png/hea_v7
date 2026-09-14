from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


AUDIT = Path(__file__).resolve().parent
SOURCE = AUDIT / "docx_extracted"
OUTPUT = AUDIT / "docx_contact_sheets"


def contain(image: Image.Image, size: tuple[int, int]) -> Image.Image:
    copy = image.convert("RGB")
    copy.thumbnail(size, Image.Resampling.LANCZOS)
    canvas = Image.new("RGB", size, "white")
    x = (size[0] - copy.width) // 2
    y = (size[1] - copy.height) // 2
    canvas.paste(copy, (x, y))
    return canvas


def main() -> None:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    font = ImageFont.load_default()
    for folder in sorted(p for p in SOURCE.iterdir() if p.is_dir()):
        files = sorted((folder / "media").glob("report_*"))
        if not files:
            continue
        columns = 2
        tile_w, tile_h = 780, 560
        rows = (len(files) + columns - 1) // columns
        sheet = Image.new("RGB", (columns * tile_w, rows * tile_h), "white")
        draw = ImageDraw.Draw(sheet)
        for index, path in enumerate(files):
            with Image.open(path) as image:
                thumb = contain(image, (tile_w - 20, tile_h - 45))
            x = (index % columns) * tile_w + 10
            y = (index // columns) * tile_h + 30
            sheet.paste(thumb, (x, y))
            draw.text((x, 8 + (index // columns) * tile_h), path.name, fill="black", font=font)
        sheet.save(OUTPUT / f"{folder.name}_contact.png", quality=94)
        print(OUTPUT / f"{folder.name}_contact.png")


if __name__ == "__main__":
    main()
