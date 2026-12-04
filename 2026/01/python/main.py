import math
from collections import Counter
from pathlib import Path

MULTIPLY_COUNT = 3


def part1(data: str) -> int:
    cnt = Counter(data.splitlines())
    common = cnt.most_common(MULTIPLY_COUNT)
    return math.prod([int(digit) for digit, _ in common])


def part2(data: str) -> int:
    cnt = Counter(data.splitlines())
    common = cnt.most_common()[-MULTIPLY_COUNT:]
    return math.prod([int(digit) for digit, _ in common])


def main():
    print("--- Day 1: Dusty Shed ---")
    print("https://adventofcode.com/2026/day/1\n")

    file_path = Path(__file__).parent.parent / "input.txt"
    data = file_path.read_text(encoding="utf-8")
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")


if __name__ == "__main__":
    main()
