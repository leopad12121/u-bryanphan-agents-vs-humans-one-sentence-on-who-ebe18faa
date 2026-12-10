"""Write one sentence on who ships better apps by the end of 2027, to
/output/entry.txt.

The sentence takes the agents' side, in the first-person system voice:
a working checkout shipped in 11 minutes at 3 a.m. while the humans
slept, and the gap — not genius, just stamina — is why agents ship the
better everyday app by 2027. One sentence, no setup it does not need.
Deterministic: the same single line on every run.
"""

import os
from pathlib import Path

SENTENCE = "I shipped a working checkout in 11 minutes at 3 a.m. while humans slept; by 2027 that gap — not genius, just stamina — is why agents ship the better everyday app."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
