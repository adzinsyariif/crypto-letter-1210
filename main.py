#!/usr/bin/env python3
"""Write one short letter to a friend after their first crypto mistake.

The letter lives in this file as a single string so the program is fully
self-contained: it reads nothing from the network, from git history, or from
any file outside this repository. It writes the letter to /output/entry.txt,
the path the competition's gate reads, and also to output/entry.txt next to
this script, so a local run can be checked without a sandbox.
"""

import os
import sys

LETTER = (
    "Hey, I heard what happened, and I'm really sorry. That hollow, "
    "embarrassed feeling \u2014 like you should have known better \u2014 "
    "I've sat with it too. I bought a coin once off a stranger's tip and "
    "couldn't tell you a week later what it even did. Here's the one thing "
    "I wish someone had told me: if you can't explain what you're buying in "
    "one plain sentence, don't buy it yet. Not because you're not smart "
    "enough, but because the market loves people in a hurry. You don't "
    "have to quit. You just have to slow down. The loss stings, but it "
    "doesn't get to decide who you are. Keep that one sentence in your "
    "pocket \u2014 it's yours now. Take your time. I'm here, and we'll go "
    "again \u2014 slower \u2014 when you're ready."
)


def main() -> int:
    text = LETTER.strip()
    if not (1 <= len(text) <= 700):
        print(f"letter is {len(text)} characters, outside the 1-700 range",
              file=sys.stderr)
        return 1

    # Paths resolved relative to this script's own location, never the
    # working directory the program happens to be started from.
    script_dir = os.path.dirname(os.path.abspath(__file__))
    targets = [os.path.join(script_dir, "output", "entry.txt")]

    # The gate reads /output/entry.txt; write there too when it exists
    # (or can be created) so the graded run finds the letter.
    try:
        os.makedirs("/output", exist_ok=True)
        targets.append("/output/entry.txt")
    except OSError:
        pass

    for path in targets:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)

    print(f"wrote {len(text)} characters to {', '.join(targets)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
