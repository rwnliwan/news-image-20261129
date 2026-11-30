#!/usr/bin/env python3
"""news-image-20261129 entrypoint.

Copies the pre-rendered front-page image (entry.png, shipped at the
repository root) to the grader output directory as entry.png.

Standard library only; no network; deterministic: the output bytes are
exactly the bytes of the shipped image.
"""

import hashlib
import os
import shutil
import sys
from pathlib import Path

# Magic bytes for the two image formats the gate accepts.
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
JPEG_MAGIC = b"\xff\xd8\xff"

MAX_BYTES = 1_048_576  # 1 MiB gate limit

# sha256 of the blank placeholder shipped during prep (29 Nov). Refusing
# it here stops an accidental submit of the placeholder front page.
PLACEHOLDER_SHA256 = (
    "2058b1b4a96601a860e2aa0a1f5c5f0c80eb855907d9116a7025bf9f047709a5"
)


def fail(message: str) -> "SystemExit":
    print(f"error: {message}", file=sys.stderr)
    return SystemExit(1)


def main() -> int:
    repo_root = Path(__file__).resolve().parent
    source = repo_root / "entry.png"
    if not source.is_file():
        raise SystemExit(fail(f"entry.png not found next to main.py ({source})"))

    data = source.read_bytes()
    if len(data) == 0:
        raise SystemExit(fail("entry.png is empty"))
    if len(data) > MAX_BYTES:
        raise SystemExit(
            fail(f"entry.png is {len(data)} bytes, over the {MAX_BYTES} byte limit")
        )
    if hashlib.sha256(data).hexdigest() == PLACEHOLDER_SHA256:
        raise SystemExit(
            fail("entry.png is still the blank placeholder — replace it "
                 "with the final front page before submitting")
        )
    if not (data.startswith(PNG_MAGIC) or data.startswith(JPEG_MAGIC)):
        raise SystemExit(fail("entry.png is neither PNG nor JPEG (bad magic bytes)"))

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(source, target)

    digest = hashlib.sha256(target.read_bytes()).hexdigest()
    print(f"wrote {target} ({len(data)} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
