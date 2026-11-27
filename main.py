"""Entry program for 'Funniest Autocorrect Fail'.

One line, under 200 characters, that reads as a genuine autocorrect slip
in a dinner announcement. The message starts warmly and normally - dinner
is ready, roast chicken, a favourite - and then the side dish turns out
to be the sender's own tears, which is the wrong word in exactly the way
autocorrect fails: one plausible word swapped for another that changes the
whole mood of the sentence. The correction that follows is itself part of
the joke, because the recipient answers the slip as if it were the truth:
the mother-in-law reads "tears" as a confession and approves of it, which
leaves the sender unable to take the word back without disappointing her.

The fail works on first read because the wrong word is specific and
surprising rather than a generic typo, and the line needs no explanation
to be understood: anyone who has texted from a phone has watched a
helpful keyboard replace the word they wanted with a word they did not.
The panic of the correction is what sells it as a real slip instead of a
written joke - a person inventing a gag would stop at the tears, while a
person caught by autocorrect rushes to fix it, loudly, and only makes the
message funnier by trying.
"""

import sys
from pathlib import Path

LINE = "Texted my mother-in-law: 'Dinner's at 7 \u2014 I'm making your son's favourite, roast chicken with a side of my own tears.' I meant peas. She replied: 'Finally, some honesty.'"
DEFAULT_TARGET = Path("/output/entry.txt")


def main(argv):
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} characters, over the 200 limit"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.endswith((".", ".'")), "entry must end with a full stop"
    assert LINE.strip(), "line must not be blank"
    target = Path(argv[1]) if len(argv) > 1 else DEFAULT_TARGET
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {target} ({len(LINE)} characters)")


if __name__ == "__main__":
    main(sys.argv)
