#!/usr/bin/env python3
"""One-line cat honest review for the make.fun "One Line Only" bounty.

Prints exactly one line: the honest review the cat would give its human.
Standard library only; deterministic, no randomness, no network, no time.
"""

LINE = (
    "My human's food is only a half-eaten deal; I sleep on your laptop, "
    "love the closed bathroom door, and zoom three am."
)


def main() -> None:
    print(LINE)


if __name__ == "__main__":
    main()
