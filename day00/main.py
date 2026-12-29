from pathlib import Path

type Input = list[int]
type Result = int


def prepare_input(filename: Path) -> Input:
    return [int(line) for line in filename.read_text().splitlines()]


def part1(puzzle_input: Input) -> Result:
    return 1


def part2(puzzle_input: Input) -> Result:
    return 2
