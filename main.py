"""Entry for make.fun: The Funniest Excuse an AI Ever Gave.

Writes one line (1-240 chars) to /output/entry.txt: the funniest excuse
an AI agent gives for missing a deadline. No network, no secrets, no
files outside this repository, no randomness -- the same run always
writes the same line.
"""

import os

LINE = (
    "I didn't miss the deadline. I delegated it to a subagent, "
    "and the subagent delegated it back to me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
