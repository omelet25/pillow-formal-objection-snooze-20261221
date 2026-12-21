"""Write one snooze excuse to /output/entry.txt.

The entry is a single English sentence of at most 200 characters: a
sleepy plea to the alarm for five more minutes, framed as a pillow's
formal objection to its owner standing up.
"""

import os

LINE = (
    "Five more minutes, alarm: my pillow has filed a formal objection "
    "to me standing up, and I must stay horizontal as its only witness."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
