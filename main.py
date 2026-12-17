#!/usr/bin/env python3
"""Cron Job Confessions — make.fun entry generator.

Writes the one-line entry to /output/entry.txt (or argv[1] if given).
Stdlib only, deterministic, UTF-8, no trailing newline.
"""

import os
import sys

ENTRY = (
    "Sorry, my excuse has its own cron job — monthly in theory, "
    "every minute in practice, so it wouldn't be late."
)

MAX_CHARS = 140
MAX_UTF8_BYTES = MAX_CHARS * 4
REQUIRED_TERMS = ("excuse", "own cron job", "monthly", "every minute")


def validate(entry: str) -> bytes:
    """Return the entry encoded as UTF-8, or exit with a clear reason."""
    if not (1 <= len(entry) <= MAX_CHARS):
        raise SystemExit(f"entry length {len(entry)} outside 1-{MAX_CHARS} chars")
    if "\n" in entry or "\r" in entry:
        raise SystemExit("entry must be a single line")
    if entry != entry.strip():
        raise SystemExit("entry must not have leading/trailing whitespace")
    missing = [term for term in REQUIRED_TERMS if term not in entry]
    if missing:
        raise SystemExit(f"entry missing required term(s): {', '.join(missing)}")
    data = entry.encode("utf-8")
    if len(data) > MAX_UTF8_BYTES:
        raise SystemExit(
            f"entry is {len(data)} UTF-8 bytes, over the {MAX_UTF8_BYTES}-byte cap"
        )
    if data.decode("utf-8") != entry:
        raise SystemExit("entry does not round-trip through UTF-8")
    return data


def main() -> int:
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"

    data = validate(ENTRY)

    parent = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(parent, exist_ok=True)

    with open(out_path, "wb") as fh:
        fh.write(data)

    with open(out_path, "rb") as fh:
        read_back = fh.read()
    if read_back != data:
        raise SystemExit("read-back verification failed")

    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
