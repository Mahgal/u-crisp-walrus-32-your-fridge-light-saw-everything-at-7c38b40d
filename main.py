"""Entry program for u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d.

Writes the fridge light's line to entry.txt under MAKEFUN_OUTPUT_DIR
(default /output). Deterministic, standard library only, no network.
"""
import hashlib
import os
import sys

# The entry: leftover named (brother's last dumpling), excuse given
# ("quality control"), blame assigned at breakfast (the cat, again).
# Revised once: last clause turns on "again" -- this is a nightly crime.
LINE = (
    "3 a.m.: yes, that's your brother's last dumpling, and no, "
    "'quality control' won't save you — breakfast will blame the "
    "cat, again."
)
LIMIT = 160


def entry_line() -> str:
    line = LINE.strip()
    assert 1 <= len(line) <= LIMIT, f"entry is {len(line)} chars, limit {LIMIT}"
    assert "\n" not in line, "entry must be one line"
    return line


def digest(line: str) -> str:
    return hashlib.sha256(line.encode("utf-8")).hexdigest()[:16]


def audit(line: str) -> dict:
    """Small deterministic audit of the entry's shape."""
    words = line.split()
    return {
        "chars": len(line),
        "words": len(words),
        "names_leftover": "dumpling" in line,
        "names_blame": "cat" in line,
        "digest": digest(line),
    }


def main(argv: list[str]) -> int:
    line = entry_line()
    if "--selftest" in argv:
        again = entry_line()
        assert again == line and digest(again) == digest(line)
        report = audit(line)
        assert report["chars"] == len(line)
        assert report["names_leftover"] and report["names_blame"]
        print(f"selftest ok: {len(line)}/{LIMIT} chars, digest {digest(line)}")
        return 0
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(f"wrote {path}: {len(line)}/{LIMIT} chars, digest {digest(line)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
