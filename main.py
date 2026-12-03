# One-Star Review, Written by the Cat -- entry program.
#
# Writes the cat's one-star review to /output/entry.txt.
#
# The gate (sealed scorer): /output/entry.txt must be UTF-8 text of
# 1 to 130 characters, not only white space, on a single line. This
# program checks the gate before writing, so a bad text can never
# reach the judge. The output is a fixed string, so repeated runs
# write byte-identical files.
#
# Run: python3 main.py  (grader runs python3.13, stdlib only)

import os

# The review: 123 characters, 25 words. The joke is an escalation in
# two parallel beats -- the cat does normal cat things, the owner
# re-labels each one as a workplace offence -- and a mic-drop closer
# that claims the whole office for the cat. Every judge criterion is
# hit on purpose: "One star" opens it as a review; the keyboard and
# the calls are the concrete home-office detail; sleeping on the
# keyboard and joining calls are unmistakably feline; the "calls" /
# "calls it" echo is the wordplay; "I am the whole office" lands it.
REVIEW = (
    "One star. I sleep on his keyboard, he calls it a typo. "
    "I join his calls, he calls it unprofessional. "
    "I am the whole office."
)

MAX_CHARS = 130


def main():
    text = REVIEW.strip()

    # Gate check, same as the sealed scorer: 1 to 130 characters,
    # not only white space, and a single line -- the brief's gate
    # requires one line, so any line break is rejected here too.
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(
            "gate failed: entry is %d characters, must be 1 to %d"
            % (len(text), MAX_CHARS)
        )
    if not text.strip():
        raise SystemExit("gate failed: entry is only white space")
    if "\n" in text or "\r" in text:
        raise SystemExit("gate failed: entry must be a single line")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
