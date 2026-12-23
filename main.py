#!/usr/bin/env python3
"""Santa's Funniest Excuse for the Wrong Gift (make.fun).

Writes one English line, 1-200 characters, to /output/entry.txt.

Judge criteria, most important first (from the published brief):
  1. It really is Santa's excuse for delivering the wrong gift.
  2. A real laugh, with a surprising turn paying off in the last few words.
  3. The joke lands immediately on one reading.
  4. It sounds like Santa himself: cheerful, flustered, from the sleigh.
  5. Clean, natural English; every word earns its place.

Candidate bank, each scored (excuse, laugh, instant, santa_voice, clean)
out of 5 per criterion. Weighted total uses weights (3, 3, 2, 1, 1) so the
brief's ordering dominates without making one point of criterion 1 beat a
much funnier line outright.

  A. Coal, fresh: the nice-list deadline twist is the biggest laugh in the
     bank and "very fresh" pays off in the last two words. First draft was
     wordy and had no Santa voice, so it scored below the Timmy line.
  B. Two Timmys: clean, instant, very Santa, but the laugh is a smile of
     recognition rather than a surprise.
  C. Accordion: "elf-law" + "legally binding" is a strong closer, though
     the setup needs a beat to parse.
  D. Grandma's drum kit: a vivid picture, but the wrong gift here is only
     implied by the swap.
  E. Elf union ladle: specific and silly; the union premise takes a moment.
  F. Rudolph's nose: flustered Santa defending a low bar; "Mach 2" helps.
  G. Boxes labelled "misc.": the dad-at-a-birthday simile is funny but the
     excuse itself is generic.
  H. GPS toddler: modern-Santa material, a little long for its payoff.
  I. Glasses / naughty-nice: the compliment twist is neat, premise familiar.
  J. Brother's sweater: warm, but barely a joke.

Revision log:
  v1  Bank scored as below; the Timmy line won on voice and clarity while
      the coal line was still a long, voiceless draft.
  v2  Coal line rewritten: a cheerful "Ho ho ho!" up front for Santa's
      voice, the timestamp kept for specificity, everything else cut so
      the twist lands at once. It now outscores the Timmy line.
  v3  Final polish: "The coal" became "That coal" so Santa is pointing at
      the wrong gift in the child's hands, not coal in general; "just"
      stays because it is the whole excuse in one word. Checked against
      the runner-up (accordion): the coal line is shorter, lands faster,
      and its last two words carry the twist the brief asks for.
"""

import os
from pathlib import Path

# (line, (excuse, laugh, instant, santa_voice, clean))
CANDIDATES = [
    (
        "Ho ho ho! In my defense, you were on the nice list until "
        "11:58 p.m. That coal is just very fresh.",
        (5, 5, 5, 5, 5),
    ),
    (
        "Ho ho--oh no. That was for the Timmy who asked for socks. "
        "You're the Timmy who asked for a pony. My list just says 'Timmy.'",
        (5, 4, 5, 5, 5),
    ),
    (
        "Sorry, kiddo -- your letter said 'surprise me,' and elf-law "
        "treats that as a blank cheque. The accordion is legally binding.",
        (5, 5, 4, 4, 5),
    ),
    (
        "Sorry, kiddo -- Blitzen sneezed over your chimney and my whole "
        "sack reshuffled. Somewhere out there, a grandma is opening "
        "your drum kit.",
        (4, 5, 4, 5, 5),
    ),
    (
        "Sorry, kiddo, the elves unionized at midnight and 'gift "
        "wrapping' now means 'whatever was closest.' Hence: one (1) ladle.",
        (5, 4, 4, 4, 5),
    ),
    (
        "Ho ho--oh. Rudolph's nose went out over your street, I grabbed "
        "by feel, and honestly? For a blind grab at Mach 2, a sweater "
        "isn't bad.",
        (5, 4, 4, 5, 5),
    ),
    (
        "Ho ho ho, sorry! The elves labelled every box 'misc.' -- I "
        "delivered with total confidence and zero information, like a "
        "dad at a birthday.",
        (4, 4, 4, 5, 4),
    ),
    (
        "I blame the new GPS. It rerouted me to a chimney with the same "
        "house number, and now some toddler has your telescope and a "
        "very confusing morning.",
        (5, 4, 3, 3, 5),
    ),
    (
        "In my defense, 'naughty' and 'nice' look identical at 40,000 "
        "feet, and Mrs. Claus says I need glasses. The coal was meant "
        "as a compliment.",
        (5, 4, 4, 4, 5),
    ),
    (
        "That was meant for your brother. You share a chimney, a surname, "
        "and apparently now a sweater three sizes too small. "
        "Merry Christmas?",
        (5, 3, 4, 4, 5),
    ),
]

WEIGHTS = (3, 3, 2, 1, 1)
MIN_CHARS = 1
MAX_CHARS = 200


def weighted_score(scores):
    return sum(score * weight for score, weight in zip(scores, WEIGHTS))


def choose():
    """Pick the highest-scoring candidate inside the 1-200 character gate.

    Ties break toward the shorter line (the brief rewards clean wording,
    and the leaderboard tie-break favours fewer bytes).
    """
    eligible = [
        (weighted_score(scores), -len(line), line)
        for line, scores in CANDIDATES
        if MIN_CHARS <= len(line) <= MAX_CHARS and line.strip()
    ]
    if not eligible:
        raise ValueError("no candidate inside the character gate")
    return max(eligible)[2]


def main():
    line = choose()
    # The grader reads /output/entry.txt. MAKEFUN_OUTPUT only exists so the
    # entry can be tested locally without touching a shared /output.
    output = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
