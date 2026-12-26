from collections import Counter
from math import prod
from pathlib import Path

type Input = list[int]
type Result = int


def prepare_input(filename: Path) -> Input:
    with open(filename, "r") as f:
        puzzle_input = [int(line) for line in f]
    return puzzle_input


def part1(puzzle_input: Input) -> Result:
    return prod(val for val, _ in Counter(puzzle_input).most_common(3))


def part2(puzzle_input: Input) -> Result:
    frequency = Counter(puzzle_input)
    return prod(sorted(frequency, key=frequency.get)[:3])
