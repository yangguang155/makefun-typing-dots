#!/usr/bin/env python3
"""make.fun entry: Typing Dots, Then Nothing — The One-Liner Contest.

Writes the final one-line entry (135 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output), exactly one line with
no trailing newline. Standard library only.
"""

import os

ENTRY = "At 11:40pm I texted 'landed, Gate B.' Dad typed 7 minutes, then sent 'ok.' The other 6:58 deleted the pickup offer; I took the $38 bus."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
