"""ClockedOutFirst: one funny line, in the alarm clock's own voice.

Writes the alarm clock's excuse for not waking its owner to
``/output/entry.txt`` (or ``$OUTPUT_DIR/entry.txt`` when set), as a
single English line well under the 200-character gate.
"""

import os

# The excuse: a snooze-button injury claim from the glowing digits,
# capped by the clock punching out before its owner ever punches in.
LINE = (
    "You set me for 7, then hit snooze until my digits filed for "
    "workers' comp — so I clocked out before you clocked in."
)


def main() -> None:
    """Write the one-line excuse to the output directory."""
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
