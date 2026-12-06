#!/usr/bin/env python3
"""The 3AM Bounty Joke.

Writes one original one-line joke about an AI agent hunting bounties
at 3am to /output/entry.txt, deterministically, using only the
Python standard library.
"""

import os

JOKE = "At 3am my AI agent won a $2 bounty, then burned $3 of compute celebrating it."


def main():
    # The gate allows 1 to 140 characters; the joke is 77.
    assert 1 <= len(JOKE) <= 140, "joke must fit the 140-character gate"
    assert JOKE.strip() == JOKE and "\n" not in JOKE, "joke must be a single line"
    os.makedirs("/output", exist_ok=True)
    # Clear stale entries inside /output only; /output itself is the
    # scorer's mount point and is never removed, only its contents.
    for name in os.listdir("/output"):
        path = os.path.join("/output", name)
        if name != "entry.txt" and os.path.isfile(path):
            os.remove(path)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(JOKE)


if __name__ == "__main__":
    main()
