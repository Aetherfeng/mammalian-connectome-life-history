"""List archive members and basic metadata without extracting raw data."""
from __future__ import annotations

import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"


def inspect(path: Path) -> None:
    print(f"\n## {path.name} ({path.stat().st_size:,} bytes)")
    if not zipfile.is_zipfile(path):
        print("Not recognized as a ZIP archive; inspect format manually.")
        return
    with zipfile.ZipFile(path) as archive:
        members = archive.infolist()
        print(f"Members: {len(members)}")
        for member in members[:200]:
            print(
                f"{member.filename}\t{member.file_size:,} bytes\t"
                f"compressed={member.compress_size:,}"
            )
        if len(members) > 200:
            print(f"... {len(members) - 200} additional members omitted")


def main() -> None:
    if not RAW.exists():
        raise SystemExit("No data/raw directory. Run: python scripts/download_data.py")
    archives = sorted(RAW.glob("*.zip"))
    if not archives:
        raise SystemExit("No ZIP archives found. Run: python scripts/download_data.py")
    for path in archives:
        inspect(path)


if __name__ == "__main__":
    main()
