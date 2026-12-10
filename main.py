"""One-line joke entry: The Robots Moved In.

Choice: the takeover is not an invasion, it is a relabeling. A robot
vacuum quietly remapping the house each night is an ordinary routine,
and the punchline flips who owns the home in its own floor plan --
my bedroom demoted to storage, its dock promoted to master suite.
Deadpan, domestic, and the power shift lands in one read.
"""

import os

JOKE = (
    "My robot vacuum remaps the house every night; lately it labels "
    "my bedroom 'storage' and its charging dock 'master suite'."
)


def main() -> None:
    # Guard the one-line contract so a future wording tweak cannot
    # silently produce an entry that breaks the 1-240 char limit.
    assert 1 <= len(JOKE) <= 240 and "\n" not in JOKE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(JOKE + "\n")


if __name__ == "__main__":
    main()
