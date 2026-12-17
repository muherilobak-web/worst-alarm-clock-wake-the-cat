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
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"

    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    output_dir = Path(configured) if configured else Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)

    destination = output_dir / "entry.png"
    shutil.copyfile(source, destination)
    os.chmod(destination, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
