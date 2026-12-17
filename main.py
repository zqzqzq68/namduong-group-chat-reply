#!/usr/bin/env python3
"""Write the one reply that ends any group-chat argument.

The line works by escalation, not by taking a side. Nobody in a heated
thread wants to win so badly that they will sit through a formal meeting
about it, cameras on, at seven on a Saturday morning. The threat is
deadpan and bureaucratic, which is exactly why it lands: it reframes a
petty squabble as paperwork, and paperwork is where arguments go to die.

It also dodges the usual cliches. No courtroom adjournment, no snacks,
no screenshots, no mum being added to the chat, and no penalty dinner
for whoever types next. Just a calendar invite nobody asked for.
"""

from pathlib import Path

# 16 words, well inside the 25-word limit, and far under 280 characters.
REPLY = (
    "Next reply gets a calendar invite: 'Group Feelings Sync,' "
    "Saturday 7 a.m., cameras on, attendance mandatory."
)

MAX_WORDS = 25
MAX_CHARS = 280


def validate(text: str) -> None:
    """Fail fast if the reply ever drifts outside the competition gate."""
    if not text.strip():
        raise ValueError("reply must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"reply is {len(text)} characters, limit is {MAX_CHARS}")
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"reply is {len(words)} words, limit is {MAX_WORDS}")
    if "\n" in text:
        raise ValueError("reply must be a single message on one line")
    if "  " in text or text != text.strip():
        raise ValueError("reply must have clean single spacing")
    if not text.endswith("."):
        raise ValueError("reply must land as a finished sentence")


def main() -> None:
    validate(REPLY)
    output_dir = Path("/output")
    if not output_dir.is_dir():
        # Local runs outside the grader sandbox write beside the program.
        output_dir = Path(__file__).resolve().parent / "output"
        output_dir.mkdir(parents=True, exist_ok=True)
    # Write to a temp file first, then rename, so a reader never sees a
    # half-written entry if the program is interrupted mid-write.
    tmp_path = output_dir / "entry.txt.tmp"
    tmp_path.write_text(REPLY + "\n", encoding="utf-8")
    tmp_path.replace(output_dir / "entry.txt")
    print(REPLY)


if __name__ == "__main__":
    main()
