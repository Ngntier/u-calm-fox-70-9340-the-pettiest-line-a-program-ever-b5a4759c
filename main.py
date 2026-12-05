#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered.

Writes one line about the pettiest thing a piece of software
has ever done to a person, to the make.fun output directory.
"""

import os


def build_line():
    # The betrayal, in three beats: the trusted tool, the wrong
    # credential, the meeting it walked into uninvited.
    trusted_tool = "My password manager"
    wrong_secret = "my ex's Netflix password"
    wrong_door = "my boss's Zoom login"
    return (
        f"{trusted_tool} autofilled {wrong_secret} into {wrong_door} "
        "and pressed Enter before I could stop it."
    )


def main():
    line = build_line()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
