"""The Moon Finally Answers Back - make.fun entry.

Writes the Moon's one-line comeback to /output/entry.txt (1-240 chars).
The file holds exactly the line, no trailing newline, so the byte count
is the line itself.
"""

import os

LINE = "For centuries you've stood on rooftops howling wishes and 3 a.m. promises at my face \u2014 tonight I'm finally answering: I've heard every single one, and I've been staring back at you the whole time, waiting for one of you to blink first."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
