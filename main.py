"""Tiny Robot Baker: deliver the finished picture to /output/entry.png.

The artwork (loaf.jpg, a 1024x1024 JPEG, which the bounty gate accepts
alongside PNG) ships in this repository next to this file. The program
copies it byte-for-byte, deterministically: no network, no clock, no
randomness, so two runs always produce identical output.
"""

import os
import shutil
import sys

MAX_BYTES = 1_048_576  # bounty gate: at most 1 MiB


def source_path() -> str:
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "loaf.jpg")


def output_path() -> str:
    # The grader reads /output/entry.png; allow an override for local tests.
    override = os.environ.get("ENTRY_OUTPUT")
    if override:
        return override
    return os.path.join("/output", "entry.png")


def main() -> int:
    src = source_path()
    dst = output_path()

    with open(src, "rb") as fh:
        head = fh.read(3)
        fh.seek(-2, os.SEEK_END)
        tail = fh.read(2)
    if head != b"\xff\xd8\xff" or tail != b"\xff\xd9":
        print(f"loaf.jpg is not a complete JPEG (head={head!r} tail={tail!r})",
              file=sys.stderr)
        return 1

    size = os.path.getsize(src)
    if size > MAX_BYTES:
        print(f"loaf.jpg is {size} bytes, over the 1 MiB gate", file=sys.stderr)
        return 1

    parent = os.path.dirname(os.path.abspath(dst))
    os.makedirs(parent, exist_ok=True)
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)  # grader reads outputs as another user
    print(f"wrote {dst} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
