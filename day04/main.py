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


def find_sequence_1(barcode: str) -> str:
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
    return sum([len(find_sequence_1(barcode)) for barcode in puzzle_input])


def is_color_viable(barcode: str, color: str, idx: int) -> bool:
    barcode_len = len(barcode)

    min_step = idx + 1
    max_step = len(barcode) // 2

    for step in range(min_step, max_step + 1):
        for i in range(idx + step, barcode_len, step):
            if barcode[i] == ANY_COLOR or barcode[i] == color:
                return True

    return False


def find_sequence_2(barcode: str) -> str:
    colors = set(barcode.replace(ANY_COLOR, ""))
    if not colors:
        return ANY_COLOR

    candidates = [""]
    for idx, ch in enumerate(barcode):
        new_candidates = []

        for candidate in candidates:
            if ch != ANY_COLOR:
                new_candidate = candidate + ch
                if verify_barcode_sequence(barcode, new_candidate):
                    return new_candidate
                new_candidates.append(new_candidate)
                continue

            for color in colors:
                if not is_color_viable(barcode, color, idx):
                    continue
                new_candidate = candidate + color
                if verify_barcode_sequence(barcode, new_candidate):
                    return new_candidate
                new_candidates.append(new_candidate)

        candidates = new_candidates
        print(idx, len(new_candidates))

    raise RuntimeError("This should never have happened")


def part2(puzzle_input: Input) -> Result:
    barcode = "".join(puzzle_input)
    sequence = find_sequence_2(barcode)
    print(sequence)
    return len(sequence)
