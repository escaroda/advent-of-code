import hashlib
from pathlib import Path


def leading_zero(s: str, n: int) -> bool:
    for i in range(n):
        if s[i] != "0":
            return False
    return True


def count_num(secret: str, n: int) -> int:
    count = 0
    while True:
        count += 1
        s = f"{secret}{count}"
        md5_hash = hashlib.md5(s.encode("utf-8")).hexdigest()
        if leading_zero(md5_hash, n):
            break

    return count


def part1(data: str) -> int:
    return count_num(data, 5)


def part2(data: str) -> int:
    return count_num(data, 6)


def main():
    print("--- Day 4: The Ideal Stocking Stuffer ---")
    print("https://adventofcode.com/2015/day/4\n")

    file_path = Path(__file__).parent.parent / "input.txt"
    data = file_path.read_text(encoding="utf-8").strip()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")


if __name__ == "__main__":
    main()
