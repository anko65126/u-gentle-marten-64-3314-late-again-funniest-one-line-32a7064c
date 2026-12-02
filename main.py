#!/usr/bin/env python3
"""Write one late-to-work excuse, one line, to /output/entry.txt.

The whole program is one fixed string written to one file, so repeated
runs agree byte for byte. The line is inside the contest's 1-159
character gate. It is a straight-faced excuse a person would actually
give a boss: concrete detail, no alarm, no traffic, no dog, and the
twist lands in the last clause, where the elevator, not the employee,
decides when the day starts.
"""

import os

# The elevator held three events before it would go downstairs.
# The line uses 155 of the 159 characters, most of the cap, none wasted.
ENTRY = (
    "The elevator held a fire drill, a birthday party, and a staff "
    "meeting before it would take me downstairs, so I arrived as soon "
    "as the doors agreed to open."
)

# Character gate published in the competition rules.
LOWEST, HIGHEST = 1, 159


def main() -> None:
    size = len(ENTRY)
    if not LOWEST <= size <= HIGHEST:
        raise ValueError(f"entry is {size} characters, outside 1-159")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8") as handle:
        if handle.read() != ENTRY:
            raise ValueError("round-trip check failed for entry.txt")


if __name__ == "__main__":
    main()
