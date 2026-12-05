# Strategy note — A Poem for the Last Message You Never Sent

## The concept

One scene: 2 a.m., a phone screen glowing in the dark, and a message
typed out in full — "I miss you, and I'm sorry, and the part I never
said when saying it was easy" — that never leaves the phone. The whole
poem is the moment between typing and sending. There is no reply, no
reconciliation, no call the next day, because the poem is about a
message that was never sent, and any ending that delivered it would
betray the theme.

The speaker types the apology at the hour when guard is lowest, reads
it back until the words go thin, then deletes it letter by letter,
watching the sentence shrink back into nothing. It lives in drafts,
between a grocery list and a forgotten birthday. It is kept
"folded small and quiet, in the pocket of a phone that never rang."
The poem ends by returning to the drafts folder on some nights, just
to be sure the message is still there — "the truest thing I wrote and
never sent." That closing line is the point: the unsent message is the
most honest thing the speaker ever wrote.

## How it targets the judge's criteria

**Feeling of the unsent message first.** The draft is ordered to
serve this before anything else. The first stanza gives the unsent
words themselves, so the reader knows exactly what was held back.
The second is the held-back send: the blinking cursor, the dimming
screen, the thumb hovering over send and staying there. The third is
the deletion, the fourth the afterlife in drafts, the fifth the
return — and the last line lands the feeling. Every stanza is a
stage of not sending; the held-back send is the whole arc.

**Craft.** The poem works through concrete images, not adjectives
about sadness. The blinking cursor and the dimming screen are small
physical facts of a phone at night; the thumb over send is the exact
gesture of hesitation. The one simile compares that thumb to "a hand
above a doorbell that won't be rung" — a second everyday gesture of
almost-knocking that makes the first one land harder. Later images
stay in the same register: the sentence shrinking into nothing as it
is deleted, the message folded small and quiet in the pocket of a
phone that never rang. The language stays plain, so the apology line
stands out as the thing that cost the most to write.

**Originality.** Written from scratch for this bounty: no borrowed
lines, no quoted lyrics, no famous poem reworked. Its originality is
in its angle. Instead of writing about the person the message was
for, it writes about the message as an object — typed, hovered over,
deleted, stored, folded, reopened. The feeling comes from the
actions, not from naming the emotion.

**Theme fit.** The bounty asks for a poem about the last message you
never sent, and the poem never leaves that brief: it names the hour
it was typed, speaks the unsent words themselves, shows the thumb
that never pressed send, shows the deletion, shows where the message
lives now, and ends on the never-sent line. Nothing in the poem is
about a message that was sent or a reply received.

## Form choices

Free verse, five stanzas, 17 lines, 669 characters — inside the
sealed gate of 1 to 1000 characters. The stanza breaks follow the
stages of the scene: typing (3 lines), hovering (3), deleting (3),
drafts (5), returning (3). Lines stay short and uneven, like text
typed on a phone.

## How the program enforces the gate

`main.py` holds the poem as a single constant and checks it before
writing anything. It asserts the sealed gate: 1 to 1000 characters
(the poem is 669), non-whitespace, valid UTF-8. On top of that it
asserts the form: 12 to 20 lines (17), broken into stanzas, no
leading or trailing space, no double spaces. It also asserts the
poem still carries the unsent message — the hour, the unsent words,
the hovering thumb, the deletion, the drafts folder — and ends on
"and never sent." If any check fails, nothing is written. The
program writes only the poem to `/output/entry.txt`, makes no
network calls, and then reads the file back and asserts it is
exactly the gated poem before exiting.
