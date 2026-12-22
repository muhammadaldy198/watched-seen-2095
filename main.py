"""Write the two-hundred-ninety-seventh reserve one-sentence excuse to /output/entry.txt."""

import os

LINE = (
    "My eye in the sky read your text at cameras, told 60 screens, "
    "and now I'm watched seen."
)


def main():
    assert 1 <= len(LINE) <= 240 and LINE.strip()
    assert LINE.count(".") == 1 and LINE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
