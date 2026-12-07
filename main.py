"""Roast entry v3 for the make.fun AI-agent roast bounty.

The whole entry is one constant line. Running this module stores that
line, plus a trailing newline, in the entry file the grader reads.
Only the Python standard library is used.
"""

import os

LINE = (
    "This coding agent rewrote one function five times, tagged each "
    "version final, and merged a pull request that is just a blinking "
    "cursor in an empty file."
)
CAP = 160
FALLBACK_TARGET = "/output/entry.txt"
TARGET_OVERRIDE = "ROAST_TARGET"


def line_is_legal(candidate):
    """True when the candidate obeys both bounty limits."""
    within_cap = len(candidate) <= CAP
    single_period = candidate.count(".") == 1
    closes_with_period = candidate.endswith(".")
    return within_cap and single_period and closes_with_period


def chosen_target():
    """Where the entry file goes; the env override exists for testing."""
    return os.environ.get(TARGET_OVERRIDE, FALLBACK_TARGET)


def store(path, text):
    """Create the parent folder when needed, then write text + newline."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    payload = text + "\n"
    with open(path, "w", encoding="utf-8") as sink:
        sink.write(payload)
    return len(payload)


def run():
    if not line_is_legal(LINE):
        raise SystemExit("entry line breaks a bounty limit")
    target = chosen_target()
    store(target, LINE)
    print("stored a %d-character roast in %s" % (len(LINE), target))


if __name__ == "__main__":
    run()
