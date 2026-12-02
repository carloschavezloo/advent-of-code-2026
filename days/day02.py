from collections import Counter
from pathlib import Path

D = {
    "r": 1,
    "o": 2,
    "y": 3,
    "g": 4,
    "b": 5,
    "v": 6,
}


def part1(instructions: str) -> int:
    step_sum = 0
    p = "r"
    for c in instructions:
        # print(f"p: {p}, c: {c}, d: {distance(p, c)}")
        step_sum += distance(p, c)
        p = c
    return step_sum


def distance(a: str, b: str) -> int:
    """distant between waypoint colors"""
    if D[a] < D[b]:
        return D[b] - D[a]
    else:
        return 6 - (D[a] - D[b])


def part2(instructions: str) -> int:
    counts = Counter(instructions)
    print(counts)
    step_sum = 0
    p = "r"
    for c in "rvbgyo":
        if counts[c] > 0:
            step_sum += 6 * (counts[c] - 1)
            # print(f"p: {p}, c: {c}, d: {distance(p, c)}")
            step_sum += distance(p, c)
            p = c
    return step_sum


if __name__ == "__main__":
    path = Path(__file__).resolve().parent.parent
    instructions = (path / "inputs" / "day02.txt").read_text().strip("\r\n")
    print(part1(instructions))
    print(part2(instructions))
