from argparse import ArgumentParser
from pathlib import Path
import functools
import time


type Input = dict[int, list[int]]
type Result = int


def timed(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            elapsed = time.perf_counter() - start
            print(f"{func.__name__} took {elapsed:.6f}s")

    return wrapper


@timed
def prepare_input(filename: Path) -> Input:
    with open(filename, "r") as f:
        puzzle_input = {
            y: [x for x, point in enumerate(row.strip()) if point == "#"]
            for y, row in enumerate(f)
        }

    return puzzle_input


@timed
def part1(puzzle_input: Input) -> Result:
    squares = 0

    for y, row in list(puzzle_input.items())[:-1]:
        for idx, x in enumerate(row):
            for next_x in row[idx + 1 :]:
                next_y = y + next_x - x

                if next_y not in puzzle_input:
                    break

                next_row = puzzle_input[next_y]
                squares += x in next_row and next_x in next_row

    return squares


@timed
def part2(puzzle_input: Input) -> Result:
    rows = list(puzzle_input.items())
    found_squares = set()

    for i, (y1, row1) in enumerate(rows[:-1]):
        for x1 in row1:
            for y2, row2 in rows[i:]:
                for x2 in row2:
                    if y2 == y1 and x2 <= x1:
                        continue

                    dx = x2 - x1
                    dy = y2 - y1

                    x3, y3 = x1 - dy, y1 + dx
                    x4, y4 = x2 - dy, y2 + dx

                    if (
                        y3 in puzzle_input
                        and x3 in puzzle_input[y3]
                        and y4 in puzzle_input
                        and x4 in puzzle_input[y4]
                    ):
                        square = tuple(sorted(((x1, y1), (x2, y2), (x3, y3), (x4, y4))))
                        found_squares.add(square)

    return len(found_squares)


def main() -> None:
    parser = ArgumentParser(
        prog="puzzle",
        description="Run a puzzle solution.",
    )
    parser.add_argument(
        "-p",
        "--part",
        type=int,
        choices=[0, 1, 2],
        default=0,
        help="puzzle part to run: 1, 2, or 0 for both (default: %(default)s)",
    )
    parser.add_argument(
        "-t",
        "--test",
        action="store_true",
        help="run against example.txt instead of the full input file",
    )

    args = parser.parse_args()

    input_path = Path("example.txt" if args.test else "input.txt")
    if not input_path.is_file():
        raise SystemExit(f"Input file not found: {input_path}")

    puzzle_input = prepare_input(input_path)
    print()

    parts_to_run = (1, 2) if args.part == 0 else (args.part,)
    runners = {
        1: part1,
        2: part2,
    }

    for part in parts_to_run:
        result = runners[part](puzzle_input)
        print(f"Result for part {part}: {result}\n")


if __name__ == "__main__":
    main()
