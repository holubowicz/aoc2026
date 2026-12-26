from pathlib import Path

type Input = list[int]
type Result = int


def prepare_input(filename: Path) -> Input:
    with open(filename, "r") as f:
        puzzle_input = [int(line) for line in f]
    return puzzle_input


def part1(puzzle_input: Input) -> Result:
    return 1


def part2(puzzle_input: Input) -> Result:
    return 2
