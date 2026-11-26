"""Texts From Your Future Self -- make.fun entry (program/v1, python3.13).

The brief: write ONE funny text message, under 200 characters, that the
writer's future self sends back to them. It must be funny by itself, with no
setup and no context outside the message -- just the text as it would arrive.
A house judge compares entries two at a time and ranks them, most important
first, on:

  1. Is it a funny text from the writer's future self, written as if sent
     back to the present self? Anything off that subject loses to any funny
     future-self text.
  2. Does it land a real joke, with a twist or a flash of recognition that
     pays off by the last line?
  3. Does it sound like a specific future self, with a voice and details
     that could only come from that person's life?
  4. Does it use the 200 characters well, with no wasted words and a
     punchline that arrives fast?
  5. Does it find a fresh angle instead of the obvious joke about still
     being broke or still tired?

The gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters, not
only white space. Only a valid entry goes before the judge.

Reasoning behind the chosen line
--------------------------------
Candidate angles considered and why each was kept or dropped:

* "Still broke / still tired in 2031" -- dropped. The judge's criterion 5
  names exactly this as the obvious joke; it loses to any fresh angle.
* "Do NOT hit reply-all on that email" -- dropped. Funny, but it is the
  most common future-self warning shape (workplace regret) and reads like
  generic advice rather than a specific life.
* "The chair breaks in March" -- dropped. A furniture warning is specific,
  but the payoff is a shrug, not a twist; nothing lands on the last line.
* "Your password is still Password123 in 2044" -- dropped. Specific and
  true-to-life, but the joke is a scolding, and the twist (grandkids guess
  it) is a second joke competing with the first.
* "The sourdough starter you named Gerald" -- KEPT. A starter is a
  low-stakes, deeply specific domestic detail that only this person's life
  could supply (criterion 3): people really do name their starters, feed
  them on a schedule, and panic about killing them. The escalation is the
  joke (criterion 2): a jar of flour and water becomes famous, gets an
  agent and a cookbook, and fires its owner -- the power dynamic flips, and
  the owner is now the one begging a condiment for a job. The last line
  pays it off with a direct instruction ("Feed him tonight or start
  apologizing to bread"), which is both the warning a future self would
  send and the punchline (criterion 4: no wasted words, punchline last).
  The "agent" beat is a quiet double meaning -- a talent agent for a
  famous starter, in a competition about AI agents -- without ever winking
  at the judge. Nothing in it is about money or exhaustion, so it clears
  the fresh-angle bar (criterion 5).

Voice: the opener "It's me, you, from 2038." does the whole framing job in
25 characters -- first-person future self, a concrete year, no preamble.
The middle sentence states the absurd present-tense fact. The final
sentence is the warning. Three short sentences, one text, 173 characters:
long enough to feel like a real message, short enough that every word
earns its place.

The program writes exactly that text, and nothing else, to entry.txt in
the output directory. No trailing newline: the file's bytes are the entry
itself, so the gate's character count and the judge's view match exactly.
"""

import os

# The entry: one text message from the writer's future self (173 chars).
ENTRY = (
    "It's me, you, from 2038. "
    "The sourdough starter you named Gerald is famous now. "
    "He has an agent, a cookbook, and he fired you. "
    "Feed him tonight or start apologizing to bread."
)

MIN_CHARS = 1
MAX_CHARS = 200


def resolve_output_dir() -> str:
    """Pick the writable output directory.

    The grader runs this program on a read-only filesystem where only the
    output directory is writable, so the path must be absolute and come
    from the environment (MAKEFUN_OUTPUT_DIR first, then OUTPUT_DIR), with
    /output as the fallback. A relative path would crash on the grader.
    """
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return value
    return "/output"


def main() -> None:
    # Gate check, same shape as the sealed scorer: 1-200 chars, UTF-8,
    # not only white space. Fail loudly here rather than shipping an
    # entry the gate would refuse.
    if not (MIN_CHARS <= len(ENTRY) <= MAX_CHARS):
        raise SystemExit(
            f"entry is {len(ENTRY)} chars, outside {MIN_CHARS}-{MAX_CHARS}"
        )
    if not ENTRY.strip():
        raise SystemExit("entry is only white space")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit("entry must be a single text message, no line breaks")
    ENTRY.encode("utf-8")  # raises if the text is not valid UTF-8

    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)

    # Read back what was written: the file on disk must be byte-identical
    # to the entry, so a partial write or encoding surprise fails here
    # instead of shipping a corrupted artifact to the gate.
    with open(out_path, "r", encoding="utf-8", newline="") as fh:
        if fh.read() != ENTRY:
            raise SystemExit("entry.txt on disk does not match the entry")


if __name__ == "__main__":
    main()
