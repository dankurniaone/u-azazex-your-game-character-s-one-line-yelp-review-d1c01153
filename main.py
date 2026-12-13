import os

LINE = (
    "He quick-saved 41 times before one jump, missed anyway, "
    "then blamed my knees. Sir, you are the knees. \u2605\u2605\u2606\u2606\u2606"
)


def main() -> None:
    if not 1 <= len(LINE) <= 199 or "\n" in LINE or "  " in LINE:
        raise ValueError("entry must be one line within the 1-199 character gate")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
