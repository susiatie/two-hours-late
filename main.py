"""Two hours late, one perfect excuse, for /output/entry.txt.

The rooster returns Monday, allegedly.
Ms. Hart has been offered a formal apology and coffee.
"""

from pathlib import Path

EXCUSE = (
    "Ms. Hart, my 6 a.m. alarm and its backup both trusted the "
    "neighbor's rooster, who chose today to retire."
)


def main():
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
