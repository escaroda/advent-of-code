import hashlib
from pathlib import Path

VOWELS_TARGET = 3
VOWELS = set("aeiou")
NOT_GOOD = set(["ab", "cd", "pq", "xy"])


def nice1(s: str) -> bool:
    vowels_count = 0
    twice = False
    prev = ""
    for c in s:
        if c in VOWELS:
            vowels_count += 1
        if c == prev:
            twice = True
        prev = c

    for i in range(len(s) - 1):
        if s[i : i + 2] in NOT_GOOD:
            return False

    return twice and vowels_count >= VOWELS_TARGET


def part1(data: str) -> int:
    count = 0
    for s in data.splitlines():
        if nice1(s):
            count += 1
    return count


def has_pair(s):
    for i in range(0, len(s) - 2):
        pair = s[i : i + 2]
        if pair in s[:i] or pair in s[i + 2 :]:
            return True
    return False


def repeats_between(s):
    for i in range(2, len(s)):
        if s[i] == s[i - 2]:
            return True
    return False


def nice2(s: str) -> bool:
    return has_pair(s) and repeats_between(s)


def part2(data: str) -> int:
    count = 0
    for s in data.splitlines():
        if nice2(s):
            count += 1
    return count


def main():
    print("--- Day 5: Doesn't He Have Intern-Elves For This? ---")
    print("https://adventofcode.com/2015/day/5\n")

    file_path = Path(__file__).parent.parent / "input.txt"
    data = file_path.read_text(encoding="utf-8").strip()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")


if __name__ == "__main__":
    main()
