"""Moon restaurant review entry for make.fun.

When executed, this little program saves my one-sentence review
of dining on the Moon into /output/entry.txt.
"""

import os

TEXT = "One star for dinner — my soup floated away, the famous cheese was an actual rock, and there is literally no atmosphere — but five stars for the Earthrise view: book the window seat, skip the food, and expect an astronomical bill."


def save_entry() -> None:
    # The harness expects the entry at /output/entry.txt.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    save_entry()
