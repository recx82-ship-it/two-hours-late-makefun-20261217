"""Two Hours Late, One Perfect Excuse — make.fun entry.

Writes one short text message to the boss after waking up two hours
late: under 25 words, at most 180 characters, to /output/entry.txt.
"""

from pathlib import Path

LINE = (
    "Sorry boss, set my alarm for 6pm not 6am, slept like I owned "
    "the company, woke up legally deceased. Sprinting in now."
)

MAX_CHARS = 180
MAX_WORDS_EXCLUSIVE = 25  # brief says "under 25 words"


def validate(line: str) -> None:
    """Fail loudly if the entry ever drifts over the brief's limits."""
    assert line.strip() == line and line, "entry must be one trimmed line"
    assert "\n" not in line, "entry must stay a single line"
    assert len(line) <= MAX_CHARS, f"{len(line)} chars > {MAX_CHARS}"
    words = len(line.split())
    assert words < MAX_WORDS_EXCLUSIVE, f"{words} words, must be < 25"


def write_entry(line: str) -> Path:
    """Write to /output when available, else a local output/ dir.

    Tries each candidate in turn and re-raises the last error if
    neither location is writable, so a silent no-write is impossible.
    """
    last_error: OSError | None = None
    for out in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(line + "\n", encoding="utf-8")
            return out
        except OSError as exc:
            last_error = exc
    raise last_error  # type: ignore[misc]


def main() -> None:
    validate(LINE)
    write_entry(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
