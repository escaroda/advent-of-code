import re
from pathlib import Path
from typing import Iterator


TURN_ON = "turn on"
TURN_OFF = "turn off"
TOGGLE = "toggle"
GRID_SIZE = 1000


def parse(data: str) -> Iterator[tuple[str, int, int, int, int]]:
    for line in data.splitlines():
        x1, y1, x2, y2 = [int(x) for x in re.findall(r"\d+", line.strip())]
        op = TOGGLE
        if line.startswith(TURN_ON):
            op = TURN_ON
        elif line.startswith(TURN_OFF):
            op = TURN_OFF
        yield op, x1, y1, x2, y2


def part1(data: str) -> int:
    grid = [[0] * GRID_SIZE for _ in range(GRID_SIZE)]
    ops = {
        TURN_ON: lambda x: 1,
        TURN_OFF: lambda x: 0,
        TOGGLE: lambda x: 1 - x,
    }

    for op, x1, y1, x2, y2 in parse(data):
        update = ops[op]
        for i in range(x1, x2 + 1):
            for j in range(y1, y2 + 1):
                grid[i][j] = update(grid[i][j])

    return sum(map(sum, grid))


def part2(data: str) -> int:
    grid = [[0] * GRID_SIZE for _ in range(GRID_SIZE)]
    ops = {
        TURN_ON: lambda x: x + 1,
        TURN_OFF: lambda x: max(x - 1, 0),
        TOGGLE: lambda x: x + 2,
    }

    for op, x1, y1, x2, y2 in parse(data):
        update = ops[op]
        for i in range(x1, x2 + 1):
            for j in range(y1, y2 + 1):
                grid[i][j] = update(grid[i][j])

    return sum(map(sum, grid))


def main():
    print("--- Day 6: Probably a Fire Hazard ---")
    print("https://adventofcode.com/2015/day/6\n")

    file_path = Path(__file__).parent.parent / "input.txt"
    data = file_path.read_text(encoding="utf-8").strip()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")


if __name__ == "__main__":
    main()
