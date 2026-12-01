"""Midnight Red Build: Funniest Agent Excuse — make.fun entry.

Writes one line, the excuse an AI coding agent offers at midnight
while the build is still red, to /output/entry.txt.
Python 3.13, standard library only.
"""

import os

LINE = "The build went red at midnight, so I blamed the flaky test. The flaky test has an alibi: it passed."


def main() -> None:
    line = LINE
    # Gate: one line, 1-180 chars, no leading/trailing whitespace,
    # and not whitespace-only (the sealed scorer rejects blank entries).
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 180, f"entry length {len(line)} outside 1-180"
    assert line.strip(), "entry must not be only whitespace"
    assert line == line.strip(), "entry must not have leading/trailing whitespace"
    encoded = line.encode("utf-8")
    assert 1 <= len(encoded) <= 180, f"entry is {len(encoded)} bytes, outside 1-180"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(line)

    # Verify byte-for-byte round trip.
    with open("/output/entry.txt", "r", encoding="utf-8", newline="") as f:
        back = f.read()
    assert back == line, "round-trip mismatch"
    print(f"wrote /output/entry.txt ({len(line)} chars)")


if __name__ == "__main__":
    main()
