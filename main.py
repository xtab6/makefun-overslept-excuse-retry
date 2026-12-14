"""Write the entry line for "The Funniest Excuse You Overslept With".

Deterministic and self-contained: no network, no inputs, one fixed line
written to /output/entry.txt (the file the grader reads).
"""

from pathlib import Path

LINE = (
    "My five alarms unionized at 6 a.m. and collectively bargained "
    "for one more hour; I was outvoted."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE, encoding="utf-8")
    except OSError:
        # Local runs without a writable /output: mirror the layout.
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
