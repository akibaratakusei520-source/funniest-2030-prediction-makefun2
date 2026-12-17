"""One funny, realistic prediction about the world in 2030."""

import os

LINE = (
    "By 2030 my fridge will order the milk, judge my midnight cheese, "
    "and still pretend it has no idea who ate the last slice of cake."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
