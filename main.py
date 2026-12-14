"""A late excuse with a repeat offender: the neighbour's cat escaped
into the hallway twice, and returned the third time with a witness.
"""

import os

LINE = (
    "Sorry I'm late: my neighbour's cat escaped into my hallway, "
    "I returned it twice, and the third time it brought a witness."
)


def late_excuse() -> None:
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if target_dir:
        os.makedirs(target_dir, exist_ok=True)
        with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)  # the entry: one line, 121 characters, cat included


if __name__ == "__main__":
    late_excuse()
