# Day 12, 12 Dec — The North Pole Exchange

Set by Sanjith and Madhav

The elves trade their wages at the North Pole Exchange, and tonight it opens for one round. Its board clerk posted the quotes in a hurry, and they don't quite agree: a loop of trades can bring back more Candy than it started with. Every elf has spotted the same board, though, and all the orders go through at once.

The exchange trades **Candy** (C), **Tinsel** (T), **Bells** (B) and **Sugar** (S). One unit of the row currency buys:

|       | C      | T      | B      | S      |
| ----- | ------ | ------ | ------ | ------ |
| **C** | —      | 0.3984 | 1.2202 | 0.6111 |
| **T** | 2.5522 | —      | 3.2266 | 1.5751 |
| **B** | 0.8332 | 0.3150 | —      | 0.4960 |
| **S** | 1.6598 | 0.6388 | 2.0241 | —      |

**Your trades.** You have 100 Candy. Split it, in whole numbers, over any loops that start and end in Candy and visit each other currency at most once, such as C → T → B → C. There are 15 such loops.

**Crowding.** All players trade at the same moment, and crowding worsens the quotes. A quote carrying $u\%$ of all the Candy sent today is multiplied by $0.9997^u$. For example, a quote carrying 30% of the Candy pays about 0.9% less. Trades the opposite way help a quote by half as much: if $v\%$ of the Candy goes the opposite way, the quote is multiplied by $0.9997^{u - v/2}$. Loops that share a quote crowd each other: C → T → B → C and C → T → S → C both use C → T.

_Example._ Alone, C → T → B → C turns 1 Candy into $0.3984 \times 3.2266 \times 0.8332 = 1.0711$. If 40% of all Candy goes through C → T, 50% through T → B and 60% through B → C, with none the opposite way, each Candy on it ends as $1.0711 \times 0.9997^{150} \approx 1.0239$.

## Scoring

**Advent score.** You place by the total Candy you end with:

$$
\text{Advent score} = 100 \times \frac{\text{players you beat} + \tfrac12 \times \text{players you tie}}{\text{players} - 1}
$$

"Players" means everyone who submitted today, and your own Candy counts toward $u$. You can change your answer twice before midnight.

Day 12 was scored this way, before the points curve. From day 13, your place sets your points.

---

| Candy  | Place        | Points |
| ------ | ------------ | ------ |
| 101.65 | 109th of 389 | +72.0  |

You traded 40 on C → T → B → C, 40 on C → T → B → S → C, 20 on C → S → T → B → C. Ahead of 279, level with 1, behind 108.

## Results

| Answers | Most candy | Median candy |
| ------- | ---------- | ------------ |
| 389     | 101.96     | 101.50       |

| Loop                    | Candy | Alone  | Ended  |
| ----------------------- | ----- | ------ | ------ |
| C → T → B → C (you)     | 35.6% | 1.0711 | 1.0196 |
| C → T → S → B → C       | 6.4%  | 1.0583 | 1.0180 |
| C → T → B → S → C (you) | 11.6% | 1.0583 | 1.0157 |
| C → T → S → C           | 5.4%  | 1.0416 | 1.0141 |
| C → S → T → B → C (you) | 14.2% | 1.0495 | 1.0118 |
| C → S → B → C           | 2.8%  | 1.0306 | 1.0097 |
| C → T → C               | 1.5%  | 1.0168 | 1.0064 |
| C → S → C               | 3.2%  | 1.0143 | 1.0058 |
| C → B → C               | 1.8%  | 1.0167 | 1.0052 |
| C → B → T → S → C       | 9.7%  | 1.0049 | 1.0046 |
| C → S → B → T → C       | 3.5%  | 0.9944 | 1.0014 |
| C → B → S → C           | 1.3%  | 1.0045 | 1.0014 |
| C → S → T → C           | 0.9%  | 0.9963 | 0.9988 |
| C → B → T → C           | 1.3%  | 0.9810 | 0.9970 |
| C → B → S → T → C       | 0.7%  | 0.9867 | 0.9943 |

One more elf with all 100 on C → T → B → C would have ended with 101.95 Candy against this room.
