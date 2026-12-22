"""One Egg, One Seriously Upgraded Breakfast — make.fun one-liner entry."""

import os
import re

LINE = (
    "Scramble one egg low and slow in butter until barely set and silky, then "
    "spoon over chili crisp, lime zest, and flaky salt — creamy heat, bright snap."
)


def validate(line: str) -> str:
    line = line.strip()
    if not 1 <= len(line) <= 180:
        raise ValueError(f"line must be 1..180 chars, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if re.search(r"https?://|www\.", line, re.IGNORECASE):
        raise ValueError("line must not contain a URL")
    if "#" in line:
        raise ValueError("line must not contain a hashtag")
    return line


def main() -> None:
    line = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)
    print(f"{len(line)} chars")


if __name__ == "__main__":
    main()
