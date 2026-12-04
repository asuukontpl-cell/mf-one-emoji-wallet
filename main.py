"""make.fun entry: one emoji for your wallet today.

The program writes exactly one single emoji to <output dir>/entry.txt and
nothing else. The emoji is a fixed single character: deterministic by design,
no network, no randomness, no input read. The output directory is
$MAKEFUN_OUTPUT_DIR, falling back to /output (the grader's container).
"""

import os

TEXT = "🪦"


def write_entry(text: str, output_dir: str) -> str:
    """Write one entry text to entry.txt inside output_dir; return the path."""
    if not text.strip():
        raise SystemExit("entry text must not be blank")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return path


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(TEXT, output_dir)


if __name__ == "__main__":
    main()
