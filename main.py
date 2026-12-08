#!/usr/bin/env python3
"""One-sentence office joke for the make.fun One-Sentence Office Joke-Off.

Draft (first pass):
    My performance review said I need to be more responsive, so the
    office printer jammed in solidarity.

That draft leans on a stock "printer jammed" setup with a weak payoff.

Revision (second pass): keep the printer but move the jam INTO the
performance review itself, so the machine's failure becomes the
feedback — a sharper turn. The line is assembled from its three beats
(setup, turn, punchline) below so each beat can be checked on its own;
together they stay one sentence, plainly office life, 109 characters.

Writes the joke to /output/entry.txt. Stdlib only, no network,
no reads outside this repository.
"""

import os

# Beat 1 — setup: a recognisable office ritual, mid-review.
# Beat 2 — the turn: the printer fails at exactly that moment.
# Beat 3 — the punchline: the failure reads as the honest verdict.
JOKE = (
    "The office printer jammed during my performance review, "
    "which is the most honest feedback I've ever received."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
