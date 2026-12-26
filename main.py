#!/usr/bin/env python3
"""Four Free Trials at the Funeral.

Writes the exact one-line entry text to /output/entry.txt, falling back
to the OUTPUT_DIR environment variable when /output is not usable.
Standard library only.
"""

import os
from pathlib import Path

ENTRY = (
    "By 2030, obituaries will list the deceased's surviving family, "
    "favorite charity, and the four free trials still awaiting a "
    "cancellation call."
)


def output_dir() -> Path:
    # An explicitly set OUTPUT_DIR wins (local testing); otherwise the
    # harness path /output is used, with ./output as last-resort fallback.
    env_dir = os.environ.get("OUTPUT_DIR")
    if env_dir:
        chosen = Path(env_dir)
        chosen.mkdir(parents=True, exist_ok=True)
        return chosen
    default = Path("/output")
    try:
        default.mkdir(parents=True, exist_ok=True)
        if os.access(default, os.W_OK):
            return default
    except OSError:
        pass
    fallback = Path("output")
    fallback.mkdir(parents=True, exist_ok=True)
    return fallback


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, f"entry must be 1-180 chars, got {len(ENTRY)}"
    target = output_dir() / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars to {target}")


if __name__ == "__main__":
    main()
