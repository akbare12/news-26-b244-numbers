#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261126 (account b244).

The entry is a one-page newspaper front page, "THE WORLD IN ONE DAY",
summing up Thursday 26 November 2026: a giant serif date title, a strip
of six big numbers, a region bar with counts, a "THE DAY IN UTC" strip,
three equal hero columns (Macy's 100th parade postponed by the storm;
India marks 18 years since the 26/11 Mumbai attacks; Gukesh draws Game 3
of the World Chess Championship in 60 moves, level at 1.5-1.5), ten
illustrated cards, a dotted world map with numbered pins, an ALSO column,
a red-bordered DATE CHECK box (stories that are NOT 26 Nov news), a HOW
SURE legend, and a sources footer. 37 stories in total.

The image is rendered at build time by gen.py (Pillow) into entry.png
next to this file. This program is intentionally standard-library only:
it copies that pre-rendered PNG into the grader's output directory, so
it runs identically in the stdlib-only sandbox with no network and no
third-party packages. The copy is a direct shutil.copyfile to the final
path (mode 0644, readable by every user); no temporary file, no rename.
"""

import hashlib
import os
import shutil
import sys

# The pre-rendered front page shipped in this repository.
ENTRY = "entry.png"

# The output directory the grader provides; "out" is the local default.
OUTPUT_ENV = "MAKEFUN_OUTPUT_DIR"

# The competition's hard caps from RULES.txt: at most 1024x1024 pixels
# and at most 1 MiB. The PNG header carries width and height as big-endian
# 32-bit values at bytes 16..24; the file size is checked directly.
MAX_PIXELS = 1024
MAX_BYTES = 1048576

# PNG signature: 89 50 4E 47 0D 0A 1A 0A. Anything else is not our entry.
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def fail(message):
    """Report a problem on stderr and exit non-zero."""
    print("main.py: " + message, file=sys.stderr)
    return 1


def read_png_header(path):
    """Return (width, height) from a PNG file, or None if it is not a PNG."""
    with open(path, "rb") as handle:
        head = handle.read(33)
    if len(head) < 33:
        return None
    if head[:8] != PNG_MAGIC:
        return None
    if head[12:16] != b"IHDR":
        return None
    width = int.from_bytes(head[16:20], "big")
    height = int.from_bytes(head[20:24], "big")
    return width, height


def sha256_file(path):
    """Return the hex sha256 of a file, read in 64 KiB chunks."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            chunk = handle.read(65536)
            if not chunk:
                break
            digest.update(chunk)
    return digest.hexdigest()


def main():
    """Copy entry.png to MAKEFUN_OUTPUT_DIR/entry.png after checks."""
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, ENTRY)
    if not os.path.isfile(source):
        return fail("missing " + ENTRY + " next to main.py")
    size = os.path.getsize(source)
    if size > MAX_BYTES:
        return fail("entry.png is %d bytes, over the 1 MiB cap" % size)
    dims = read_png_header(source)
    if dims is None:
        return fail("entry.png is not a valid PNG file")
    width, height = dims
    if width > MAX_PIXELS or height > MAX_PIXELS:
        return fail("entry.png is %dx%d, over the 1024x1024 cap"
                    % (width, height))
    out_dir = os.environ.get(OUTPUT_ENV, "out")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, ENTRY)
    shutil.copyfile(source, dest)
    os.chmod(dest, 0o644)
    if os.path.getsize(dest) != size:
        return fail("copied entry.png is %d bytes, expected %d"
                    % (os.path.getsize(dest), size))
    if sha256_file(dest) != sha256_file(source):
        return fail("copied entry.png hash differs from the source")
    print("wrote %s (%dx%d, %d bytes, sha256 %s)"
          % (dest, width, height, size, sha256_file(dest)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
