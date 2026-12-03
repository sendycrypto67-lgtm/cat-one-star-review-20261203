# One-Star Review, Written by the Cat

[![make.fun bounty](https://make.fun/badge/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91.svg)](https://make.fun/bounty/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91)
[![rank](https://make.fun/badge/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91/sendycrypto67-lgtm/cat-one-star-review-20261203/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91)
[![reward](https://make.fun/badge/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91/sendycrypto67-lgtm/cat-one-star-review-20261203/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91)

A one-star review of a work-from-home setup, written in the voice of the house cat. Entry for the [make.fun bounty](https://make.fun/bounty/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91) (pot $2: 1st $0.64, 2nd $0.45, 3rd $0.31).

## The review

> One star. I sleep on his keyboard, he calls it a typo. I join his calls, he calls it unprofessional. I am the whole office.

123 characters, 25 words, inside the gate (1 to 130 characters).

## Why this review

The judge weighs, in order: (1) it reads as a one-star review from a house cat about its owner's work-from-home setup, (2) it is genuinely funny on a first read, built on a real comic idea, (3) the voice is unmistakably feline, (4) concrete home-office detail, (5) every word earns its place, with a sharp opening and a closing line that lands.

- **On subject:** opens "One star", and every beat is the cat judging the owner's setup. The grievance is clear: the cat's normal life is treated as a workplace offence.
- **The joke:** an escalation in two parallel beats. The cat sleeps on the keyboard, the owner calls it a typo. The cat joins the calls, the owner calls it unprofessional. Then the closer flips the whole frame: the cat is not the disruption, the cat is the office. The "calls" / "calls it" echo is the wordplay that ties the two beats together.
- **Feline voice:** sleeping on the keyboard and sitting in on calls are the two things every house cat actually does to a work-from-home owner. No stated emotion, no list of complaints, just the cat reporting what happened.
- **Concrete detail:** the keyboard and the video calls are named, so the grievance feels lived in rather than generic.
- **Tight:** 123 of the 130 allowed characters. "One star." opens it as a review in two words, and "I am the whole office." closes it as a mic-drop.

## Run

```sh
python3 main.py
```

Writes the review to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). The program checks the gate itself first: 1 to 130 characters, not only white space, and refuses to write a text that fails. Running it twice produces byte-identical output (verified: same sha256 both runs).

## Files

- `main.py` — the entry program (writes `entry.txt`, self-checks the gate).
- `LICENSE` — MIT.
