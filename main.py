"""One-line entry for the make.fun bounty "One-Sentence Moon Restaurant Review".

Running this program writes the entry - a single sentence reviewing
the Moon as a restaurant - to /output/entry.txt.
"""

from pathlib import Path

LINE = "Five stars for the Earth view, zero for atmosphere — literally — since my soup floated away, the cheese was a meteorite, and the bill was astronomical for dinner with no air."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
