"""Write the one-star review of Planet Earth to entry.txt.

The review text is fixed, so every run produces byte-identical output.
The output directory is created first when it does not exist yet.
"""

import os
import sys
from pathlib import Path

ENTRY_TEXT = "One star. Constant noise from the neighbors, and the management's solution to weather is \"wait.\" Gravity is aggressive and non-negotiable. Local wildlife actively tries to eat you, and customer service is nonexistent. The ocean is salty and full of things with teeth. Also the sun is a fire hazard. Would not recommend for extended stays."


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.txt"
    destination.write_text(ENTRY_TEXT + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
