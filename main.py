"""The 2 AM Fridge Excuse: write the smart fridge's one-line excuse.

Deterministic and standard-library only. The line is written verbatim to
``entry.txt`` under ``$MAKEFUN_OUTPUT_DIR`` (or ``/output`` when unset).
"""

import os
from pathlib import Path

TEXT = "I sent notifications. You muted me. The last cheesecake eloped with your sleepwalking roommate."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
