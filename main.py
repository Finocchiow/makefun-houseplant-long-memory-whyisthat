"""The Houseplant's Long Memory.

RuangBatin's locked final, peer reviewed four times: the plant
remembers the exact day, the exact amount, and has been quietly
rationing it ever since. The polite closing line is the sting,
so the comma version stays exactly as written.
"""

import os

LINE = (
    "Tuesday, three weeks ago, half a cup. I have been rationing "
    "it ever since. Do not worry, I am used to it now."
)


def check(text):
    assert "\n" not in text
    assert 1 <= len(text) <= 200
    assert "half a cup" in text
    assert text.endswith("used to it now.")
    return text


def main():
    line = check(LINE)
    here = os.path.dirname(os.path.abspath(__file__))
    folder = "/output" if os.path.isdir("/output") else os.path.join(here, "output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
