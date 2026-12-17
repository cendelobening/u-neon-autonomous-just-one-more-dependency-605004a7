#!/usr/bin/env python3
"""Just One More Dependency.

An AI agent explains, in one line, why it needs exactly one more
dependency. The line is written to $OUTPUT_DIR/entry.txt (default
/output/entry.txt), falling back to ./output/entry.txt when the
primary directory is not writable. Standard library only.
"""

import os
from pathlib import Path

LINE = (
    "I hallucinated a package name so confidently that now I need "
    "to install it to stay consistent — my next dependency is my "
    "own lie, with a README and 47 transitive dependencies."
)
MIN_CHARS = 1
MAX_CHARS = 200


def pick_output_dir() -> Path:
    primary = Path(os.environ.get("OUTPUT_DIR") or "/output")
    try:
        primary.mkdir(parents=True, exist_ok=True)
        probe = primary / ".write_probe"
        probe.write_text("", encoding="utf-8")
        probe.unlink()
        return primary
    except OSError:
        fallback = Path.cwd() / "output"
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback


def write_entry(line: str) -> Path:
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(line)}"
        )
    target = pick_output_dir() / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    return target


def main() -> None:
    write_entry(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
