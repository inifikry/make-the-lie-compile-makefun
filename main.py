"""Just One More Dependency - make.fun one-liner entry.

Writes the entry line to /output/entry.txt.
"""

import os

LINE = (
    "I already hallucinated its API all through the code; "
    "installing it is the cheapest way to make the lie compile."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 200 characters, not only white space.
    assert 1 <= len(LINE) <= 200 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
