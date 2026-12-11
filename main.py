#!/usr/bin/env python3
"""Write the dying laptop's last line to /output/entry.txt.

One line, 1-120 characters, English. The joke: a coroner-style
cause of death that blames the owner's blanket-blocked vents,
with the battery taking the blame it never deserved.
"""

from pathlib import Path

LINE = "Death by blanket: you blocked my vents, then blamed the battery."


def validate(line: str) -> str:
    if not 1 <= len(line) <= 120:
        raise ValueError(f"line must be 1-120 chars, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    return line


def main() -> None:
    line = validate(LINE)
    written = []
    # Harness path first; local copy second so a plain local run
    # leaves the same entry.txt that gets committed and checked.
    for out in (Path("/output/entry.txt"), Path("entry.txt")):
        try:
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(line + "\n", encoding="utf-8")
            written.append(str(out))
        except OSError:
            continue
    if not written:
        raise SystemExit("could not write entry.txt anywhere")
    print(f"{len(line)} chars -> {', '.join(written)}")


if __name__ == "__main__":
    main()
