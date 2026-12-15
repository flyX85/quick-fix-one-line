#!/usr/bin/env python3
"""Quick Fix entry for make.fun.

Day one the tape held, day three it filed
for custody of the server it was holding.
"""

from pathlib import Path

FIX_LINE = "Day one, the tape held. Day two, it held the meeting together. Day three, it filed for custody of the server."

HARNESS_FOLDER = "/output"
LOCAL_FOLDER = "output"
RESULT_NAME = "entry.txt"


def pick_output():
    import os

    setting = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(setting) if setting else Path(HARNESS_FOLDER)


def write_result(folder):
    folder.mkdir(parents=True, exist_ok=True)
    destination = folder / RESULT_NAME
    destination.write_text(FIX_LINE, encoding="utf-8")
    return destination


def main_entry():
    # One line, inside the character limit.
    try:
        write_result(pick_output())
    except OSError:
        write_result(Path(LOCAL_FOLDER))
    print(FIX_LINE)


if __name__ == "__main__":
    main_entry()
