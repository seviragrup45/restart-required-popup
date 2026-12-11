"""Entry for the make.fun bounty "Restart Required to Update: The Honest One-Line Popup".

Writes a single brutally honest, painfully funny "Restart Required to Install
Updates" popup — one line, under 200 characters — to /output/entry.txt.
Deterministic: every run writes the exact same line.
"""

import os

LINE = (
    "Restart now to install updates — your 41 unsaved tabs and the report "
    "due in an hour will not survive, and 'Remind me later' is only there "
    "to make you feel in control."
)

# The gate requires 1-200 characters, one line, not only whitespace.
assert 1 <= len(LINE) <= 198 and "\n" not in LINE and LINE.strip()
# Output is exactly LINE plus one trailing newline, every run.


def main() -> None:
    # /output is the sandbox output dir the harness reads entry.txt from.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
