from argparse import ArgumentParser
from collections import Counter
from math import prod
from pathlib import Path
import functools
import time


type Input = list[int]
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
        puzzle_input = [int(line) for line in f]
    return puzzle_input


@timed
def part1(puzzle_input: Input) -> Result:
    return prod(val for val, _ in Counter(puzzle_input).most_common(3))


@timed
def part2(puzzle_input: Input) -> Result:
    frequency = Counter(puzzle_input)
    return prod(sorted(frequency, key=frequency.get)[:3])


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
