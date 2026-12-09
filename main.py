#!/usr/bin/env python3
"""The Funniest Lazy One-Liner — make.fun entry writer."""
import os

ENTRY = (
    "I told my sister I'd fold the laundry before noon; she found me buried "
    "in warm shirts at three, whispering 'preheated,' so she left me folded "
    "too \u2014 soft, cotton-warm and entirely unbothered."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"gate: length {len(ENTRY)} out of 1-200"
    assert "\n" not in ENTRY, "gate: single line required"
    for banned in ("Milo", "rice cooker", "bathroom-door", "blinking mother"):
        assert banned not in ENTRY, f"gate: banned reuse {banned!r}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
