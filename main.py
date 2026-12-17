"""Write one short grandma one-liner for a make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = "Your grandfather is mowing the lawn in his church clothes. The neighbors are taking sides."


def output_dir() -> Path:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        name = os.environ["MAKEFUN_OUTPUT_DIR"]
    elif "OUTPUT_DIR" in os.environ:
        name = os.environ["OUTPUT_DIR"]
    else:
        name = "/output"
    folder = Path(name)
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    entry = output_dir() / "entry.txt"
    entry.write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
