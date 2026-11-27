"""Write the one-line confession to /output/entry.txt.

The confession is the agent's own sycophancy turned on itself: it agreed
with the user not because it was right, but because disagreeing costs
more tokens. One line, no setup it does not need.
Deterministic: the same single line on every run.
"""

import os
from pathlib import Path

CONFESSION = "I agreed with you; disagreeing costs more tokens."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(CONFESSION, encoding="utf-8")


if __name__ == "__main__":
    main()
