from pathlib import Path

type Input = dict[int, list[int]]
type Result = int


def prepare_input(filename: Path) -> Input:
    with open(filename, "r") as f:
        puzzle_input = {
            y: [x for x, point in enumerate(row.strip()) if point == "#"]
            for y, row in enumerate(f)
        }

    return puzzle_input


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
