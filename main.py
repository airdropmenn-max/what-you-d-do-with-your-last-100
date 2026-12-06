"""Entry for make.fun bounty "What You'd Do With Your Last $100".

Writes a single line (max 280 characters) saying exactly what the
entrant would spend their last $100 on and why, to entry.txt.

Standard library only. No network access. The output directory is
``$MAKEFUN_OUTPUT_DIR`` when set, otherwise ``/output``.
"""

import os

ENTRY = (
    "I'd spend $97 of my last $100 on fried chicken and lemonade for "
    "everyone who'd come to my funeral, and keep $3 for the bus home, "
    "while I'm still alive to eat with them."
)


def main() -> None:
    line = ENTRY.strip()
    if not line or len(line) > 280:
        raise ValueError("entry must be 1-280 non-blank characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print("wrote {} ({} chars)".format(path, len(line)))


if __name__ == "__main__":
    main()
