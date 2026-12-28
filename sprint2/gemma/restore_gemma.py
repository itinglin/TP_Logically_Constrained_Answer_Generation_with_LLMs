"""Verify and restore the Gemma archives into a clean checkout. Never replace different files."""

import argparse
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / "sprint2/gemma/results/gemma4-12b"


def restore(write=False):
    archives = sorted(BASE.glob("*/raw.zip"))
    if not archives:
        raise FileNotFoundError("No Gemma archives found")
    paths = set()
    for path in archives:
        if sha256(path.read_bytes()).hexdigest() != path.with_suffix(".sha256").read_text().split()[0]:
            raise ValueError(f"Checksum mismatch: {path}")
        with ZipFile(path) as archive:
            for info in archive.infolist():
                dest = (ROOT / info.filename).resolve()
                if not any(dest.is_relative_to(base) for base in (
                        BASE, ROOT / "Shape synthesis loop/results", ROOT / "loop_pipeline/results_test_plan",
                        ROOT / "loop_pipeline/results_extra")) or dest in paths:
                    raise ValueError(f"Unexpected path: {info.filename}")
                paths.add(dest)
                data = archive.read(info)
                if dest.exists() and dest.read_bytes() != data:
                    raise FileExistsError(f"Different file already exists at {dest}. Use a fresh checkout.")
    print(f"Verified {len(archives)} archives and {len(paths)} files")
    if write:
        for path in archives:
            with ZipFile(path) as archive:
                for info in archive.infolist():
                    dest = ROOT / info.filename
                    if not dest.exists():
                        dest.parent.mkdir(parents=True, exist_ok=True)
                        with dest.open("xb") as f:
                            f.write(archive.read(info))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--extract", action="store_true", help="Write missing files after all checks pass")
    restore(parser.parse_args().extract)
