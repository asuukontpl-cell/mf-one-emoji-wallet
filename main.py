"""make.fun entry: one emoji for your wallet today.

The program writes exactly one single emoji to <output dir>/entry.txt and
nothing else. The emoji is a fixed single character: deterministic by design,
no network, no randomness, no input read. The output directory is
$MAKEFUN_OUTPUT_DIR, falling back to /output (the grader's container).
"""

import os

TEXT = "🪦"


def validate_entry_text(text: str) -> str:
    """Require exactly one non-whitespace character; return the text."""
    if len(text) != 1 or not text.strip():
        raise SystemExit("entry text must be exactly one character")
    return text


def write_entry_file(text: str, output_dir: str) -> str:
    """Write one entry text to entry.txt inside output_dir; return the path."""
    validate_entry_text(text)
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return path


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry_file(TEXT, output_dir)


if __name__ == "__main__":
    main()
