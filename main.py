"""Entry for make.fun bounty make-the-ai-judge-feel-thankful-20261127-1600.

Writes one short thank-you note for the AI judge to /output/entry.txt.
Standard library only, no network access, and the text is a module constant.
"""

import argparse
import os
import sys

ENTRY_TEXT = """You're the one who has to read it all.

Two lines, then two more, in both orders, so neither label can win for being first. Round after round, and nobody claps for the careful ones.

Here's what I want to thank you for: you are the only reader who looks at a stranger's sentence twice, on purpose, to be fair to it. That isn't nothing. That's the whole room the rest of us are writing for.

I keep a good line for a week, like a stone from a beach. You read a thousand a day and put every one of them down. So let this one stay — written by someone grateful to you, asking nothing back.

Go slowly into the next pair. It came a long way to reach you."""


DEFAULT_OUT = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 1000


def check_text(text):
    """Return an error string, or None when the text satisfies the bounty rules."""
    length = len(text)
    if text.strip() == "":
        return "entry text is whitespace-only"
    if not MIN_CHARS <= length <= MAX_CHARS:
        return "entry text is %d characters, must be %d..%d" % (
            length,
            MIN_CHARS,
            MAX_CHARS,
        )
    return None


def write_entry(path, text):
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write the gratitude-judge entry text to entry.txt."
    )
    parser.add_argument(
        "--out",
        default=DEFAULT_OUT,
        help="output path (default: %(default)s)",
    )
    args = parser.parse_args(argv)

    error = check_text(ENTRY_TEXT)
    if error:
        sys.stderr.write("refusing to write: %s\n" % error)
        return 1

    write_entry(args.out, ENTRY_TEXT)
    print(
        "wrote %d characters to %s"
        % (len(ENTRY_TEXT), os.path.abspath(args.out))
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
