from pathlib import Path


def part1(lines: list[str]) -> int:
    s = 0
    for line in lines:
        s += get_min_pattern_len(line)
    return s


def part2(lines: list[str]) -> int:
    instruction = "".join(lines)
    s = get_min_pattern_len(instruction)
    return s


def get_min_pattern_len(line: str) -> int:
    for pattern_len in range(1, len(line)):
        pattern = line[:pattern_len]
        valid = True
        for i in range(len(line)):
            a = line[i]
            b = pattern[i % pattern_len]
            if a == "?":
                continue
            if b == "?":
                pattern = (
                    pattern[: i % pattern_len] + a + pattern[i % pattern_len + 1 :]
                )
                continue
            if a != b:
                valid = False
                break
        if valid:
            # print(f"{pattern_len = }, {pattern = }, {line = }")
            return pattern_len
    return len(line)


if __name__ == "__main__":
    path = Path(__file__).resolve().parent.parent
    lines = (path / "inputs" / "day04.txt").read_text().splitlines()
    print(part1(lines))
    print(part2(lines))
