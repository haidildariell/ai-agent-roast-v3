"""AI Agent Roast v3 — one-line roast entry for make.fun.

Writes the chosen roast line to the entry file.
Standard library only. No network, no dynamic code.
"""

import os

ROAST = (
    "This coding agent rewrote one function five times, tagged each "
    "version final, and merged a pull request that is just a blinking "
    "cursor in an empty file."
)

MAX_CHARS = 160
DEFAULT_OUTPUT = "/output/entry.txt"
OUTPUT_ENV_VAR = "ROAST_OUTPUT"


def get_roast():
    """Return the exact entry text."""
    return ROAST


def check_length(text):
    """Enforce the max-characters limit."""
    if len(text) > MAX_CHARS:
        raise ValueError(
            "roast is %d chars, over the %d-char limit" % (len(text), MAX_CHARS)
        )


def check_single_sentence(text):
    """Enforce exactly one sentence: a single period, at the end."""
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("roast must be exactly one sentence ending with a period")


def validate(text):
    """Check the entry fits the bounty limits."""
    check_length(text)
    check_single_sentence(text)
    return True


def output_path():
    """Resolve the output path, overridable via env var for local tests."""
    return os.environ.get(OUTPUT_ENV_VAR, DEFAULT_OUTPUT)


def emit(path, text):
    """Write the validated roast plus a trailing newline; return char count."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    return len(text)


def main():
    text = get_roast()
    validate(text)
    count = emit(output_path(), text)
    print("wrote %d chars to %s" % (count, output_path()))


if __name__ == "__main__":
    main()
