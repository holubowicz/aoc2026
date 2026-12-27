from pathlib import Path

type Input = list[str]
type Result = int

ANY_COLOR = "?"


def prepare_input(filename: Path) -> Input:
    with open(filename, "r") as f:
        puzzle_input = [line.strip() for line in f]
    return puzzle_input


def verify_barcode_sequence(barcode: str, sequence: str) -> bool:
    sequence_len = len(sequence)
    if not sequence_len:
        return False

    for i in range(len(barcode)):
        if barcode[i] != ANY_COLOR and barcode[i] != sequence[i % sequence_len]:
            return False

    return True


def find_sequence(barcode: str) -> str:
    colors = set(barcode.replace(ANY_COLOR, ""))
    if not colors:
        return ANY_COLOR

    candidates = [""]
    for ch in barcode:
        new_candidates = []

        for candidate in candidates:
            if ch != ANY_COLOR:
                new_candidate = candidate + ch
                if verify_barcode_sequence(barcode, new_candidate):
                    return new_candidate
                new_candidates.append(new_candidate)
                continue

            for color in colors:
                new_candidate = candidate + color
                if verify_barcode_sequence(barcode, new_candidate):
                    return new_candidate
                new_candidates.append(new_candidate)

        candidates = new_candidates

    raise RuntimeError("This should never have happened")


def part1(puzzle_input: Input) -> Result:
    return sum([len(find_sequence(barcode)) for barcode in puzzle_input])


def is_length_viable(barcode: str, length: int) -> bool:
    for mod in range(length):
        seen_color = None

        for i in range(mod, len(barcode), length):
            ch = barcode[i]

            if ch == ANY_COLOR:
                continue

            if seen_color is None:
                seen_color = ch
            elif seen_color != ch:
                return False

    return True


def find_sequence_len(barcode: str) -> int:
    for length in range(1, len(barcode) + 1):
        if is_length_viable(barcode, length):
            return length
    raise RuntimeError("This should never have happened")


def part2(puzzle_input: Input) -> Result:
    barcode = "".join(puzzle_input)
    return find_sequence_len(barcode)
