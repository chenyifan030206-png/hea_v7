from __future__ import annotations

import csv
import hashlib
import json
import shutil
import zipfile
from pathlib import Path

from PIL import Image


ROOT = Path(__file__).resolve().parents[3]
RAW = ROOT / "manuscript" / "latex" / "exp" / "raw data"
AUDIT = Path(__file__).resolve().parent
PREVIEWS = AUDIT / "previews"
DOCX_EXTRACTED = AUDIT / "docx_extracted"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def image_metadata(path: Path) -> dict[str, object]:
    with Image.open(path) as image:
        return {
            "image_format": image.format or "",
            "image_width_px": image.width,
            "image_height_px": image.height,
            "image_mode": image.mode,
            "image_frames": getattr(image, "n_frames", 1),
            "image_dpi": str(image.info.get("dpi", "")),
        }


def make_preview(path: Path, destination: Path, max_size: tuple[int, int] = (1800, 1800)) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(path) as image:
        frame = image.convert("RGB")
        frame.thumbnail(max_size, Image.Resampling.LANCZOS)
        frame.save(destination, quality=94)


def extract_docx(path: Path) -> dict[str, object]:
    out_dir = DOCX_EXTRACTED / path.stem
    media_dir = out_dir / "media"
    out_dir.mkdir(parents=True, exist_ok=True)
    media_dir.mkdir(parents=True, exist_ok=True)

    paragraphs: list[str] = []
    tables: list[list[list[str]]] = []
    parser = "python-docx"
    try:
        from docx import Document

        document = Document(path)
        paragraphs = [p.text for p in document.paragraphs if p.text.strip()]
        for table in document.tables:
            tables.append([[cell.text for cell in row.cells] for row in table.rows])
    except Exception as exc:  # pragma: no cover - fallback retained for portability
        parser = f"zip-only ({type(exc).__name__})"

    with zipfile.ZipFile(path) as archive:
        media_members = [
            name
            for name in archive.namelist()
            if name.startswith("word/media/") or name.startswith("media/")
        ]
        for member in media_members:
            prefix = "word_" if member.startswith("word/media/") else "report_"
            target = media_dir / f"{prefix}{Path(member).name}"
            with archive.open(member) as source, target.open("wb") as destination:
                shutil.copyfileobj(source, destination)

    (out_dir / "paragraphs.txt").write_text("\n".join(paragraphs), encoding="utf-8")
    (out_dir / "tables.json").write_text(
        json.dumps(tables, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    for media in media_dir.iterdir():
        if media.suffix.lower() in {".png", ".jpg", ".jpeg", ".tif", ".tiff", ".bmp"}:
            try:
                make_preview(media, out_dir / "media_previews" / f"{media.stem}.png")
            except Exception:
                pass

    return {
        "docx_parser": parser,
        "docx_paragraphs": len(paragraphs),
        "docx_tables": len(tables),
        "docx_media": len(media_members),
    }


def main() -> None:
    PREVIEWS.mkdir(parents=True, exist_ok=True)
    DOCX_EXTRACTED.mkdir(parents=True, exist_ok=True)
    rows: list[dict[str, object]] = []

    for path in sorted(p for p in RAW.rglob("*") if p.is_file()):
        relative = path.relative_to(ROOT).as_posix()
        suffix = path.suffix.lower()
        sample = "A / VC-4" if path.name.upper().startswith("A") else "B / VC-1" if path.name.upper().startswith("B") else "mapping_pending"
        data_type = "other"
        if suffix in {".png", ".tif", ".tiff", ".jpg", ".jpeg"}:
            data_type = "image"
        elif suffix == ".docx":
            data_type = "EDS_report_docx"
        elif suffix == ".csv" and "EDS" in path.parts:
            data_type = "EDS_line_scan_csv"
        elif suffix in {".csv", ".doc"} and "tensile" in path.parts:
            data_type = "tensile"
        elif suffix in {".brml", ".raw", ".uxd"}:
            data_type = "XRD"

        row: dict[str, object] = {
            "file_path": relative,
            "sample_mapping": sample,
            "data_type": data_type,
            "extension": suffix,
            "bytes": path.stat().st_size,
            "sha256_before": sha256(path),
            "read_status": "inventoried",
            "notes": "",
        }

        if data_type == "image":
            try:
                row.update(image_metadata(path))
                preview = PREVIEWS / f"{path.stem}.png"
                make_preview(path, preview)
                row["derived_preview"] = preview.relative_to(ROOT).as_posix()
                row["read_status"] = "metadata_and_preview_complete"
            except Exception as exc:
                row["notes"] = f"image inspection failed: {exc}"
        elif data_type == "EDS_report_docx":
            try:
                row.update(extract_docx(path))
                row["read_status"] = "text_tables_media_extracted"
            except Exception as exc:
                row["notes"] = f"docx extraction failed: {exc}"

        rows.append(row)

    all_fields: list[str] = []
    for row in rows:
        for key in row:
            if key not in all_fields:
                all_fields.append(key)
    with (AUDIT / "RAW_DATA_INVENTORY.csv").open("w", newline="", encoding="utf-8-sig") as handle:
        writer = csv.DictWriter(handle, fieldnames=all_fields)
        writer.writeheader()
        writer.writerows(rows)

    summary = {
        "raw_root": RAW.relative_to(ROOT).as_posix(),
        "file_count": len(rows),
        "total_bytes": sum(int(row["bytes"]) for row in rows),
        "by_data_type": {},
    }
    for row in rows:
        key = str(row["data_type"])
        summary["by_data_type"][key] = summary["by_data_type"].get(key, 0) + 1
    (AUDIT / "RAW_DATA_INVENTORY_SUMMARY.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
