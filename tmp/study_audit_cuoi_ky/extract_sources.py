from pathlib import Path
import hashlib
import json

from pypdf import PdfReader


ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
SOURCES = {
    "T4": ROOT / "Lý thuyết" / "Chương 4 - Tầng Network.pdf",
    "T5": ROOT / "Lý thuyết" / "Chương 5 - Tầng liên kết và mạng cục bộ.pdf",
}


def extract_source(source_id, path):
    pdf = PdfReader(path)
    blocks = []
    page_stats = []
    for number, page in enumerate(pdf.pages, start=1):
        content = page.extract_text() or ""
        blocks.append(f"===== PDF PAGE {number} =====\n{content}")
        page_stats.append({
            "page": number,
            "chars": len(content),
            "images": len(page.images),
        })

    extraction = OUT / f"{source_id}.txt"
    text = "\n\n".join(blocks) + "\n"
    extraction.write_text(text, encoding="utf-8")
    return {
        "id": source_id,
        "path": path.relative_to(ROOT).as_posix(),
        "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "pages": len(pdf.pages),
        "extraction": extraction.relative_to(ROOT).as_posix(),
        "chars": len(text),
        "status": "extracted",
        "page_stats": page_stats,
    }


if __name__ == "__main__":
    records = [extract_source(source_id, path) for source_id, path in SOURCES.items()]
    (OUT / "manifest.json").write_text(
        json.dumps(records, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    for record in records:
        print(record["id"], record["pages"], "pages", record["chars"], "characters")
