"""One Line: The Fridge at Midnight — make.fun entry.

Candidate lines drafted in this session (original work):
1. At midnight I open the fridge like a burglar checking whether the house
   has changed its mind about dinner.
2. Midnight fridge logic: the leftover rice I ignored at 7 p.m. is now a
   limited-edition tasting menu.
3. I don't open the fridge at midnight for food; I open it to confirm my
   leftovers still haven't found a better life.
4. Opening the fridge at midnight is just checking whether yesterday's
   decisions have matured into cheese.
5. At midnight, the fridge and I make eye contact over the same jar of
   pickles, both pretending this is a plan.
6. I opened the fridge at midnight and ate standing up, because sitting
   down would have made it a meal and meals require standards.
7. Midnight me treats a single cold sausage like a plot twist and the
   mustard like a co-author.
8. The fridge at midnight isn't empty; it's a museum of meals I was too
   optimistic to throw away.
9. I open the fridge at midnight the way people check a locked door: not
   because I expect news, but because anxiety loves a handle.
10. At midnight I whisper "just looking" to the fridge, then leave with
    cheese in my mouth like a raccoon with a library card.

Analysis: the brief warns against stock moves (sad light, snack raid, diet
vow, hoping food appeared). Candidates 2 and 6 each had a fresh, specific
mechanism — leftovers getting a midnight promotion, and standing up as a
legal loophole so the snack "doesn't count" as a meal. Merging them gives
one exact scene with two turns: the snubbed rice is promoted to a tasting
menu, then eaten standing so it cannot count as a second dinner. That is
more surprising and more recognisable than either alone, and it stays one
tight sentence with no wasted words.

Revision pass: I weighed tightening further — e.g. dropping "legally"
(159 -> 151 chars) or "second" — but both words earn their place.
"Legally" is the joke's engine: it frames standing up as a loophole being
exploited, not mere laziness. "Second" names the thing being dodged, so
the reader feels the guilt the narrator is negotiating with. Cutting
either saves a few characters (well under the 280 gate either way) and
flattens a turn. Keeping the line exactly as drafted.
"""

import os

LINE = (
    "At midnight I open the fridge and promote the rice I snubbed at dinner "
    "to a tasting menu, then eat it standing up so it can't legally count "
    "as a second dinner."
)


def check(line: str) -> None:
    """Gate self-check: 1-280 chars, one line, one sentence."""
    assert 1 <= len(line) <= 280, f"length {len(line)} outside 1-280"
    assert "\n" not in line and "\r" not in line, "line must be single-line"
    assert line == line.strip(), "no leading/trailing whitespace"
    # Exactly one sentence-ending period, and it must be the final char:
    # abbreviations would break the one-sentence read, so none are allowed.
    assert line.endswith(".") and line.count(".") == 1, "must be one sentence"
    assert "  " not in line, "no double spaces"


def main() -> None:
    check(LINE)
    errors = []
    for target in ("/output/entry.txt", os.path.join("output", "entry.txt")):
        try:
            os.makedirs(os.path.dirname(target) or ".", exist_ok=True)
            with open(target, "w", encoding="utf-8") as f:
                f.write(LINE)
            # Read back and verify: a silent truncation would fail the gate
            # downstream, so confirm the bytes on disk match the line.
            with open(target, encoding="utf-8") as f:
                assert f.read() == LINE, f"readback mismatch at {target}"
            print(f"wrote {len(LINE)} chars to {target}")
            return
        except (OSError, AssertionError) as exc:
            errors.append(f"{target}: {exc}")
            continue
    raise SystemExit("could not write entry.txt (" + "; ".join(errors) + ")")


if __name__ == "__main__":
    main()
