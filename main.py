#!/usr/bin/env python3
"""Publish the entry text from entry.txt to /output/entry.txt unchanged."""

import os
import sys


def main():
    folder = os.path.dirname(os.path.abspath(__file__))
    input_path = os.path.join(folder, "entry.txt")
    with open(input_path, "rb") as reader:
        text = reader.read()
    if not text.strip():
        print("entry.txt holds no text; aborting", file=sys.stderr)
        sys.exit(1)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as writer:
        writer.write(text)


if __name__ == "__main__":
    main()
