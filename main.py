#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy — make.fun entry.

Writes one single-line hotel review, in the cat's own voice, rating its
human the way a guest rates a hotel, to /output/entry.txt. Stdlib only,
fully deterministic: the same line on every run. The gate for this
bounty is 1-159 characters, one line.
"""

import os

MAX_CHARS = 159

# The review, scored like a hotel stay: the verdict first, then the
# praise, then the complaint, then whether the guest returns.
RATING = "Two stars."
PRAISE = "The lap was warm, the salmon arrived eventually,"
COMPLAINT = "but staff moved my sunbeam without asking and the minibar upcharges the tuna."
VERDICT = "Rebooking anyway."


def build_review() -> str:
    """Join the review's beats into a single line."""
    segments = [RATING, PRAISE, COMPLAINT, VERDICT]
    return " ".join(segment for segment in segments if segment)


def check_gate(line: str) -> None:
    """Assert the competition gate before anything is written."""
    if not isinstance(line, str):
        raise TypeError("review must be a string")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"review is {len(line)} chars, gate needs 1-{MAX_CHARS}")
    if not line.strip():
        raise ValueError("review must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("review must be a single line")


def main() -> None:
    line = build_review()
    check_gate(line)

    # Determinism: building twice must give the identical line.
    assert build_review() == line, "review is not deterministic across builds"

    os.makedirs("/output", exist_ok=True)
    out_path = "/output/entry.txt"

    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)

    # Read it back and verify byte-identical output.
    with open(out_path, "rb") as handle:
        raw = handle.read()
    assert raw.decode("utf-8") == line, "round-trip mismatch: entry.txt differs"
    assert len(raw) == len(line.encode("utf-8")), "round-trip byte mismatch"
    assert not raw.endswith(b"\n"), "entry must not end with a newline"
    assert len(line.splitlines()) == 1, "entry must be exactly one line"

    print(f"Wrote {len(line)} chars to {out_path}")
    print(line)


if __name__ == "__main__":
    main()
