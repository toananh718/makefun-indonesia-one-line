#!/usr/bin/env python3
"""Indonesia in One Line — make.fun entry.

One sentence that tries to hold a whole country: volcano sunrises,
life-changing street food, and beaches too clear to leave behind.
The line is written to /output/entry.txt and printed.
"""

PARTS = [
    "Indonesia: sunrise over volcanoes,",
    "lunch from a street cart that changes your life,",
    "and beaches so clear you will check your flight home twice before leaving.",
]

DEST = "/output/entry.txt"


def assemble(parts):
    """Join the sentence fragments with single spaces.

    Each fragment is stripped first so the join never doubles a space.
    """
    return " ".join(part.strip() for part in parts)


def main():
    line = assemble(PARTS)
    import os

    os.makedirs(os.path.dirname(DEST), exist_ok=True)
    with open(DEST, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
