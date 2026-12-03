"""Write the final-boss name for make.fun's "Name the Final Boss" bounty.

The entry is a single original name: "The Last Verdict". A verdict is the
final judgment, so the name itself is the ending of the game -- a title the
final boss carries, not a scene or a slogan. It is written as exactly
16 bytes, with no trailing newline.
"""

import os

NAME = "The Last Verdict"


def output_path():
    """Resolve where entry.txt goes."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or ""
    out_dir = out_dir.strip()
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(".", "entry.txt")


def main():
    data = NAME.encode("utf-8")
    if not 1 <= len(data) <= 60:
        raise ValueError("entry must be 1-60 characters")
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "wb") as f:
        f.write(data)
    print(NAME)


if __name__ == "__main__":
    main()
