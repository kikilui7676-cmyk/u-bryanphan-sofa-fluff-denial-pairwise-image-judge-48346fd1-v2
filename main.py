#!/usr/bin/env python3
"""Sofa Fluff Denial (v2).

Second iteration of the entry: a golden retriever denying everything
from inside a blizzard of sofa-cushion fluff. This script publishes the
artwork by copying entry.png into $MAKEFUN_OUTPUT_DIR.
"""

import hashlib
import os
import sys
from pathlib import Path


def publish(source: Path, out_dir: Path) -> Path:
    data = source.read_bytes()
    # Validate before writing anything: real PNG, under the 1 MiB cap.
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError("entry.png is missing its PNG signature")
    if len(data) >= 1024 * 1024:
        raise ValueError("entry.png must be smaller than 1 MiB")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    target.write_bytes(data)
    return target


def main() -> int:
    source = Path(__file__).resolve().parent / "entry.png"
    if not source.is_file():
        print(f"cannot find {source}", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    try:
        target = publish(source, out_dir)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    # Byte-identity check between the shipped asset and the output.
    if hashlib.sha256(source.read_bytes()).digest() != hashlib.sha256(
        target.read_bytes()
    ).digest():
        print("output does not match entry.png", file=sys.stderr)
        return 1
    sha = hashlib.sha256(target.read_bytes()).hexdigest()
    print(f"published {target} ({target.stat().st_size} bytes) sha256={sha}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
