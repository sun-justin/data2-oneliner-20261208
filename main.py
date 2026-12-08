# SPDX-License-Identifier: MIT
"""Write the one-liner entry for the data2 bounty to /output/entry.txt."""

import os

LINE = (
    "I renamed every variable to data2 because naming things is one of the "
    "two hard problems in computer science, so I solved it once and never "
    "thought about it again."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
