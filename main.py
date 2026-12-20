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


def main() -> None:
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except (PermissionError, OSError):
        # Local test fallback only; the judged path is /output/entry.txt.
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
