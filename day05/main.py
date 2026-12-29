from dataclasses import dataclass, field
from enum import Enum, auto
from pathlib import Path

type Input = list[Button]
type Result = int


class ButtonType(Enum):
    APPEND = auto()
    BACKSPACE = auto()
    DIVIDE = auto()
    MULTIPLY = auto()
    OCTAL = auto()
    REPLACE = auto()

    def __str__(self) -> str:
        return self.name


@dataclass(frozen=True)
class Button:
    type: ButtonType
    arguments: list[int] = field(default_factory=list)

    def __str__(self) -> str:
        if not self.arguments:
            return str(self.type)
        args = ", ".join(str(arg) for arg in self.arguments)
        return f"{self.type}({args})"


def prepare_input(filename: Path) -> Input:
    with open(filename, "r") as f:
        line = f.readline()

    puzzle_input = []
    for value in line.split(" "):
        value = value.strip("[]")

        if value in ["bksp", "oct"]:
            btn = Button(ButtonType.BACKSPACE if value == "bksp" else ButtonType.OCTAL)
            puzzle_input.append(btn)
        elif value[0] in ["/", "*"]:
            btn = Button(
                ButtonType.DIVIDE if value[0] == "/" else ButtonType.MULTIPLY,
                [int(value[1:])],
            )
            puzzle_input.append(btn)
        elif "->" in value:
            btn = Button(
                ButtonType.REPLACE, [int(number) for number in value.split("->")]
            )
            puzzle_input.append(btn)
        else:
            btn = Button(ButtonType.APPEND, [int(value)])
            puzzle_input.append(btn)

    return puzzle_input


def handle_button(btn: Button, value: int) -> int:
    if btn.type == ButtonType.DIVIDE:
        return value // btn.arguments[0]
    elif btn.type == ButtonType.MULTIPLY:
        return value * btn.arguments[0]
    elif btn.type == ButtonType.OCTAL:
        modified_value = oct(value)[2:]
        return int(modified_value)

    value_str = str(value)

    if btn.type == ButtonType.APPEND:
        modified_value = value_str + str(btn.arguments[0])
        return int(modified_value)
    elif btn.type == ButtonType.REPLACE:
        modified_value = value_str.replace(str(btn.arguments[0]), str(btn.arguments[1]))
        return int(modified_value)

    trimmed_value = value_str[:-1]
    if not trimmed_value:
        return 0
    return int(trimmed_value)


def part1(puzzle_input: Input) -> Result:
    numbers = {0}
    for _ in range(3):
        numbers |= {handle_button(btn, n) for n in numbers for btn in puzzle_input}
    return sum(numbers)


def part2(puzzle_input: Input) -> Result:
    reachable = set()
    frontier = {0}
    while frontier:
        frontier = {
            v
            for n in frontier
            for btn in puzzle_input
            if (v := handle_button(btn, n)) <= 9999
        } - reachable
        reachable |= frontier
    return sum(reachable)
