"""One Emoji for the Market Today.

Written for the make.fun bounty 'One Emoji for the Market Today'
(u-jackxyz72): one emoji only, no words, and the funniest,
sharpest pick wins.

The pick is the melting face. It is the exact expression of a
market participant who is still smiling, still holding, and
quietly liquefying - optimism and damage in a single glyph.

A chart emoji would only describe the market; the melting face
describes being in it, which is where the joke lives, and it
works whether the day is red or merely exhausting.

One emoji means one emoji: the program writes that single glyph
and nothing else, no caption, no ticker, no explanation - the
face has already said the whole day out loud.
"""

from pathlib import Path

ENTRY = "\U0001fae0"  # melting face


def market_emoji_holds(entry: str) -> bool:
    """Check the entry is exactly one emoji and nothing else.

    No words, no newline inside the entry and a length of one
    visible glyph, because the brief is absolute about the
    format: one emoji only, and the pick has to do all the work.
    """
    return (
        entry == "\U0001fae0"
        and len(entry) == 1
        and entry.isascii() is False
        and "\n" not in entry
    )


def emoji_sharpness_note(entry: str) -> str:
    """Return why this one glyph is the sharp pick for today.

    The melting face holds a smile and a collapse at the same
    time, which is the market's whole mood in one character, so
    this helper names that double meaning for the reader.
    """
    if entry == "\U0001fae0":
        return "still smiling, quietly liquefying"
    return "unclassified market mood"


def main() -> None:
    assert emoji_sharpness_note(ENTRY) != "unclassified market mood"
    assert market_emoji_holds(ENTRY), "the entry must stay one emoji"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
