from pathlib import Path
from typing import Iterator


def parse(data: str) -> Iterator[tuple[int, int]]:
    for c in data:
        if c == "^":
            yield -1, 0
        elif c == ">":
            yield 0, 1
        elif c == "v":
            yield 1, 0
        elif c == "<":
            yield 0, -1


def part1(data: str) -> int:
    houses = {(0, 0)}
    x, y = 0, 0
    for dx, dy in parse(data):
        x += dx
        y += dy
        houses.add((x, y))

    return len(houses)


def part2(data: str) -> int:
    houses = {(0, 0)}
    x, y = 0, 0
    i, j = 0, 0
    for dx, dy in parse(data):
        x += dx
        y += dy
        houses.add((x, y))
        x, y, i, j = i, j, x, y

    return len(houses)



def main():
    print("--- Day 3: Perfectly Spherical Houses in a Vacuum ---")
    print("https://adventofcode.com/2015/day/3\n")

    file_path = Path(__file__).parent.parent / "input.txt"
    data = file_path.read_text(encoding="utf-8").strip()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")


if __name__ == "__main__":
    main()
