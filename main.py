"""Entry for the make.fun bounty: One Line: The Funniest Excuse for Being Late to Work.

One short line: a funny excuse for being late to work. The joke is a
rule of three in which everything the morning depends on has quit,
organised, or handed in its notice -- alarm clock, bus, and shoes.

Writes the text to /output/entry.txt (or ./output/entry.txt when
/output does not exist, for local reproduction). Standard library only.
"""
from pathlib import Path

TEXT = (
    "Sorry I'm late \u2014 my alarm clock resigned, my bus unionized, "
    "and my shoes demanded a two-week notice."
)


def main() -> None:
    assert "\n" not in TEXT, "one line only"
    assert len(TEXT) <= 140, "gate: entry.txt is at most 140 characters"
    out_dir = Path("/output") if Path("/output").is_dir() else Path("output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
