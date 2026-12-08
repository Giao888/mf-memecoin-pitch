"""One-Line Memecoin Pitch -- ReplyAllCoin.

The coin: ReplyAllCoin, a memecoin that CCs every transaction to
everyone its holder has ever emailed. The joke is the office habit
everyone recognises -- reply-all -- turned into a financial product
that takes itself completely seriously: a coin whose defining feature
is that your money is never private again, least of all from your
boss, your landlord, and your ex. The name and the pitch need each
other: reply-all only makes sense as a broadcast, and the pitch only
makes sense for a coin named ReplyAllCoin.

The program writes the single pitch line to entry.txt under the
output directory the harness provides, and refuses to write anything
that breaks the 160-character gate or spans more than one line.
"""

import os

LIMIT = 160

# The pitch, in one sentence: the coin's name, then the straight-faced
# claim -- every transaction CC'd to everyone you have ever emailed --
# with the kicker landing on the three people you least want reading it.
LINE = (
    "ReplyAllCoin: every transaction is CC'd to everyone you've ever "
    "emailed, including your boss, your landlord, and your ex."
)


def validate(line):
    """Refuse anything the gate would refuse, before writing it."""
    if not line.strip():
        raise SystemExit("refusing to write a blank entry")
    if line != line.strip():
        raise SystemExit("entry must not carry leading or trailing space")
    if len(line) > LIMIT:
        raise SystemExit(
            "entry is %d characters, over the %d cap" % (len(line), LIMIT)
        )
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if line[-1] not in ".!?":
        raise SystemExit("entry must end with terminal punctuation")
    if "ReplyAllCoin" not in line:
        raise SystemExit("entry must name the coin")
    if "CC'd" not in line:
        raise SystemExit("entry must keep the reply-all claim")
    if line.count(".") != 1:
        raise SystemExit("entry must be a single sentence")


def describe(line):
    """One line of diagnostics for the local run: length and subject."""
    words = len(line.split())
    return "entry: %d chars, %d words, subject: reply-all coin" % (
        len(line),
        words,
    )


def main():
    validate(LINE)
    print(describe(LINE))
    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
