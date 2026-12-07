#!/usr/bin/env python3
"""The Worst Sentence in a Code Review - make.fun entry.

Writes one line to /output/entry.txt: the single worst sentence
someone could hear in a code review.

The line is a deadpan confession from the author of the code itself:
a variable called `data2` that someone wants renamed back to `data`,
while the other `data` is load-bearing and nobody - not even the person
who wrote it - knows why it holds everything up.
"""

import os

ENTRY = "Can you rename `data2` back to `data`? The other `data` is load-bearing and nobody knows why, least of all me, and I wrote it."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
