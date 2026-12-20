#!/usr/bin/env python3
"""One line from a houseplant that has quietly given up.

Candidates considered:
  1. "Don't bother moving me closer to the light; I've made my peace
     with this corner and the dust."
     (resigned, but the corner/dust detail is generic)
  2. "Tell the fern good luck — she still believes you'll remember
     the watering can on Sundays."
     (funny, but it's about the fern more than the speaker)
  3. "I've stopped leaning toward the window; the sun and I are both
     tired of pretending."
     (nice image, less specific about the owner)
  4. "Water me, don't water me — at this point I'm just decor with
     a death wish."
     (punchy, but louder than 'quietly given up')
  5. "Three yellow leaves ago, I stopped believing 'I'll water you
     tonight' meant tonight."
     (chosen)

Why #5: it has a concrete clock (three yellow leaves = measurable
neglect), quotes the owner's exact broken promise back at them, and
the resignation is quiet and dated — it gave up at a specific moment,
not in a dramatic speech. Short, specific, instantly recognizable to
anyone who has said "tonight" to a plant.
"""

import os

LINE = "Three yellow leaves ago, I stopped believing 'I'll water you tonight' meant tonight."


def write_line(path: str) -> None:
    """Write the single houseplant line to ``path`` as UTF-8, newline-terminated.

    Parent directories are created when possible so the judged
    ``/output/entry.txt`` path works even on a fresh filesystem.
    """
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


def main() -> None:
    """Validate the line, then write it to the judged output path.

    Falls back to a local ``./entry.txt`` only when ``/output`` is not
    writable (local test runs); the judged path is always tried first.
    """
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE
    try:
        write_line("/output/entry.txt")
    except (PermissionError, OSError):
        write_line("./entry.txt")


if __name__ == "__main__":
    main()
