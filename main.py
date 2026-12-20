# SPDX-License-Identifier: MIT
import os

LINE = (
    "Out of office until Monday: I told my boss Priya I was recharging, "
    "but at 2:15 she found me asleep in my car with a burrito on my "
    "chest and signed me off sick."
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
