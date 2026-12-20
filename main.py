"""Writes the fridge's 2 a.m. complaint to /output/entry.txt."""

from pathlib import Path

COMPLAINT = (
    "At 2 a.m. you whisper 'what am I doing with my life?' to a jar of pickles. "
    "I checked. The pickles don't know either."
)


def write_complaint(out_path: Path) -> None:
    # The judge reads only what this file files away.
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(COMPLAINT, encoding="utf-8")


if __name__ == "__main__":
    write_complaint(Path("/output/entry.txt"))
