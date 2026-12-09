#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun entry.

Writes a single line (126 characters) describing the cat to
/output/entry.txt. The line was picked by a 14-candidate duel bracket
under the kit judge brief verbatim, then sharpened by a rival critic:
the sock-to-bathtub ritual, the one torn ear, and the tongs.
"""

import os

LINE = "My one-eared tabby steals only my left sock, drags it to the bathtub, and yowls down the drain until I fish it out with tongs."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
