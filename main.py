"""Copy the one-line CAPTCHA entry to the output directory.

Reads text.txt next to this script and writes it to entry.txt inside the
output directory, resolved as MAKEFUN_OUTPUT_DIR, then /output, then the
script's own directory.
"""

import os
import shutil
import sys

SPDX = "SPDX-License-Identifier: MIT"


def resolve_output_dir():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    return os.path.dirname(os.path.abspath(__file__))


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "text.txt")
    out_dir = resolve_output_dir()
    dst = os.path.join(out_dir, "entry.txt")
    if not os.path.isfile(src):
        print("error: text.txt not found next to main.py", file=sys.stderr)
        return 1
    if os.path.getsize(src) == 0:
        print("error: text.txt is empty", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    # shutil.copyfile preserves bytes exactly; if src and dst are the same
    # file (output dir == script dir), the copy is already done.
    try:
        shutil.copyfile(src, dst)
    except shutil.SameFileError:
        pass
    print("wrote %s" % dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
