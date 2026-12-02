from pathlib import Path


def solve(text: str) -> int:
    numbers = [int(line) for line in text.splitlines()]
    return sum(numbers)


if __name__ == "__main__":
    path = Path(__file__).resolve().parent.parent
    text = (path / "inputs" / "day01-test.txt").read_text()
    print(solve(text))
