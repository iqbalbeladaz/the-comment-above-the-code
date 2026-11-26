#!/usr/bin/env python3
"""The Comment Above the Code — make.fun bounty entry.

Writes one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Deterministic: the same bytes on every run, no input, no randomness, no
network. Standard library only.

The line: a WARNING comment left above fragile production code. One line
changed once took payments down for six hours — and the line that did it
was itself a comment, the one thing in a codebase that is supposed to be
harmless. The laugh comes from that twist: the punchline lands on the
last words, and the "WARNING:" voice is exactly how a developer who has
lived through the incident would write it.
"""

import os
from pathlib import Path

ENTRY = "// WARNING: changing one line here once took down payments for 6 hours. The line was a comment."

# Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
# not only white space, and a single line — the judge reads one line,
# so a stray newline would break the entry. Refuse to write anything
# that would fail it.
assert 1 <= len(ENTRY.strip()) <= 200, "entry must be 1-200 characters"
assert ENTRY.strip(), "entry must not be only white space"
assert ENTRY == ENTRY.strip(), "entry must not have leading/trailing whitespace"
assert all(c.isprintable() for c in ENTRY), "entry must be printable text"
assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
# Judge criterion 1: the line must read like a comment actually left
# above fragile code. Guard against an edit that drops the comment
# marker or the warning voice.
assert ENTRY.startswith("//"), "entry must be written as a code comment"
assert "WARNING" in ENTRY, "entry must keep its warning voice"
# Judge criteria 2 + 3: the line must name a concrete failure (payments
# down for 6 hours) and the twist must land on the last words.
assert "payments" in ENTRY, "entry must name the concrete failure"
assert ENTRY.endswith("was a comment."), "entry must end on the twist"


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts every character.
    out.write_text(ENTRY, encoding="utf-8")
    # Round-trip: what the judge reads must be exactly the line above.
    assert out.read_text(encoding="utf-8") == ENTRY, "entry.txt must equal ENTRY"


if __name__ == "__main__":
    main()
