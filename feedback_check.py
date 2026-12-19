"""Compare two feedback rules on invented block arrangements and readings."""

import argparse
import csv
from collections import Counter
from pathlib import Path

CASES = Path(__file__).with_name("cases.csv")


def choose(first: str | None, second: str | None) -> str | None:
    """Require agreement between two readable views of the same blocks."""
    return first if first and first == second else None


def classify(target: str, actual: str, observed: str | None) -> str:
    """Audit a decision after grading. Compare literal symbols, not arithmetic.

    >>> classify("CAT", "CAT", "CAR")
    'false rejection'
    >>> classify("CAT", "CAR", "CAT")
    'false acceptance'
    >>> classify("CAT", "CAT", None)
    'rescan'
    >>> classify("CAT", "CAP", "CAR")
    'correct rejection'
    >>> classify("CAT", "CAT", "CAT")
    'correct acceptance'
    """
    if not target or not actual:
        raise ValueError("Provide the target and an independent block transcription")
    if not observed:
        return "rescan"
    accepted = observed == target
    correct = actual == target
    if accepted:
        return "correct acceptance" if correct else "false acceptance"
    return "false rejection" if correct else "correct rejection"


def read_cases(path=CASES):
    with Path(path).open(newline="", encoding="utf-8-sig") as source:
        rows = csv.reader(source)
        if next(rows, None) != ["target", "blocks", "first", "second"]:
            raise ValueError("Expected target,blocks,first,second")
        for row in rows:
            values = [s.strip().upper() for s in row]
            if len(values) != 4 or not values[0] or not values[1]:
                raise ValueError(f"Line {rows.line_num} needs four fields and both reference labels")
            yield values


def audit(cases):
    one, two = Counter(), Counter()
    for target, blocks, first, second in cases:
        one[classify(target, blocks, first)] += 1
        two[classify(target, blocks, choose(first, second))] += 1
    return one, two


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", nargs="?", type=Path, default=CASES)
    args = parser.parse_args()
    try:
        cases = list(read_cases(args.csv))
    except (ValueError, OSError, csv.Error) as exc:
        parser.error(str(exc))
    if not cases:
        parser.error("At least one case is required")
    print("Simulated examples only. A dash means an unreadable frame.")
    print("Target  Blocks  First   Second  One reading         Two matching readings")
    for target, blocks, first, second in cases:
        a = classify(target, blocks, first)
        b = classify(target, blocks, choose(first, second))
        print(f"{target:8}{blocks:8}{first or '-':8}{second or '-':8}{a:20}{b}")
    for name, counts in zip(("One reading", "Two matching"), audit(cases)):
        graded = len(cases) - counts["rescan"]
        errors = counts["false rejection"] + counts["false acceptance"]
        print(f"{name:13} {graded}/{len(cases)} graded, {errors} incorrect, {counts['rescan']} rescans")


if __name__ == "__main__":
    main()
