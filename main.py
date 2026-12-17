"""Two Hours Late, One Perfect Excuse — make.fun entry.

Writes one short text message to the boss after waking up two hours
late: under 25 words, at most 180 characters, to /output/entry.txt.
"""

from pathlib import Path

LINE = (
    "Sorry boss, set my alarm for 6pm not 6am, slept like I owned "
    "the company, woke up legally deceased. Sprinting in now."
)


def main() -> None:
    assert len(LINE) <= 180, len(LINE)
    assert len(LINE.split()) < 25, len(LINE.split())
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
