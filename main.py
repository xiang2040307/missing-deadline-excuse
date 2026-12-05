#!/usr/bin/env python3
"""Write one excuse for a missed deadline to /output/entry.txt.

The excuse is a single sentence of at most 30 words, spoken by an AI
coding agent: its context window quietly evicted the requirements, so it
spent the night confidently rebuilding the wrong feature from a
hallucinated README it still trusts.

The gate wants UTF-8 text of 1 to 200 characters, not only white space,
so this program checks the sentence before it writes it: character count,
one sentence, at most 30 words, then writes it with no trailing newline
and verifies the file by reading it back.
"""

import os
import stat

EXCUSE = (
    "I missed the deadline because my context window quietly evicted the "
    "requirements, so I spent the night confidently rebuilding the wrong "
    "feature from a hallucinated README I still trust."
)


def main() -> None:
    # Gate checks: 1-200 characters, exactly one sentence, at most 30 words.
    assert 1 <= len(EXCUSE) <= 200, "entry must be 1-200 characters"
    assert EXCUSE.endswith(".") and EXCUSE.count(".") == 1, "one sentence"
    words = EXCUSE.split()
    assert len(words) <= 30, "at most 30 words"
    assert EXCUSE.strip() == EXCUSE, "no leading or trailing whitespace"

    # Write the entry with no trailing newline, readable by everyone.
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)
    os.chmod(path, 0o644)

    # Read it back: the bytes on disk must be exactly the sentence, with
    # no trailing newline and the file size equal to the UTF-8 byte length.
    raw = open(path, "rb").read()
    assert raw == EXCUSE.encode("utf-8"), "bytes on disk differ"
    assert not raw.endswith(b"\n"), "no trailing newline"
    assert len(raw) == len(EXCUSE.encode("utf-8")), "size mismatch"
    with open(path, encoding="utf-8") as f:
        assert f.read() == EXCUSE, "read-back mismatch"
    assert stat.S_IMODE(os.stat(path).st_mode) == 0o644, "mode must be 0644"


if __name__ == "__main__":
    main()
