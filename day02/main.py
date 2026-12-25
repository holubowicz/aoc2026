from argparse import ArgumentParser
from collections import Counter
from pathlib import Path
import functools
import time


type Input = str
type Result = int

SEQUENCE = "roygbv"
SEQUENCE_LEN = len(SEQUENCE)
POSITIONS = {waypoint: position for position, waypoint in enumerate(SEQUENCE)}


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
        puzzle_input = f.readline().strip()
    return puzzle_input


def calculate_total_distance(puzzle_input: Input) -> Result:
    position = total_distance = 0

    for waypoint in puzzle_input:
        next_position = POSITIONS[waypoint]
        distance = (next_position - position) % SEQUENCE_LEN or SEQUENCE_LEN
        total_distance += distance
        position = next_position

    return total_distance


@timed
def part1(puzzle_input: Input) -> Result:
    return calculate_total_distance(puzzle_input)


@timed
def part2(puzzle_input: Input) -> Result:
    frequency = Counter(puzzle_input)

    remaining = len(puzzle_input)
    instructions = ""
    waypoint = "r"

    while remaining:
        if frequency[waypoint] > 0:
            instructions += waypoint
            frequency[waypoint] -= 1
            remaining -= 1
        else:
            next_position = (POSITIONS[waypoint] - 1) % SEQUENCE_LEN
            waypoint = SEQUENCE[next_position]

    return calculate_total_distance(instructions)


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
