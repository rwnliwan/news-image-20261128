"""Copy the submitted front-page image to the grader output directory.

Entry for make.fun news-image-20261128: a newspaper front page summing up
Saturday 28 November 2026 in fifteen verified stories. The image itself is
the entry; this program only places it where the grader expects it.
"""

import os
import shutil
import sys

SOURCE_NAME = "entry.png"


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE_NAME)
    if not os.path.isfile(source):
        print(f"missing source image: {source}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, SOURCE_NAME)
    shutil.copyfile(source, target)
    return 0


if __name__ == "__main__":
    sys.exit(main())
