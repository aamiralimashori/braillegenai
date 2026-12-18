"""An illustrative check of feedback decisions using invented transcriptions."""
from collections import Counter


def classify(target: str, actual: str, observed: str | None) -> str:
    """Compare literal symbol sequences, without trying to evaluate arithmetic.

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
    correct = actual == target
    accepted = observed == target
    if accepted:
        return "correct acceptance" if correct else "false acceptance"
    return "false rejection" if correct else "correct rejection"


EXAMPLES = [
    # Prompt, independent transcription of the blocks, simulated camera output
    ("CAT", "CAT", "CAT"),
    ("CAT", "CAT", "CAR"),
    ("CAT", "CAR", "CAT"),
    ("DOG", "DOT", "DOT"),
    ("DOG", "DOG", None),
    ("2+1", "2+1", "2+1"),
]


if __name__ == "__main__":
    counts = Counter()
    print("Illustrative examples only")
    for target, actual, observed in EXAMPLES:
        label = classify(target, actual, observed)
        counts[label] += 1
        print(f"{target:5} blocks={actual:5} camera={observed or '?':5} {label}")
    graded = len(EXAMPLES) - counts["rescan"]
    print(f"Graded {graded} of {len(EXAMPLES)} examples")
    print(f"Incorrect feedback decisions: {counts['false rejection'] + counts['false acceptance']}")
