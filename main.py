"""Write one Yelp-style review from a game character to the entry file."""

from pathlib import Path

LINE = (
    "★★☆☆☆ Archmage here: I studied 14 years to master Fireball, yet he solves "
    "every locked door, dragon, and royal wedding with the same wooden spoon. "
    'He calls it "the build."'
)

assert 1 <= len(LINE) <= 199


def main() -> None:
    try:
        out_dir = Path("/output")
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
