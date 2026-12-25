"""Paw Raised, Mug Down.

Writes the entry picture for make.fun's "The Cat Clearly Did Not Knock
Over That Mug" bounty: one square picture of an orange tabby sitting
calmly beside a freshly toppled coffee mug, one paw raised, wearing its
most convincing innocent face.

The picture ships in this repository as entry.jpg (1024x1024 JPEG). The
gate accepts a whole PNG or JPEG at /output/entry.png, at most 1 MiB, so
this program checks the shipped file really is a JPEG within that size
cap and copies its bytes to the output path unchanged -- no re-encoding,
no network, no secrets, nothing read from outside the repository.
"""

import os
import shutil

MAX_BYTES = 1_048_576  # the gate's 1 MiB cap
JPEG_MAGIC = b"\xff\xd8\xff"


def output_path():
    """Where the grader expects the picture.

    MAKEFUN_OUTPUT_DIR overrides the default /output directory, which is
    handy for a local test run.
    """
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.png")


def check_source(source):
    """Fail loudly if the shipped picture is not a gate-sized JPEG."""
    size = os.path.getsize(source)
    if size > MAX_BYTES:
        raise SystemExit(f"entry.jpg is {size} bytes, over the 1 MiB gate cap")
    with open(source, "rb") as handle:
        magic = handle.read(len(JPEG_MAGIC))
    if magic != JPEG_MAGIC:
        raise SystemExit("entry.jpg does not start with JPEG magic bytes")
    return size


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.jpg")
    size = check_source(source)
    target = output_path()
    os.makedirs(os.path.dirname(target), exist_ok=True)
    shutil.copyfile(source, target)
    print(f"wrote {target} ({size} bytes)")


if __name__ == "__main__":
    main()
