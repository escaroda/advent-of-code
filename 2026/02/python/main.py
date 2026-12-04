from collections import Counter
from pathlib import Path

WAYPOINTS = "roygbv"


def part1(data: str) -> int:
    l = len(WAYPOINTS)
    i = 0
    for c in data.strip():
        i += 1
        while WAYPOINTS[i % l] != c:
            i += 1

    return i


def part2(data: str) -> int:
    l = len(WAYPOINTS)
    cnt = Counter(data.strip())
    d = 0
    i = 0
    prev = i
    while cnt:
        while WAYPOINTS[i % l] not in cnt:
            i -= 1
        wp = WAYPOINTS[i % l]
        first_travel = l if i == prev else (i - prev) % l
        d += first_travel + (cnt[wp] - 1) * l
        prev = i % l
        del cnt[wp]

    return d


def main():
    print("--- Day 2: Fulminating Farmland ---")
    print("https://adventofcode.com/2026/day/2\n")

    file_path = Path(__file__).parent.parent / "input.txt"
    data = file_path.read_text(encoding="utf-8")
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")


if __name__ == "__main__":
    main()
