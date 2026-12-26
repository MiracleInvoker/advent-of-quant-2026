# Day 5, 5 Dec — Santa's Order Book

Set by Shashwat

Santa's workshop runs a market in a mysterious gift crate. The crate is worth the **sum of six fair 8-sided dice** (each 1 to 8).

**What you see.** Every round, each elf is shown some of the dice at random: some are shown **1 die**, some are shown **2**, and the rest see **3 dice**. Different elves may see different dice. Over many rounds, you spend about the same share of time in each tier.

**Your base value** is the sum of the dice you see, plus 4.5 for each die you don't. You see a 3 and a 7: base value $10 + 4 \times 4.5 = 28$.

**Your plan is 12 numbers**, four for each tier (1, 2 or 3 dice seen):

|           |                                                             |
| --------- | ----------------------------------------------------------- |
| Bid below | your bid is base value minus this: 0 to 20, in steps of 0.5 |
| Ask above | your ask is base value plus this: 0 to 20, in steps of 0.5  |
| Bid size  | units you'll buy: 0 to 10                                   |
| Ask size  | units you'll sell: 0 to 10                                  |

For example, in tier 2 you see a 3 and a 7 (base value 28). With bid below 2, ask above 2.5 and sizes 5, you bid 26 for 5 units and offer 5 units at 30.5.

**Who you trade with.** Every player's plan goes into one shared market. Santa has also slipped some of his own elves in.

**Each round:**

1. **Elf auction.** All bids and asks are collected. The highest bids are matched with the lowest asks for as long as bid ≥ ask, and each matched unit trades at the **midpoint** of its bid and ask. Orders at the same price share fills in proportion to their size.
2. **Santa's customers.** Santa then buys a random number of units, uniformly 0 to $X$, and separately sells a random 0 to $X$, where $X$ = 3 × the number of elves in the market. His orders know nothing about the dice. His buy takes the cheapest leftover asks first and his sell the highest leftover bids, each at **your own quoted price**.
3. **Settlement.** The dice are revealed. Each unit you bought earns crate value − price paid; each unit you sold earns price received − crate value.

## Scoring

**Advent Scoring.** The market is simulated for 3,000,000 rounds, and your profit is your average profit per round.

$$
\text{Your advent score} = 100 \cdot 2^{-g}, \qquad g = \frac{\text{best} - \text{yours}}{\text{best} - \text{median}}
$$

Best and median are over players only: Santa's own elves don't count. The best profit scores 100 and the median 50.

Day 5 was scored this way, before the points curve. From day 13, your place sets your points.

---

| Profit a round | Place       | Points |
| -------------- | ----------- | ------ |
| +5.61          | 81st of 443 | +94.81 |

| Seen   | Whose  | Bid - | Ask + | Bid qty | Ask qty |
| ------ | ------ | ----- | ----- | ------- | ------- |
| 1 die  | You    | 20    | 20    | 0       | 0       |
|        | Winner | 20    | 20    | 0       | 0       |
|        | Room   | 10.0  | 10.1  | 5.4     | 5.4     |
| 2 dice | You    | 1.5   | 2     | 10      | 10      |
|        | Winner | 1.5   | 1.5   | 10      | 10      |
|        | Room   | 3.1   | 3.1   | 8.8     | 8.9     |
| 3 dice | You    | 1.5   | 1.5   | 10      | 10      |
|        | Winner | 1     | 1     | 10      | 10      |
|        | Room   | 2.5   | 2.5   | 9.5     | 9.5     |

## Results

| Answers | Best profit | Median profit |
| ------- | ----------- | ------------- |
| 443     | +5.66       | +5.01         |

### Santa's elves

|                    |       |
| ------------------ | ----- |
| Tight-spread elves | +2.64 |
| Wildcard elves     | +1.47 |
| Eager rookies      | +1.87 |
| Cautious veterans  | +1.92 |
| Seasoned traders   | +3.96 |
