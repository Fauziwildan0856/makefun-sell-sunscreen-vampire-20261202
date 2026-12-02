"""Sell Sunscreen to a Vampire -- make.fun entry program.

Writes a single line that sells sunscreen to a vampire to
$MAKEFUN_OUTPUT_DIR/entry.txt, then verifies the competition gate:
UTF-8 text, 1-199 characters, not whitespace-only.

Standard library only.
"""

import hashlib
import os
import sys

ENTRY = (
    "Vampire, stop hiding till midnight \u2014 buy one bottle of SPF 100 "
    "and you can finally queue for the 9 a.m. brunch you have missed "
    "for three centuries."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    text = ENTRY
    if not (1 <= len(text) <= 199):
        print(f"gate failed: entry is {len(text)} characters (need 1-199)",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("gate failed: entry is whitespace-only", file=sys.stderr)
        return 1

    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)

    # Read-back verification: the file on disk must be exactly ENTRY.
    with open(path, "rb") as f:
        on_disk = f.read()
    expected = text.encode("utf-8")
    if on_disk != expected:
        print(f"gate failed: read-back mismatch "
              f"({len(on_disk)} bytes on disk, {len(expected)} expected)",
              file=sys.stderr)
        return 1

    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    print(f"entry ({len(text)} chars): {text}")
    print(f"sha256: {digest}")
    print(f"wrote: {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
