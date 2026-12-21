"""Write one snooze excuse to the grader's output file.

The competition harness runs this program with no network and reads
the text it leaves in the output directory. The line is fixed, so
every run produces exactly the same bytes.
"""

import os
from pathlib import Path

# One sentence, addressed to the alarm, asking for five more
# minutes. The pillow's objection is the whole excuse: a sleepy
# legal bargain instead of a plain plea for more sleep.
LINE = (
    "Five more minutes, alarm: my pillow filed a formal "
    "objection, and I'm legally obliged to hear it out."
)


def main() -> None:
    # The gate accepts 1 to 200 characters of UTF-8 text. Keep the
    # written file, trailing newline included, inside that range.
    text = LINE + "\n"
    if not 1 <= len(text) <= 200:
        raise ValueError("entry text is outside the 1-200 character gate")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target = output_dir / "entry.txt"
    # Write only inside the output directory the harness provides;
    # never create, delete, or recreate that directory itself.
    target.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
