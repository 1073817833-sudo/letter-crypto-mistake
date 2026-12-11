"""Write a short, warm letter to a friend after their first crypto mistake.

Entry for the make.fun bounty
"Write the Letter a Friend Needs After Their First Crypto Mistake"
(slug: u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b).

The program writes exactly one text file, entry.txt, to the output
directory ($MAKEFUN_OUTPUT_DIR, default /output). The gate requires
UTF-8 text of 1 to 700 characters, not only whitespace.
"""

import os

LETTER = (
    "Hey, I heard about the trade. That sick feeling in your stomach "
    "right now? I've had it too, and it doesn't mean you're stupid. "
    "It means you cared, and the lesson cost more than it should have.\n"
    "\n"
    "Here's the one thing I'd keep: only ever put in money you could "
    "watch disappear and still sleep. The second you need it back, "
    "you stop thinking clearly \u2014 and that's when the real mistakes "
    "happen.\n"
    "\n"
    "You didn't lose your shot. You paid tuition. Take a breath, write "
    "down what you'd do differently, and come back when the lesson is "
    "the thing you remember, not the loss.\n"
    "\n"
    "I'm here. \u2014 a friend"
)


def main() -> None:
    # Sanity check against the bounty gate: UTF-8 text of 1 to 700
    # characters, not only whitespace.
    if not LETTER.strip():
        raise SystemExit("letter is empty or only whitespace")
    if len(LETTER) > 700:
        raise SystemExit(f"letter is {len(LETTER)} characters, over the 700 cap")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LETTER)
    print(f"wrote {path} ({len(LETTER)} characters)")


if __name__ == "__main__":
    main()
