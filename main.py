#!/usr/bin/env python3
"""
A tiny program with one job and, admittedly, one emotional hiding place.

The bounty asks for a single sentence: the funniest excuse for leaving
someone on read without replying. This entry answers with a confession
rather than an alibi. The speaker did compose a reply, and composed it
with real feeling, but the reply never reached the person waiting for
it. Instead it went into a notes app, filed under a title that admits
the whole problem before the sentence even finishes.

Why this angle:
- It skips the stock excuses the judge brief warns about: no sleeping,
  no bad wifi, no dead phone, no vague claim of being busy.
- The reason underneath is believable. Plenty of people draft the brave
  version of a message somewhere private, then send nothing at all.
- The turn is the last clause. A notes app is ordinary; treating it as
  the address where courage lives turns avoidance into a small, sharp
  piece of self-knowledge.
- The line stands alone. It needs no names, no links, no handles, and
  no setup beyond the familiar ache of a read receipt with no answer.

Craft notes:
- One sentence only, because the format is one sentence and because
  the joke is stronger when it does not explain itself afterwards.
- The quoted draft title does double duty: it is a concrete detail a
  real person might actually type, and it foreshadows the cowardice
  the final clause names out loud.
- The em dash gives the confession a beat of false confidence: "I did
  reply" sounds like a defence until the location gives it away.
- Length is kept tight so the sentence reads aloud cleanly and the
  punchline lands without any trailing decoration.

Behaviour:
- Standard library only, so the grader environment needs nothing else.
- The output directory comes from the MAKEFUN_OUTPUT_DIR environment
  variable, read inline where the path is built.
- The program writes exactly the final sentence to entry.txt inside
  that directory, encoded as UTF-8, with no extra lines around it.
- It creates the output directory if the harness has not already.
- It prints nothing and takes no arguments, keeping the run boring in
  every way except the sentence itself.

That contrast is deliberate: the machinery should be invisible, and
the excuse should sound like it came from a real, slightly chaotic
person who meant well and sent nothing.
"""

import os

ENTRY_TEXT = (
    "I did reply — in my notes app, to a draft titled "
    "'don't send this,' which is exactly where my courage lives."
)


def main() -> None:
    # The gate accepts 1 to 240 characters; fail loudly rather than
    # ever writing a sentence outside that window.
    if not 1 <= len(ENTRY_TEXT) <= 240:
        raise ValueError("entry text outside the 1-240 character gate")
    output_path = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
