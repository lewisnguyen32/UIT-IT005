from pathlib import Path
import hashlib
import json

from pypdf import PdfReader


ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
# Explicit question-page ranges verified in the supplied PDFs.
SOURCES = {
    "CK01": ("[BHTCNPM] NMMMT LostTime CK1 DE1.pdf", (1, 8)),
    "CK02": ("[BHTCNPM] NMMMT LostTime CK1 DE2.pdf", (1, 8)),
    "CK03": ("[BHTCNPM] NMMMT LostTime CK DeC1.pdf", (1, 6)),
    "CK04": ("[BHTCNPM] NMMMT 2022-2023 CK1.pdf", (1, 6)),
}


def extract_question_pages(source_id, filename, page_range):
    path = ROOT / "Cuối kỳ" / filename
    pdf = PdfReader(path)
    first, last = page_range
    if not 1 <= first <= last <= len(pdf.pages):
        raise ValueError(f"{source_id}: invalid question-page range")
    page_numbers = list(range(first, last + 1))
    blocks = [
        (number, pdf.pages[number - 1].extract_text() or "")
        for number in page_numbers
    ]
    scan = all(not text.strip() for _, text in blocks)
    extraction = None
    if not scan:
        extraction = OUT / f"{source_id}.txt"
        extraction.write_text(
            "\n\n".join(f"===== PDF PAGE {number} =====\n{text}" for number, text in blocks)
            + "\n",
            encoding="utf-8",
        )
    return {
        "id": source_id,
        "source": path.relative_to(ROOT).as_posix(),
        "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "pages": len(pdf.pages),
        "question_pages": page_numbers,
        "type": "scanned" if scan else "text",
        "extraction": extraction.relative_to(ROOT).as_posix() if extraction else None,
        "page_chars": {str(number): len(text) for number, text in blocks},
        "provenance": "Tài liệu tham chiếu do người học cung cấp; chưa xác minh năm/nguồn.",
    }


if __name__ == "__main__":
    records = [
        extract_question_pages(source_id, filename, page_range)
        for source_id, (filename, page_range) in SOURCES.items()
    ]
    (OUT / "exam_manifest.json").write_text(
        json.dumps(records, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    for record in records:
        print(record["id"], record["type"], "question pages", len(record["question_pages"]))
