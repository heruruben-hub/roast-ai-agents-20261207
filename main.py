"""Write the one-line roast entry for the make.fun competition.

The competition asks for a single sentence, at most 160 characters,
roasting overhyped AI agents. The line below aims at the hype itself:
an agent sold as autonomous labour that still leaves the work undone.
This script validates the length, writes the line to
/output/entry.txt, and prints it for a quick visual check.
"""

import os

ENTRY = (
    "An AI agent is a to-do list that learned to talk back, "
    "charge by the token, and call its unfinished homework a roadmap."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    assert ENTRY.endswith(".")
    assert ENTRY.count(".") == 1, "entry must be a single sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
