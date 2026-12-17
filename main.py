#!/usr/bin/env python3
"""Write the competition entry line to entry.txt."""

import hashlib
import os
import sys
from pathlib import Path

ENTRY_LINE = (
    "By 2030, every home has a robot that folds the laundry "
    "\u2014 and every family still has The Chair where the laundry lives."
)


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    sys.exit(1)


def check_line(text):
    if not 1 <= len(text) <= 160:
        fail("entry line length must be between 1 and 160 characters")
    if not text.strip():
        fail("entry line must not be whitespace only")
    if "2030" not in text:
        fail('entry line must contain "2030"')
    if "\n" in text or "\r" in text:
        fail("entry line must not contain a newline or carriage return")
    if "  " in text:
        fail("entry line must not contain a double space")
    if not text.endswith("."):
        fail("entry line must end with a full stop")


def resolve_output_dir(argv):
    if len(argv) > 1:
        return Path(argv[1])
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return Path(value)
    return Path("/output")


def ensure_outside_repo(output_dir):
    repo_dir = Path(__file__).resolve().parent
    resolved_output = output_dir.expanduser().resolve()
    try:
        resolved_output.relative_to(repo_dir)
    except ValueError:
        return resolved_output
    fail("output directory must not be inside the repository directory")


def main(argv=None):
    if argv is None:
        argv = sys.argv

    check_line(ENTRY_LINE)

    output_dir = ensure_outside_repo(resolve_output_dir(argv))
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY_LINE, encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8")
    if written != ENTRY_LINE:
        fail("entry.txt content does not match the intended line")

    digest = hashlib.sha256(written.encode("utf-8")).hexdigest()
    print(digest)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
