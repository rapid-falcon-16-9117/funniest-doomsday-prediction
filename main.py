"""Write the doomsday prediction entry for make.fun.

Writes one line naming the predicted end-of-the-world day and a short
funny reason to entry.txt in the output directory.
"""

import os
import sys

LINE = (
    "April 1, 2027: the world ends on April Fool's Day, when the universe "
    "admits the last 4.5 billion years were a prank \u2014 and the punchline is us."
)


def main() -> int:
    # Gate self-check: entry must be UTF-8 text of 1 to 200 characters.
    if not 1 <= len(LINE) <= 200:
        print(f"entry length {len(LINE)} outside 1-200", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
