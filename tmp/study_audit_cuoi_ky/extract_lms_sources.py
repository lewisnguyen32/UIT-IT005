import hashlib
import json
import unicodedata

from extract_sources import OUT, ROOT, extract_source


def source_id(path):
    name = unicodedata.normalize("NFC", path.name)
    if name.startswith("IT005"):
        return "LMS4_SUBNET_BT" if "Ví dụ" in name else "LMS4_SUBNET"
    if name.startswith("5.4") and "LAN2" in name:
        return "LMS5_4B"
    return "LMS5_" + name[2]


def main():
    records = []
    seen = {}
    sources = sorted((ROOT / "Lý thuyết" / "LMS").glob("*.pdf"))
    for path in sources:
        identifier = source_id(path)
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        if digest in seen:
            original = seen[digest]
            record = {
                "id": identifier,
                "path": path.relative_to(ROOT).as_posix(),
                "sha256": digest,
                "pages": original["pages"],
                "extraction": original["extraction"],
                "duplicate_of": original["id"],
            }
        else:
            record = extract_source(identifier, path)
            seen[digest] = record
        records.append(record)
    manifest = OUT / "lms_manifest.json"
    manifest.write_text(json.dumps(records, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    for record in records:
        duplicate = record.get("duplicate_of", "")
        print(record["id"], record["pages"], "pages", duplicate)


if __name__ == "__main__":
    main()
