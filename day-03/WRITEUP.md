# Day 3, Stocking Stakes: first place by two chips

**1st of 540, 485 wins, 6 draws, 46 losses, 90.9 points.**

Three versions of the same solution made up the biggest cluster in the room: one sent in by 36 people, one by 15 and one by 9. Mine was four cards away from the first and one card from the second. It beat all 60 of them, and in every one of those matches I finished **2 chips ahead after 20,402 hands**.

(The record adds up to 537 matches, not 539. The published card-by-card shares only work out as fractions of 538 players, so two of the 540 entries seem not to have played.)

So this is less a story about a brilliant strategy than about what happens when a crowd finds the right answer and the scoring counts wins, not margins. The game has an exact solution, which I'll derive first. Then I'll show where my plan sits relative to it, and how much of first place came from that.

## The game

Both players put in 1 chip and get a card from 0 to 100. The opener checks (showdown for the chip already in), bets 1, or bets 4. The responder folds, calls only a bet of 1, or calls anything. You submit one plan for each role, and it plays every other plan over every possible pair of cards, in both roles. Luck is gone, and a match is won by whoever ends with more chips, even by one.

## The exact solution comes in 31sts

Treat cards as a number from 0 to 1. A good opener bets big with the very worst and very best hands, bets small with the next worst and next best, and checks the middle. That leaves six cutoffs:

| Cutoff | Meaning                                     |
| ------ | ------------------------------------------- |
| a, b   | bet 4 below a, bet 1 from a to b            |
| c, d   | check from b to c, bet 1 to d, bet 4 above  |
| e, g   | fold below e, call 1 only to g, call any above |

At each cutoff, the player holding that card must not care which side of it they are on. That gives six equations:

1. **Big bluffs.** Calling a bet of 4 risks 5 chips to win 5, and folding loses 1. The caller is indifferent when there are 2 bluffs for every 3 real hands: a = ⅔(1 − d).
2. **Small bluffs.** The same sum for a bet of 1 gives 1 bluff for every 3 real hands: b − a = ⅓(d − c).
3. **Card b**, small bluff or check: 3e − 2 = 2b − 1.
4. **Card a**, big bluff or small bluff: 6g − 5 = 3e − 2.
5. **Card c**, check or bet 1 for value: 2c = 1 + e.
6. **Card d**, bet 1 or bet 4 for value: 6d = 4g − e + 3.

They solve cleanly:

| a    | b    | c     | d     | e     | g     | Opener's edge |
| ---- | ---- | ----- | ----- | ----- | ----- | ------------- |
| 2/31 | 4/31 | 22/31 | 28/31 | 13/31 | 22/31 | 4/31 a hand   |

As a check, a linear program on the real 101-card game puts the opener's edge at 1,316 chips over 10,201 hands, or 0.12901. 4/31 is 0.12903.

![Cutoffs of the exact solution, the 36-elf plan, the 15-elf plan and my plan](./img/ranges.png)

## The crowd found the best whole-card plan

A deck of 101 cards doesn't divide into 31sts, so you have to round, and rounding is where the plans differ:

| Cards below each cutoff      | a    | b     | c     | d     | e     | g     | Most a perfect opponent can win per match |
| ---------------------------- | ---- | ----- | ----- | ----- | ----- | ----- | ----------------------------------------- |
| Exact                        | 6.52 | 13.03 | 71.68 | 91.23 | 42.35 | 71.68 | 0                                         |
| 36-elf plan                  | 6    | 13    | 71    | 92    | 43    | 72    | **3 chips**                               |
| 15-elf plan                  | 7    | 13    | 72    | 91    | 43    | 72    | 89 chips                                  |
| **Mine**                     | 7    | 13    | 72    | 91    | 43    | **71** | **129 chips**                            |

The last column is the most any opponent could win from that plan in a match: the best possible reply to its opener plus the best possible reply to its responder, over all 20,402 hands.

The 36-elf plan looks like careless rounding (6.52 down to 6, 91.23 up to 92), but it is the careful one. It has 6 big bluffs against 9 big value hands, and 7 small bluffs against 21 small value hands. Those are exactly the 2:3 and 1:3 ratios from equations 1 and 2. I searched every possible set of cutoffs for this betting pattern, and its opener is the best there is. The 9-elf plan, which swaps the two bluffing ranges, ties with it. Even its odd-looking fold cutoff is right: 42.35 rounds to 42, but moving from 43 to 42 would raise its exposure from 3 chips to 22.

My opener is what you get by rounding each cutoff to the nearest card. That breaks the ratios slightly (7 bluffs against 10 value hands), which a perfect opponent could punish.

**I finished first with a plan that is 43 times more exploitable than the one 36 people used.** Nobody came to punish it.

## Where the two chips came from

These margins are exact, because both plans are known and every pair of cards is played.

| Opponent                      | Copies | My margin, chips |
| ----------------------------- | ------ | ---------------- |
| 36-elf plan                   | 36     | **+2**           |
| 15-elf plan                   | 15     | **+2**           |
| Same, bluffs swapped          | 9      | **+2**           |
| Even fifths (0–20, 21–40, …)  | 12     | +1,214           |
| Never bluffs (check up to 60) | 9      | +555             |

And this is what each one-card change to the 36-elf plan is worth:

| Change                         | vs 36-elf | vs 15-elf | vs swapped | vs even fifths | vs never bluffs |
| ------------------------------ | --------- | --------- | ---------- | -------------- | --------------- |
| Bet 4, not 1, with a 6         | 0         | 0         | 0          | −3             | −3              |
| Check, not bet 1, with a 71    | **+1**    | +1        | **+1**     | −8             | −8              |
| Bet 4, not 1, with a 91        | **+1**    | +1        | **+1**     | +12            | +12             |
| Call any, not 1 only, with a 71 | 0        | **+2**    | 0          | +46            | −80             |

- **45 of the 60 two-chip wins came from rounding.** Against the 36-elf plan and its 9-elf twin, both chips come from the opener. The call with 71 adds nothing, because their 6 bluffs and 9 value hands make a caller exactly indifferent.
- **15 came from one responder card.** I share an opener with the 15-elf group, so the only thing between us is card 71. Their plan calls a bet of 1 with it and folds to a bet of 4. Mine calls both.

That call is the one real lean in the plan. Against any opponent, calling with a 71 gains 6 chips for every worse card they bet big with and loses 4 for every better one. It pays when they bluff more than 2 cards for every 3 value cards. The site shows I had company: the share of players calling a big bet jumps from 40% at card 70 to 53% at card 71, so roughly 70 of us started there.

## How much of first place was that?

- **As drawn matches**, those 60 wins would have been worth half as much: 85.3 points instead of 90.9.
- **As two-chip losses**, they would have left me on 79.7.

I can't say where 85.3 would have placed, because the full table isn't public. But at least 5.6 of my 90.9 points rest on a margin of one ten-thousandth of a chip per hand.

I also can't claim the lean was a finely judged read of the room. My working from that night is gone, so the solver here is a rebuild, and what it shows is that three of my four differences from the best plan are plain nearest-card rounding. I tried [rebuilding the whole field](../METHOD.md) from the published card-by-card shares, too. Rooms that match those shares disagree on where the plans next door would have finished, so I'm not quoting a rank for them.

## What I'd keep

1. **When a match is a win or a loss, look at the margin against the biggest cluster.** Sixty opponents played plans I could have predicted. Two chips against each of them counts the same as a rout.
2. **Solve the game first, then ask who is really in the room.** The 36 people with the safest plan had the better answer to "what can't be beaten?" The question that night was "what beats these 537 plans?"
3. **Don't mistake the result for the method.** In a tougher field, a plan 129 chips open to attack is a worse plan than one 3 chips open.

## Reproduce it

[`analysis/solver.py`](./analysis/solver.py) reproduces the closed form and every margin above (`lp` adds the linear program). [`analysis/best_plan.py`](./analysis/best_plan.py) runs the full search over cutoffs.
