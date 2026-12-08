"""One-Line Memecoin Pitch entry.

Writes a single invented memecoin pitch sentence to entry.txt.

Craft notes (why this line is built this way):
- The coin name IS the joke: HONESTRUG names the memecoin behaviour
  itself (a rug pull) and pairs it with honesty, so the name and the
  pitch need each other; the pitch would make no sense for any other coin.
- The pitch reads like a real pitch with a straight face: it makes a
  concrete claim and a promise, a scheduled dump every Friday at 4pm,
  delivered deadpan with no wink and no explanation of the joke.
- Hyper-specific numbers with a cost: 12,000 holders, every Friday at
  4pm sharp. A vague "many holders" would cost nothing; the exact
  headcount and the exact weekly time make the absurd claim feel like
  a real incident with real victims.
- One concrete noun anchors the ending: lunch. The line ends on an
  image, not a qualifier, so it lands in one breath and repeats well.
- Two beats stacked on one arc: first the honest rug (the dev dumps on
  schedule), then the reversal, holders scheduling their grief around
  lunch, a closing reaction that sells the premise.
- Memecoin-native, not a generic gag with a ticker swapped in: the dev
  wallet dumping, the holder count, and scheduling grief around a rug
  are behaviours only a memecoin pitch can do.
- Fresh angle, not the first coin joke: no dog, no moon, no lambo, no
  "to the moon"; the coin's selling point is that the rug is honest
  and timetabled, so the impossibility is the pitch.
- Instant readability: one sentence, one period, plain words, no jargon
  to decode, no setup to untangle; a stranger quotes it the next day.
- The line is 104 characters, inside the 1-160 gate, and is written
  deterministically with no network and no input.
"""

import os

# The entry text: one sentence, coin name + pitch, straight face.
# The "$" is part of the coin's name, not a price: a memecoin pitch
# names its coin with the ticker prefix, so the name reads as a tradable
# coin the moment a stranger sees it, and the joke starts before the verb.
TEXT = "$HONESTRUG dumps every Friday at 4pm sharp, so our 12,000 holders can schedule their grief around lunch."


def main() -> None:
    # Gate: entry.txt must be UTF-8 text of 1 to 160 characters.
    if not 1 <= len(TEXT) <= 160:
        raise ValueError(f"entry text is {len(TEXT)} chars, outside 1-160")
    # One sentence: exactly one terminal period, at the end.
    if TEXT.count(".") != 1 or not TEXT.endswith("."):
        raise ValueError("entry text must be exactly one sentence")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
