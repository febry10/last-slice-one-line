"""Last Slice, One Line — entry program (program/v1).

Writes a single line, spoken by the last slice of pizza nobody took,
to /output/entry.txt, the only artifact the judge reads.

The line: one concrete, specific detail (the olives) plus a deadpan
twist that lands at the end — the slice has spent all night being
punished for a topping it never even chose. The complaint is not
"nobody loves me"; it is an injustice about a topping, which gives the
judge a surprise and a second meaning to weigh. One voice, one
sentence, punch at the end.
"""

import hashlib
import os

LINE = (
    "Nobody took me because of the olives \u2014 "
    "I've spent all night being punished for a topping I never even chose."
)

# sha256 of the exact bytes written to /output/entry.txt (no trailing newline).
EXPECTED_SHA256 = "b5545024d43631d09afac311632c384ace9ece9610019b9fb18390813894ad8c"

# Gate caps: 140 characters max, 110 bytes for this exact line.
MAX_CHARS = 140
EXPECTED_BYTES = 110


def main() -> None:
    # Gate (mirrors the sealed scorer): UTF-8 text, 1-140 characters,
    # not only white space, no newline. The tie-break is by bytes, so
    # the byte length is checked explicitly as well.
    assert "\n" not in LINE and 1 <= len(LINE) <= MAX_CHARS
    assert LINE.strip()
    assert len(LINE.encode("utf-8")) == EXPECTED_BYTES
    out_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    # Post-write verification: read the entry back and confirm it is
    # byte-for-byte the line above (gate + content + sha256), with no
    # trailing newline smuggled in by the writer.
    with open(out_path, "rb") as f:
        written = f.read()
    assert written == LINE.encode("utf-8")
    assert not written.endswith(b"\n")
    assert hashlib.sha256(written).hexdigest() == EXPECTED_SHA256


if __name__ == "__main__":
    main()
