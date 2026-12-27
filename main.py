"""Typing Dots, Then Nothing — one-line entry writer.

Submission-time editor pass (2026-12-27): the entrypoint was
rewritten once more for plainness after a local run, then
touched up in a second pass; the joke
itself is unchanged, character for character, from the version
that won the blind rounds.
"""

import os

LINE = (
    "At 11:40pm I texted 'landed, Gate B.' Dad typed 7 minutes, "
    "then sent 'ok.' The other 6:58 deleted the pickup offer; "
    "I took the $38 bus."
)


def emit():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    emit()
