"""Oversleeping excuse, kept inside the 120-character gate."""

import os

LINE = (
    "I overslept — my dream hit a loading screen, and I stayed asleep "
    "to see if the toast would finish rendering."
)
LIMIT = 120


def main() -> None:
    assert "\n" not in LINE and 0 < len(LINE) <= LIMIT
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
        os.chmod("/output/entry.txt", 0o644)
    except OSError:
        pass  # Local runs may have no writable /output; printing still works.
    print(LINE)


if __name__ == "__main__":
    main()
