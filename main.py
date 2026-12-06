"""Moon restaurant review entry for make.fun.

When executed, this little program saves my one-sentence review
of dining on the Moon into /output/entry.txt.
"""

import os

TEXT = "Two stars: my Moon soup arrived cold and floating, the famous cheese tasted like a rock, there was literally no atmosphere, yet the Earth view alone was worth the astronomical bill."


def save_entry() -> None:
    # The harness expects the entry at /output/entry.txt.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    save_entry()
