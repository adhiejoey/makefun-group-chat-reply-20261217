#!/usr/bin/env python3
"""Loser Buys Bakso — one reply that ends any group-chat debate."""
import os

TITLE = "Loser Buys Bakso"
ENTRY = (
    "Enough. Whoever loses this argument buys everyone bakso tonight, "
    "extra tetelan, no excuses. Suddenly everyone agrees nobody was mad."
)


def output_dir():
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output"):
        return "/output"
    return "output"


def main():
    assert 15 <= len(ENTRY.split()) <= 25, "reply should be about 19 words"
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    # Echo to stdout so graders and humans see the same reply.
    print(ENTRY)


if __name__ == "__main__":
    main()
