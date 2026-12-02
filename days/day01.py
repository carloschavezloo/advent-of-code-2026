import math
from collections import Counter
from pathlib import Path


def part1(numbers: list[int]) -> int:
    counts = Counter(numbers)
    return math.prod(n for n, _ in counts.most_common(3))


def part2(numbers: list[int]) -> int:
    counts = Counter(numbers)
    return math.prod(n for n, _ in counts.most_common()[:-4:-1])


if __name__ == "__main__":
    path = Path(__file__).resolve().parent.parent
    text = (path / "inputs" / "day01.txt").read_text()
    numbers = [int(line) for line in text.splitlines()]
    print(part1(numbers))
    print(part2(numbers))
