"""The Funniest Excuse for Missing a Meeting -- final round entry.

Brief: one short line, a single English sentence of at most 20 words,
the funniest excuse an employee could actually say to their boss after
completely forgetting an important meeting. A judge model compares
lines two at a time and weighs humor first, then originality, then how
naturally the words would come out of a real person's mouth.

What the earlier rounds taught: a mundane everyday situation you are
socially trapped by, told deadpan with a concrete detail and a
surprising consequence in the last clause, beats whimsical gags.
This final keeps that structure with a brand-new scenario: holding a
door, the politest trap there is -- once your hand is on it, letting
go mid-stream is ruder than staying.

Three original candidates drafted for this final:

1. CHOSEN: "Sorry, I held the door for one colleague and forty-seven
   strangers promoted me to unpaid doorman." (16 words)
   Specific number, instant escalation, deadpan job title as the
   final twist, and anyone who has held a busy door feels it.

2. REJECTED: "Sorry, the printer jammed on page two and would not let
   me leave until we talked it through." Office-tech jams are a
   well-worn excuse family, and "talked it through" lands softer
   than a promotion nobody asked for.

3. REJECTED: "Sorry, the elevator stopped between floors and made me
   promise we would face the third floor together." A stuck elevator
   is the most conventional lateness excuse there is, so the
   personification has to fight the cliche instead of surprising.
"""

import os
from pathlib import Path

LINE = (
    "Sorry, I held the door for one colleague and forty-seven "
    "strangers promoted me to unpaid doorman."
)


def check_line(line: str) -> None:
    """Guard the brief: one sentence, at most 20 words, nothing more."""
    words = line.split()
    assert 1 <= len(words) <= 20, f"line has {len(words)} words, limit is 20"
    assert line.endswith("."), "line must end as a single sentence"
    assert line.count(".") == 1, "line must be exactly one sentence"
    assert "\n" not in line, "line must be a single line"


def main() -> None:
    check_line(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
