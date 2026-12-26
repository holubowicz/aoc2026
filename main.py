import functools
import importlib.util
import time
from argparse import ArgumentParser
from pathlib import Path
from types import ModuleType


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


def resolve_day_dir(day: str | None) -> Path:
    root = Path(__file__).resolve().parent
    if day is None:
        cwd = Path.cwd().resolve()
        if cwd.parent == root and cwd.name.startswith("day"):
            return cwd
        raise SystemExit(
            "Please specify a day (e.g. `python main.py 1` or `python main.py day01`)."
        )

    cleaned = day.strip().rstrip("/")
    day_name = f"day{int(cleaned):02d}" if cleaned.isdigit() else cleaned
    return root / day_name


def load_solution(solution_path: Path) -> ModuleType:
    spec = importlib.util.spec_from_file_location(
        f"{solution_path.parent.name}.main", solution_path
    )
    if spec is None or spec.loader is None:
        raise SystemExit(f"Could not load solution: {solution_path}")

    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main() -> None:
    parser = ArgumentParser(
        prog="puzzle",
        description="Run a puzzle solution.",
    )
    parser.add_argument(
        "day",
        nargs="?",
        help="day to run (e.g. 1, 01, or day01; optional when run from a day directory)",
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

    day_dir = resolve_day_dir(args.day)
    solution_path = day_dir / "main.py"
    if not solution_path.is_file():
        raise SystemExit(f"Solution file not found: {solution_path}")

    input_path = day_dir / ("example.txt" if args.test else "input.txt")
    if not input_path.is_file():
        raise SystemExit(f"Input file not found: {input_path}")

    solution = load_solution(solution_path)

    puzzle_input = timed(solution.prepare_input)(input_path)
    print()

    parts_to_run = (1, 2) if args.part == 0 else (args.part,)
    runners = {
        1: timed(solution.part1),
        2: timed(solution.part2),
    }

    for part in parts_to_run:
        result = runners[part](puzzle_input)
        print(f"Result for part {part}: {result}\n")


if __name__ == "__main__":
    main()
