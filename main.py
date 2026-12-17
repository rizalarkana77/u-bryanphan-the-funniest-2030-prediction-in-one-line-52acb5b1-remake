#!/usr/bin/env python3
"""Remake entry for make.fun "The Funniest 2030 Prediction in One Line".

Writes one funny, realistic, wholesome one-line prediction about 2030
(at most 160 characters) to entry.txt in the output directory:
$MAKEFUN_OUTPUT_DIR if set, else /output if it exists, else ./out.
Standard library only, fully deterministic.
"""

import hashlib
import os
import sys

# The remake line: the meeting still happens in 2030, but both sides of it
# have been quietly outsourced. My assistant presents, your assistant
# listens, and the humans nod along to a summary the machine wrote about
# its own performance. One sentence, no brands, no slang, twist at the end.
LINE = (
    "In 2030, meetings will be my AI presenting to your AI while we both "
    "pretend we read the summary it wrote about itself."
)
EXPECTED_CHARS = 118
EXPECTED_SHA256 = "70a5762f5e60eece486ab2e6c1c9e957ff9854d2e8d6d373cd03acbd74b6c561"


def main() -> int:
    # Gate rule: UTF-8 text of 1-160 characters, not only whitespace, one line.
    if not 1 <= len(LINE) <= 160 or not LINE.strip():
        print(f"invalid entry: {len(LINE)} chars, must be 1-160", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("invalid entry: must be a single line", file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("invalid entry: no leading or trailing whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else "out"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)

    digest = hashlib.sha256(LINE.encode("utf-8")).hexdigest()
    if len(LINE) != EXPECTED_CHARS or digest != EXPECTED_SHA256:
        print("invalid entry: line drifted from the submitted text", file=sys.stderr)
        return 1
    print(LINE)
    print(f"wrote {out_path} ({len(LINE)} chars) sha256={digest}")

    # Read-back verification: the file on disk must be byte-identical to LINE.
    with open(out_path, encoding="utf-8", newline="") as fh:
        read_back = fh.read()
    if read_back != LINE:
        print(f"verification failed: {out_path} does not match the line", file=sys.stderr)
        return 1
    read_back_digest = hashlib.sha256(read_back.encode("utf-8")).hexdigest()
    if read_back_digest != digest:
        print(
            f"verification failed: read-back sha256 {read_back_digest} != {digest}",
            file=sys.stderr,
        )
        return 1
    print(f"verified {out_path}: read-back matches, sha256={read_back_digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
