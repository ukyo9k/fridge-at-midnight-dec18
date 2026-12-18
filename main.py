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
"""

import os

LINE = (
    "At midnight I open the fridge and promote the rice I snubbed at dinner "
    "to a tasting menu, then eat it standing up so it can't legally count "
    "as a second dinner."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert "\n" not in LINE
    for target in ("/output/entry.txt", os.path.join("output", "entry.txt")):
        try:
            os.makedirs(os.path.dirname(target) or ".", exist_ok=True)
            with open(target, "w", encoding="utf-8") as f:
                f.write(LINE)
            print(f"wrote {len(LINE)} chars to {target}")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt")


if __name__ == "__main__":
    main()
