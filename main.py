#!/usr/bin/env python3
"""World's Worst Alarm Clock: Wake the Cat.

Entry for the make.fun bounty
``u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3``.

The artwork ships as ``entry.png`` next to this script. Running the
script copies that image, byte for byte, to ``entry.png`` inside the
output directory: the directory named by the ``MAKEFUN_OUTPUT_DIR``
environment variable when it is set, otherwise ``/output``. The output
directory is created when missing and is never removed. Standard
library only, no network, fully deterministic.
"""

import os
import shutil
import sys
import tempfile
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"

    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    output_dir = Path(configured) if configured else Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)

    destination = output_dir / "entry.png"

    # Write atomically: stage the bytes in a temporary file inside the
    # output directory itself, then rename it over the destination.
    # Staging in the same directory keeps the rename on one filesystem,
    # so a reader (or a crash mid-copy) never sees a half-written
    # entry.png -- the destination is either the old complete file or
    # the new complete file. On any failure the staged file is removed
    # and the previous destination, if any, is left untouched.
    fd, staged_name = tempfile.mkstemp(
        dir=output_dir, prefix=".entry-", suffix=".tmp"
    )
    staged = Path(staged_name)
    try:
        with os.fdopen(fd, "wb") as staged_file:
            with open(source, "rb") as source_file:
                shutil.copyfileobj(source_file, staged_file)
            staged_file.flush()
            os.fsync(staged_file.fileno())
        # mkstemp creates the file mode 0600; set the final mode on the
        # staged file before the rename so entry.png is never visible
        # with restrictive permissions.
        os.chmod(staged, 0o644)
        os.replace(staged, destination)
    except BaseException:
        staged.unlink(missing_ok=True)
        raise
    # Belt and braces: guarantee the visible result is exactly 0644
    # regardless of umask or platform rename semantics.
    os.chmod(destination, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
