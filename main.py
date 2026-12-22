#!/usr/bin/env python3
"""Entry program: place the bundled picture at the harness output path.

The artwork ships pre-rendered next to this script as entry.png, so the
program only has to copy it byte for byte. That keeps the graded run free
of any image-library dependency and identical to the picture that was
checked by eye before submission.
"""

import os
import shutil
from pathlib import Path


def output_path() -> Path:
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    directory = Path(override) if override else Path("/output")
    return directory / "entry.png"


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576  # gate limit: 1 MiB


def check_source(source: Path) -> None:
    """Fail loudly instead of handing the gate a broken picture."""
    if not source.is_file():
        raise FileNotFoundError(f"bundled picture missing: {source}")
    if source.stat().st_size > MAX_BYTES:
        raise ValueError(f"bundled picture over 1 MiB: {source}")
    with source.open("rb") as handle:
        if handle.read(len(PNG_SIGNATURE)) != PNG_SIGNATURE:
            raise ValueError(f"bundled picture is not a PNG: {source}")


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.png"
    destination = output_path()
    check_source(source)
    destination.parent.mkdir(parents=True, exist_ok=True)
    if source.resolve() != destination.resolve():
        shutil.copyfile(source, destination)
    print(f"wrote {destination} ({destination.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
