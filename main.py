"""Write the make.fun entry text to the requested output folder."""

import os
import sys
from pathlib import Path

TEXT = "Pour 10 ml of perfumer's alcohol into the jar you keep for buttons. Drop in the oils one at a time, counting aloud the way you count stitches: orange 6, bergamot 4, rose 6, jasmine 3, lychee 3, patchouli 5, vetiver 3, vanilla 2, musk 2."

assert 1 <= len(TEXT) <= 280

folder = Path(
    os.environ.get("MAKEFUN_OUTPUT_DIR")
    or os.environ.get("OUTPUT_DIR")
    or "/output"
)
folder.mkdir(parents=True, exist_ok=True)
(folder / "entry.txt").write_bytes(TEXT.encode("utf-8"))

print(len(TEXT), file=sys.stderr)
