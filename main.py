#!/usr/bin/env python3
"""Write one short letter to a friend after their first crypto mistake.

The letter lives in this file as a single string so the program is fully
self-contained: it reads nothing from the network, from git history, or from
any file outside this repository. It writes the letter exactly once, to
<MAKEFUN_OUTPUT_DIR>/entry.txt (default /output), the path the
competition's gate reads. It never writes under this script's own directory:
at grading time the repository is mounted read-only, so creating anything
there fails. It never removes, renames, or re-creates the output directory
itself.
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

    # The gate reads <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).
    # Write ONLY there. The repository is mounted read-only at grading
    # time, so nothing may be created under this script's directory, and
    # the output directory itself must not be removed, renamed, or
    # re-created -- only the entry file inside it is ours to write.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # The grader may read the file as a different user. A chmod failure
    # must not fail the run -- the file is still written -- so ignore it.
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass

    # Read back what was written and confirm it is exactly the letter.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        print("written entry.txt does not match the letter", file=sys.stderr)
        return 1

    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
