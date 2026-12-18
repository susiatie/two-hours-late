"""Two hours late, one perfect excuse, written to /output/entry.txt.

The rooster returns Monday, allegedly.
"""

from pathlib import Path

TEXT_TO_BOSS = (
    "Morning, Ms. Hart — overslept two hours after my 6 a.m. alarm, "
    "backup alarm, and neighbor's rooster all filed for the same day off."
)


def send():
    path = Path("/output/entry.txt")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(TEXT_TO_BOSS.encode("utf-8"))


send()
