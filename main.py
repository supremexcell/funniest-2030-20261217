"""Funniest 2030 Prediction entry.

Writes one wholesome, believable one-line prediction about 2030 to
entry.txt in the output directory (argv[1], else MAKEFUN_OUTPUT_DIR,
else OUTPUT_DIR, else /output). Deterministic, standard library only.
"""

import hashlib
import os
import sys
from pathlib import Path

LINE = (
    "By 2030, every home has a robot that folds the laundry "
    "— and every family still has The Chair where the laundry lives."
)


def fail(message):
    print(f"main.py: {message}", file=sys.stderr)
    raise SystemExit(1)


def output_dir():
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return Path(value)
    return Path("/output")


def main():
    if not 1 <= len(LINE) <= 160:
        fail(f"line is {len(LINE)} characters, outside the 1-160 gate")
    if not LINE.strip():
        fail("line is only whitespace")
    if "2030" not in LINE:
        fail("line never mentions 2030")
    if "\n" in LINE or "\r" in LINE:
        fail("line is not a single line")
    if "  " in LINE:
        fail("line contains a double space")
    if not LINE.endswith("."):
        fail("line does not end with a full stop")

    repo_dir = Path(__file__).resolve().parent
    out = output_dir()
    if out.resolve() == repo_dir or repo_dir in out.resolve().parents:
        fail("output directory is inside the repository")

    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(LINE, encoding="utf-8")

    written = target.read_bytes()
    if written.decode("utf-8") != LINE:
        fail("read-back does not match the intended line")
    digest = hashlib.sha256(written).hexdigest()
    print(f"wrote {target} ({len(LINE)} characters, sha256 {digest})")


if __name__ == "__main__":
    main()
