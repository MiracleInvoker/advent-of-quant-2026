# Day 13, 13 Dec — The Snowball Cup

Set by Madhav

Sixteen workshop teams meet tonight on the frozen lake behind the workshop for the **Snowball Cup**, a knockout tournament played once at midnight. Elves are proud: a team the crowd doubts plays its heart out, and a team everyone backs feels the pressure.

**Each match.** When team $A$ (strength $a$) plays team $B$ (strength $b$):

$$
P(A \text{ beats } B) = \frac{a^2}{a^2 + b^2}
$$

A team scores **0, 1, 3, 7** or **15** points by how many matches it wins.

**Your bets.** On the bracket, **back** teams you think will go far and **lay** teams you think won't. Lay exactly as many tickets as you back, at most **10** each. You score

$$
\sum_{\text{backed tickets}} \text{team's points} \;-\; \sum_{\text{laid tickets}} \text{team's points}
$$

**The crowd.** Before the first snowball flies, every team's strength changes with how the elves bet:

$$
\text{strength} \times \frac{1 + 2\ell}{1 + 2b}
$$

where $\ell$ and $b$ are the team's fractions (from 0 to 1) of all lay and all back tickets. If 30% of the backs ($b = 0.3$) and 5% of the lays ($\ell = 0.05$) go on the _Toy Shop Titans_, their strength drops from 20 to 13.75.

**One cup.** It's played once, with the strengths after the crowd: you score what actually happens, not the average.

## Scoring

**Advent score.** You place by the points your bets score, and your place sets your points on the points curve.

**Points curve**

$P = 30 + 70 \cdot \dfrac{1 - u}{1 + 2u}$, where $u$ is the share ahead of you

| Rank    | Points  |
| ------- | ------- |
| 1st     | 100     |
| Top 10% | 82.5    |
| Top 20% | 70      |
| Top 30% | 60.625  |
| Top 40% | 53.3333 |
| Top 50% | 47.5    |
| Top 60% | 42.7273 |
| Top 70% | 38.75   |
| You     | 36.53   |
| Top 80% | 35.3846 |
| Top 90% | 32.5    |
| Last    | 30      |

---

| Cup points | Place        | Points |
| ---------- | ------------ | ------ |
| +23        | 296th of 389 | +36.5  |

You backed 4 on Sleigh Garage, 1 on Reindeer Stables, 2 on Wrapping Room, 3 on Cookie Kitchen and laid 3 on Chimney Sweeps, 5 on Lantern Lighters, 2 on Icicle Carvers. Ahead of 90, level with 3, behind 295.

## Results

| Answers | Champion            | Best | Median |
| ------- | ------------------- | ---- | ------ |
| 389     | Mailroom Messengers | +70  | +34    |

|                                | Strength | After the crowd | Backs | Lays |     |
| ------------------------------ | -------- | --------------- | ----- | ---- | --- |
| Toy Shop Titans (Titans)       | 20       | 12.7            | 30%   | 1%   |     |
| Ornament Painters (Ornament)   | 5        | 5.7             | 0%    | 8%   |     |
| Bell Ringers (Bells)           | 8        | 7.9             | 1%    | 1%   |     |
| Tinsel Tailors (Tinsel)        | 9        | 8.9             | 1%    | 1%   |     |
| Sleigh Garage (Sleigh)         | 17       | 11.3            | 26%   | 1%   | +4  |
| Chimney Sweeps (Chimney)       | 4        | 4.7             | 1%    | 9%   | -3  |
| Candy Cane Mill (Candy)        | 10       | 9.6             | 3%    | 1%   |     |
| Stocking Stitchers (Stocking)  | 6        | 6.2             | 0%    | 2%   |     |
| Cookie Kitchen (Cookie)        | 12       | 9.6             | 13%   | 0%   | +3  |
| Lantern Lighters (Lantern)     | 3        | 3.8             | 0%    | 13%  | -5  |
| Gingerbread Bakers (Ginger)    | 4        | 4.2             | 0%    | 3%   |     |
| Snow Patrol (Snow)             | 7        | 7.0             | 1%    | 1%   |     |
| Reindeer Stables (Reindeer)    | 15       | 12.9            | 9%    | 0%   | +1  |
| Mailroom Messengers (Mailroom) | 11       | 11.2            | 1%    | 2%   |     |
| Wrapping Room (Wrapping)       | 14       | 11.2            | 13%   | 0%   | +2  |
| Icicle Carvers (Icicle)        | 2        | 4.3             | 0%    | 58%  | -2  |

|             |          |          |                 |
| ----------- | -------- | -------- | --------------- |
| Round of 16 | Titans   | Ornament | Titans          |
| Round of 16 | Bells    | Tinsel   | Tinsel          |
| Round of 16 | Sleigh   | Chimney  | Sleigh          |
| Round of 16 | Candy    | Stocking | Stocking (gold) |
| Round of 16 | Cookie   | Lantern  | Cookie          |
| Round of 16 | Ginger   | Snow     | Snow            |
| Round of 16 | Reindeer | Mailroom | Mailroom (gold) |
| Round of 16 | Wrapping | Icicle   | Wrapping        |
| Quarters    | Titans   | Tinsel   | Titans          |
| Quarters    | Sleigh   | Stocking | Sleigh          |
| Quarters    | Cookie   | Snow     | Cookie          |
| Quarters    | Mailroom | Wrapping | Mailroom        |
| Semis       | Titans   | Sleigh   | Titans          |
| Semis       | Cookie   | Mailroom | Mailroom        |
| Final       | Titans   | Mailroom | Mailroom        |

Champion: Mailroom
