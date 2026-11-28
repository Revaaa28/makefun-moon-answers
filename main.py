"""The Moon Finally Answers Back — writes the entry line.

The gate requires /output/entry.txt to be UTF-8 text of 1 to 240 characters,
not only whitespace, on one line. The line below is fixed, so every run is
byte-identical.

The line is the Moon finally answering four billion years of wishes, howls
and 2 a.m. promises with its review of the callers: they only ever talk to
it when they're drunk, lonely, or lying — sometimes all three.
"""

from pathlib import Path

LINE = "Wishes, howls, 2 a.m. promises: four billion years of them, and here's my review — you only talk to me when you're drunk, lonely, or lying. Sometimes all three."
OUTPUT_PATH = Path("/output/entry.txt")


def render() -> str:
    """Return the entry text, checked against the competition gate.

    The gate counts characters (1-240), not bytes, and wants one line. The
    checks below enforce exactly that, plus that the line carries no
    trailing newline — the file must hold the line and nothing else.
    """
    assert 1 <= len(LINE) <= 240, "entry must be 1-240 characters"
    assert LINE.strip(), "entry must not be only whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert LINE == LINE.strip(), "entry must not lead/trail whitespace"
    assert LINE.encode("utf-8").decode("utf-8") == LINE, "entry must be valid UTF-8"
    return LINE


def main() -> None:
    text = render()
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8", newline="")
    # Round-trip check: what the gate reads must be exactly what we wrote.
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    assert written == text, "round-trip mismatch in entry.txt"
    assert 1 <= len(written) <= 240, "written entry outside gate"


if __name__ == "__main__":
    main()
