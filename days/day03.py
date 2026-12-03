from pathlib import Path


def part1(lines: list[str]) -> int:
    count = 0
    for i in range(1, len(lines)):
        for y in range(len(lines) - i):
            for x in range(len(lines[y]) - i):
                if (
                    lines[y][x] == "#"
                    and lines[y][x + i] == "#"
                    and lines[y + i][x] == "#"
                    and lines[y + i][x + i] == "#"
                ):
                    count += 1
    return count


def part2(lines: list[str]) -> int:
    count = 0
    for i in range(1, len(lines)):
        for y in range(len(lines) - i):
            for x in range(len(lines[y]) - i):
                for j in range(i):
                    if (
                        lines[y][x + j] == "#"
                        and lines[y + j][x + i] == "#"
                        and lines[y + i - j][x] == "#"
                        and lines[y + i][x + i - j] == "#"
                    ):
                        count += 1
    return count


if __name__ == "__main__":
    path = Path(__file__).resolve().parent.parent
    lines = (path / "inputs" / "day03.txt").read_text().splitlines()
    print(part1(lines))
    print(part2(lines))
