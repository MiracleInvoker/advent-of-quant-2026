# Advent of Quant — Notes & Post-Mortems

Final standing: **#29 overall** · **1,826.4 pts** · **25/25 days** · **5/5 bonus rounds**  
Highlights: **Day 3 (#1/540)** · **Bonus 1 (#2/397)** · **Bonus 5 (#2/243)** · **Day 2 (#5/582)**

This repo archives the contest results alongside writeups on the few rounds worth dissecting—both what worked and what broke. Rooms were modelled using frontier large language models equipped with code execution, and anything measured in a rebuilt room is marked as simulated or rebuilt. [METHOD.md](./METHOD.md) explains how that works and how far off it can be.

## Core Takeaway

Across the five algorithmic bonus rounds, my heavier bots paid off only where the game was stateful, heterogeneous, and information-asymmetric (**Bonus 5**). In lower-dimensional or fragile anti-coordination games, my extra machinery either overfit its training pool (**Bonus 4**) or went into the wrong part of the problem (**Bonus 2, 3**), and lost to simpler or bolder rules.

## What Decided Each Round

| Round       | What you learn during play                | Scored on         | What won                          | Why I fell short (or didn't)                               |
| ----------- | ----------------------------------------- | ----------------- | --------------------------------- | ---------------------------------------------------------- |
| **Bonus 5** | One opponent, for 100 rounds              | Total canes       | A long adaptive bidder            | Within luck of #1; I win the poorer boxes against the best |
| **Bonus 4** | One stale count, room reshuffled every 20 | Rounds won        | `return 3`                        | Trained against the wrong crowd                            |
| **Bonus 3** | One bid history                           | Average payoff    | One linear rule                   | Hand-set steps in the wrong places                         |
| **Bonus 2** | One opponent, through 5% noise            | Average payoff    | A bot that tests for forgiveness  | Waited for evidence instead of probing                     |
| **Bonus 1** | Nothing                                   | Average profit    | A 12-step table                   | Overpaid at 85 to 89, one coin short at 98 to 100          |
| **Day 17**  | One word after the first flight           | Points, then rank | Ducking after "highest"           | Answered the first flight's question twice                 |
| **Day 3**   | Nothing                                   | Matches won       | Two chips against the big cluster | Won it, on rounding                                        |
| **Day 2**   | Nothing                                   | Matches won       | A three-region majority           | Needed four regions                                        |

## Checklist I'd Use Next Time

1. **Hold out whole kinds of opponents**, not random games or seeds.
2. **Make every clever bot beat the simple ones** in the same room, starting with constants.
3. **Check what is being scored.** If a match is won or lost, two chips against the biggest cluster beats a rout elsewhere.
4. **Find the hidden limits first.** In Bonus 5 the checker refused anything of 2,000 syntax nodes or more, and the page only mentioned characters.
5. **Compare versions on the same deals, and size the run from the noise.** Fifteen games prove nothing when luck is worth 70 canes.

## Featured Writeups

| Round                               | Result                                 | Writeup                            | Why read it                                                                                                            |
| ----------------------------------- | -------------------------------------- | ---------------------------------- | ---------------------------------------------------------------------------------------------------------------------- |
| **Bonus 5** — Santa's Wrapped Boxes | **2nd / 243** (`3112.23` vs `3121.38`) | [WRITEUP.md](./bonus-5/WRITEUP.md) | Shadow pricing, opponent-reference selection, deceptive-peek detection—and where the 9.15-cane gap to #1 went.         |
| **Bonus 4** — Lowest Unique Gift    | 39th / 263 (`0.0678` vs `0.0852`)      | [WRITEUP.md](./bonus-4/WRITEUP.md) | Post-mortem: packing a 16-unit `tanh` neural net into base-2445 integers, and why `return 3` beat 179 adaptive bots.   |
| **Day 3** — Stocking Stakes         | **1st / 540** (`+0.057`/hand)          | [WRITEUP.md](./day-03/WRITEUP.md)  | Exact range cutoffs, room-consensus breakdown, and how much of #1 came from rounding and one card (71 vs 72 call-any). |

### Short Notes

| Round                             | Result                               | Writeup                            | Angle                                                                                            |
| --------------------------------- | ------------------------------------ | ---------------------------------- | ------------------------------------------------------------------------------------------------ |
| **Bonus 1** — The Maximum Game    | **2nd / 397** (`0.5028` vs `0.5048`) | [WRITEUP.md](./bonus-1/WRITEUP.md) | Solver behind the 13-step table, and why the gap came from the high signals, not the `73` floor. |
| **Day 17** — Reindeer Fly-Off     | 26th / 346 (`1.70` vs `1.89`)        | [WRITEUP.md](./day-17/WRITEUP.md)  | What "highest" tells you (rivals, not fog)—staying at `51` vs #1 dropping to `14`.               |
| **Day 2** — Santa's Gift Delivery | 5th / 582 (`78.9` vs `81.5`)         | [WRITEUP.md](./day-02/WRITEUP.md)  | Minimal 27-point majority coalition with 73 on Asia and zero-sniping.                            |

## Bonus Rounds Summary

| Round            | Game               | Result     | Score     | My Approach                                       | #1 Approach                                            |
| ---------------- | ------------------ | ---------- | --------- | ------------------------------------------------- | ------------------------------------------------------ |
| [B1](./bonus-1/) | Maximum Game       | 2nd / 397  | `0.5028`  | 13-step lookup (`73` floor)                       | 12-step lookup (`68` floor, `0.5048`)                  |
| [B2](./bonus-2/) | Snowball Truce     | 62nd / 330 | `2.726`   | Binomial-rejection state machine, threw round 49+ | Probe/exploit adaptive TFT, threw round 48+ (`2.8161`) |
| [B3](./bonus-3/) | Gift Tag Bluff     | 35th / 304 | `3.2431`  | Piecewise thresholds + jump check                 | Linear `int(55 + 0.45 * x)` (`3.6295`)                 |
| [B4](./bonus-4/) | Lowest Unique Gift | 39th / 263 | `0.0678`  | Base-2445 packed `tanh` MLP                       | `return 3` (`0.0852`)                                  |
| [B5](./bonus-5/) | Wrapped Boxes      | 2nd / 243  | `3112.23` | Shadow price + reference/learner model            | Online EMA + dynamic `lam`/peek solver (`3121.38`)     |

## Repository Layout

- `day-01/` … `day-25/` — archived rules, results (`README.md`), and structured data (`data.json`); featured days also include `WRITEUP.md`, the scripts behind its numbers (`analysis/`) and figures (`img/`).
- `bonus-1/` … `bonus-5/` — same structure for the algorithmic rounds, plus `WRITEUP.md`, `img/` and `analysis/` for featured rounds (Bonus 2 and 3 have `analysis/` only; they are covered in the Bonus 4 writeup).
- `METHOD.md` — how the simulated rooms were rebuilt and tested.
- `SCORING.md` — scoring formulas and rules reference.
- `LEADERBOARD.md` — top 200 individual and 27 college standings.
