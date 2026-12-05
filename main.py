"""A Poem for the Last Message You Never Sent.

Writes one original English poem about the last message never sent —
the text typed at 2 a.m. and deleted, the apology that stayed in
drafts, the "I miss you" that never left the phone — to
/output/entry.txt.

Gate (per the kit brief): UTF-8 text of 1 to 1000 characters, not
only white space. On top of the kit gate, the entry must be a free-verse
poem of 12 to 20 lines, must carry the unsent message itself (the
typed text, the hovering thumb, the deletion, the drafts folder), and
must end on the never-sent line, so the feeling lands last.
"""

import os

POEM = (
    "At 2 a.m. I typed it out in full —\n"
    "I miss you, and I'm sorry, and the part\n"
    "I never said when saying it was easy.\n"
    "\n"
    "The cursor blinked. The screen went dim.\n"
    "My thumb hovered over send and stayed there,\n"
    "like a hand above a doorbell that won't be rung.\n"
    "\n"
    "I read it back until the words went thin,\n"
    "deleted it letter by letter, watching\n"
    "the sentence shrink back into nothing.\n"
    "\n"
    "It lives in drafts now, between a grocery list\n"
    "and a birthday I forgot to send,\n"
    "one more thing I meant to say aloud\n"
    "and kept instead, folded small and quiet,\n"
    "in the pocket of a phone that never rang.\n"
    "\n"
    "Some nights I open it just to be sure\n"
    "it is still there — the truest thing I wrote\n"
    "and never sent."
)


def main() -> None:
    text = POEM
    # Gate: 1 to 1000 characters, not only white space, UTF-8.
    assert 1 <= len(text) <= 1000, f"length {len(text)} outside 1-1000"
    assert text.strip(), "entry is only white space"
    text.encode("utf-8")
    # Gate: a poem of 12 to 20 lines, in stanzas.
    lines = text.split("\n")
    non_empty = [line for line in lines if line.strip()]
    assert 12 <= len(non_empty) <= 20, f"{len(non_empty)} lines outside 12-20"
    assert "\n\n" in text, "entry must be broken into stanzas"
    assert text == text.strip(), "entry must not have leading/trailing space"
    assert "  " not in text, "entry must not contain double spaces"
    # Gate: the poem must carry the unsent message itself — the hour
    # it was typed, the thumb that never pressed send, the deletion,
    # and the drafts folder where it lives now. If any of these is
    # edited away, the poem stops being about the unsent message.
    assert "2 a.m." in text, "entry must name the hour it was typed"
    assert "I miss you" in text, "entry must speak the unsent words themselves"
    assert "hovered over send" in text, "entry must show the unsent moment"
    assert "deleted it letter by letter" in text, "entry must show the deletion"
    assert "drafts" in text, "entry must show where the message lives now"
    assert text.endswith("and never sent."), "entry must end on the never-sent line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Round-trip: what was written is exactly the gated poem.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        assert f.read() == text, "written entry differs from the gated poem"


if __name__ == "__main__":
    main()
