"""Download the small MaMI matrix archive and the official AnAge archive.

Raw archives are stored under data/raw/ and are never committed to Git.
"""
from __future__ import annotations

import hashlib
import json
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
SOURCES = {
    "mami_data.zip": {
        "url": "https://zenodo.org/records/7143143/files/data.zip?download=1",
        "expected_md5": "bf52dfd87b20fc565dd2bca626a7f65a",
    },
    "anage_dataset.zip": {
        "url": "https://genomics.senescence.info/species/dataset.zip",
        "expected_md5": None,
    },
}


def digest(path: Path, algorithm: str = "sha256") -> str:
    h = hashlib.new(algorithm)
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def download(url: str, destination: Path, retries: int = 3) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    last_error = None
    for attempt in range(1, retries + 1):
        temporary = destination.with_suffix(destination.suffix + ".part")
        try:
            request = urllib.request.Request(
                url, headers={"User-Agent": "mammalian-connectome-life-history/0.1"}
            )
            with urllib.request.urlopen(request, timeout=90) as response, temporary.open("wb") as out:
                while True:
                    chunk = response.read(1024 * 1024)
                    if not chunk:
                        break
                    out.write(chunk)
            temporary.replace(destination)
            return
        except Exception as exc:  # network and HTTP errors should be visible to the user
            last_error = exc
            temporary.unlink(missing_ok=True)
            if attempt < retries:
                time.sleep(2 ** attempt)
    raise RuntimeError(f"Failed to download {url} after {retries} attempts: {last_error}")


def main() -> None:
    manifest = {
        "downloaded_at_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "files": {},
    }
    for filename, metadata in SOURCES.items():
        destination = RAW / filename
        if not destination.exists():
            print(f"Downloading {filename} ...")
            download(metadata["url"], destination)
        else:
            print(f"Already exists: {destination}")
        md5 = digest(destination, "md5")
        if metadata["expected_md5"] and md5.lower() != metadata["expected_md5"]:
            raise RuntimeError(
                f"MD5 mismatch for {filename}: expected {metadata['expected_md5']}, got {md5}"
            )
        manifest["files"][filename] = {
            "url": metadata["url"],
            "bytes": destination.stat().st_size,
            "md5": md5,
            "sha256": digest(destination, "sha256"),
            "expected_md5": metadata["expected_md5"],
        }
        print(f"Verified {filename}: {manifest['files'][filename]['bytes']:,} bytes")
    (RAW / "download_manifest.json").write_text(
        json.dumps(manifest, indent=2), encoding="utf-8"
    )
    print(f"Manifest written to {RAW / 'download_manifest.json'}")


if __name__ == "__main__":
    main()
