"""Funniest One-Line Review of Being Human Wins — entry writer.

Selection process (V2.1, full log in human-review-candidates.md):
read the winners playbook, generated ten options using ten different
tricks (specific measurement, self-reference, final-word reversal,
deadpan literal, first-person confession, dialogue fragment, absurd
exaggeration with concrete detail, warning-label format, 3 a.m.
detail, concrete number with final twist), ran a pairwise tournament
on the judge criteria (funniness, one-sentence + rating format, fresh
everyday angle, economy), polished the top two into three variants
each, and stress-tested the winner against three decent baselines
built on common motifs. The cheek-biting confession won 3/3: a single
recognised everyday moment, ownership framing that reads as a product
review, and the twist ("surprise feature") in the final words before
the star rating.
"""

import os

ENTRY = (
    "Thirty years with this body and I still bite my own cheek "
    "like it's a surprise feature. ★★☆☆☆"
)


def main() -> None:
    output_dir = "/output"
    if os.path.isdir(output_dir) and os.access(output_dir, os.W_OK):
        target = os.path.join(output_dir, "entry.txt")
    else:
        target = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
