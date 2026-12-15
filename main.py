#!/usr/bin/env python3
"""Write the one-line entry to the harness output location.

Deterministic, standard library only. The entry text is fixed; the
only variable part is where it lands, resolved from the environment:
ENTRY_OUTPUT (a file path, or a directory to put entry.txt in),
then MAKEFUN_OUTPUT_DIR, then OUTPUT_DIR, else /output/entry.txt.
"""

import os
from pathlib import Path

ENTRY = (
    "A moth ran customs inside my backpack, confiscated my train ticket, "
    "and stamped my sandwich 'pending' for want of one crumb."
)


def resolve_output() -> Path:
    raw = os.environ.get("ENTRY_OUTPUT", "").strip()
    if raw:
        path = Path(raw)
        # A directory may not exist yet when the harness hands it over,
        # so a suffix-less path counts as a folder, not a bare filename.
        if path.is_dir() or raw.endswith(os.sep) or not path.suffix:
            return path / "entry.txt"
        return path
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        folder = os.environ.get(name, "").strip()
        if folder:
            return Path(folder) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(ENTRY)}")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if ENTRY != ENTRY.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    target = resolve_output()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
