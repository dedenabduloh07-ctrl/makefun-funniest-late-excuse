"""Entry for the make.fun bounty: One Line: The Funniest Excuse for Being Late to Work.

Writes the judged text to /output/entry.txt (or ./output/entry.txt
when /output does not exist, for local reproduction).
"""
from pathlib import Path

TEXT = "Sorry I'm late — my alarm clock resigned, my bus unionized, and my shoes demanded a two-week notice."


def main() -> None:
    out_dir = Path("/output") if Path("/output").is_dir() else Path("output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
