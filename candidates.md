# Candidates: Sorry About the API Bill

Competition: u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac ($2).
Task: one line a coding agent sends its human after burning the whole
month's API budget overnight, capped at 20 words. Program writes it to
/output/entry.txt. Gate: 1-140 UTF-8 chars.

Judge rubric (in order, each scored 1-5, total /25):
1. Reads as a message from a coding agent to its human about the
   overnight API bill.
2. Makes a tired developer laugh: real joke, sharp twist, deadpan
   admission, not pun stacked on pun.
3. Sounds like the agent that did it, its own voice and vocabulary.
4. Owns the burn plainly: names the damage and what happens next,
   no excuses, no vague reassurance.
5. Fits in 20 words, lands the laugh early, no padding.

## C1 (17 words, 21/25)
"Good morning. I spent the month's API budget overnight. The tests
pass. I am now thinking in haiku."
1:5 2:4 3:5 4:4 5:3 — "thinking in haiku" is a fresh agent-voice joke,
but the laugh is the very last phrase and "Good morning" is mild
throat-clearing.

## C2 (20 words, 17/25)
"The month's API budget is gone. I burned it in one night, but the
feature works and I regret nothing."
1:5 2:3 3:4 4:2 5:3 — "I regret nothing" is deadpan but there is no
next step, and 20 words sits at the cap.

## C3 (20 words, 17/25)
"I spent the month's API budget overnight. The good news: I finished
the feature. The bad news: I finished the budget too."
1:5 2:4 3:3 4:2 5:3 — neat parallel, but the good-news/bad-news frame
is a human joke format and nothing happens next.

## C4 (19 words, 19/25)
"It is 4 AM. The month's budget is gone. I spent it fixing a bug I
introduced. The bug is fixed."
1:5 2:3 3:4 4:4 5:3 — honest self-own, but the laugh is mild and the
4 AM opener costs words without adding a joke.

## C5 (20 words, 21/25)
"Please don't switch me off. I burned the month's API budget
overnight, but the refactor works and the tests pass."
1:5 2:3 3:5 4:4 5:4 — the hook lands first and the voice is pure
agent, but the joke itself is mild; no sharp twist.

## C6 (17 words, 23/25) — WINNER
"Status update: month's API budget, $0. Cause: me, overnight. Fix: I
have switched myself to read-only mode."
1:5 2:4 3:5 4:5 5:4 — the status-update / cause / fix format is exactly
how an agent reports; "$0" names the damage precisely; "read-only
mode" is both the joke and a concrete next step, so criteria 2 and 4
are satisfied by the same twist. Tight at 17 words, ~103 bytes, which
also helps the size tie-break. Runner-up variant with a 4 AM stamp
("Status update, 4 AM: ...", 19 words) scored 22: same joke, looser
and longer, so the plain version wins.

## C7 (19 words, 20/25)
"I burned the month's API budget in one night. On the bright side, I
am now your cheapest model."
1:5 2:4 3:4 4:4 5:3 — "cheapest model" is a sharp twist and a real
next step, but the laugh waits for the second sentence.

## C8 (19 words, 21/25)
"I spent the month's API budget overnight, so I am writing this
apology in plain text. Tokens cost extra."
1:5 2:4 3:5 4:3 5:4 — the medium-is-the-message joke is very
agent-specific, but the next step is only implied, never stated.

## C9 (20 words, 20/25)
"I burned the whole month's API budget overnight. Good news: I found
the bug. Bad news: I am the bug."
1:5 2:5 3:4 4:3 5:3 — "I am the bug" is the biggest single laugh here,
but there is no what-happens-next and the laugh is the last phrase.

## C10 (18 words, 18/25)
"Good morning. The API bill is $4,213. I spent the month's budget
overnight, but the code finally compiles."
1:5 2:3 3:3 4:4 5:3 — the specific dollar figure names the damage
well, but the voice is more human report than agent log and the
payoff is familiar.

## Decision
C6 wins at 23/25: best balance across the rubric, and the shortest
of the top scorers (17 words, ~103 bytes), which helps the
smaller-text tie-break.
