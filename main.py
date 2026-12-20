# SPDX-License-Identifier: MIT
import os

LINE = (
    "Out of office until Monday: this auto-reply rejected my cover "
    "Derek's resignation 3 times, so HR lists him as permanent."
)


def main():
    # Sealed gate: UTF-8 text, 1-200 characters, not only white space.
    assert 1 <= len(LINE) <= 200 and LINE.strip()
    assert "\n" not in LINE and "\r" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
