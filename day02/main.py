from collections import Counter
from pathlib import Path

type Input = str
type Result = int

SEQUENCE = "roygbv"
SEQUENCE_LEN = len(SEQUENCE)
POSITIONS = {waypoint: position for position, waypoint in enumerate(SEQUENCE)}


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


def part1(puzzle_input: Input) -> Result:
    return calculate_total_distance(puzzle_input)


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
