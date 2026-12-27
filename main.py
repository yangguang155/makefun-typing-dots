"""Write the one-line typing-dots entry to the output directory.

Editor revision at submission time (2026-12-27): entrypoint rewritten
in a plainer style; the entry line is byte-identical to the final
that won the blind judging rounds.
"""

import os

ENTRY = (
    "At 11:40pm I texted 'landed, Gate B.' Dad typed 7 minutes, "
    "then sent 'ok.' The other 6:58 deleted the pickup offer; "
    "I took the $38 bus."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
