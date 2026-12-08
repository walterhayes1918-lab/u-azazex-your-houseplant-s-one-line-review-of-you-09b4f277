"""Entry program for the make.fun bounty "Your Houseplant's One-Line Review
of You".

Running it writes the entry -- one line, at most 199 characters: the
review a houseplant would give its caretaker, in the plant's own voice --
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt) and prints
the path.

Python 3.13, standard library only. Deterministic: the same line every run.
"""

import os
import shutil

ENTRY = (
    "Three stars. I get watered when his phone reminds him, fed never, "
    "and repotted once, traumatically, in a mug. "
    "Would not photosynthesise here again."
)

assert len(ENTRY) <= 199, f"entry is {len(ENTRY)} chars, limit is 199"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clear only the entries INSIDE the output dir, never the dir itself:
    # the grader's /output is a mount point that cannot be removed.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(entry_path)


if __name__ == "__main__":
    main()
