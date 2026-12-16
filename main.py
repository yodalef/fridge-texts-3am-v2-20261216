"""Emit the fridge's small-hours text for this entry."""

import os
from pathlib import Path


# The appliance is not reporting on its contents tonight; it has been
# watching the person who keeps drifting into the kitchen instead.
NIGHT_TEXT = (
    "3:12 a.m. You tiptoed in, opened me with your phone torch on, "
    "ate standing up in my light, then whispered 'sorry'; "
    "to me or the diet, honestly, I can't tell."
)
MAX_CHARS = 160
# The apology is the punchline, so the scene before it stays plain and quick.


def send_message() -> None:
    if not 1 <= len(NIGHT_TEXT) <= MAX_CHARS:
        raise ValueError(f"entry is {len(NIGHT_TEXT)} characters, limit is {MAX_CHARS}")
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(NIGHT_TEXT, encoding="utf-8")
    print(len(NIGHT_TEXT))


if __name__ == "__main__":
    send_message()
